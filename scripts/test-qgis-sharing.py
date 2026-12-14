"""공개 합성 필지 내보내기 한 건을 두 개의 독립된 QGIS 환경에서 검사한다."""

import argparse
import hashlib
import math
import multiprocessing
import os
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory


def verify(condition, message):
    if not condition:
        raise ValueError(message)


def inspect_copy(path, ready):
    from qgis.core import Qgis, QgsApplication, QgsVectorLayer

    QgsApplication.setPrefixPath(os.environ["QGIS_PREFIX_PATH"], True)
    app = QgsApplication([], False)
    app.initQgis()
    layer = QgsVectorLayer(f"{path}|layername=result", "수림동 예제", "ogr")
    try:
        verify(layer.isValid(), "result 레이어를 열지 못했습니다.")
        layer.setReadOnly(True)
        verify(layer.readOnly() and not layer.startEditing(), "읽기 전용 설정을 확인하세요.")
        verify(layer.crs().authid() == "EPSG:5186", "중부원점 2010으로 추출하세요.")
        # 양쪽이 모두 레이어를 연 상태에서 읽기를 시작한다.
        ready.wait(timeout=30)
        rows = sorted(layer.getFeatures(), key=lambda row: row.id())
        verify(len(rows) == 3, "예제 필지 수가 다릅니다.")
        total = 0
        for i, row in enumerate(rows, 1):
            verify(row.id() == i and row["name"] == f"수림동 4-{i}", "필지 번호나 한글명이 다릅니다.")
            verify(row["pnu"] == f"990001010010004000{i}", "필지 식별자가 다릅니다.")
            geom = row.geometry()
            verify(not geom.isEmpty() and geom.isGeosValid(), "유효한 면이 필요합니다.")
            # 웹 예제의 36 m × 58 m 직사각형에 적용한 회전 행렬의 행렬식을 반영한다.
            area = geom.area()
            expected = 36 * 58 * (0.966**2 + 0.259**2)
            verify(math.isclose(area, expected, abs_tol=0.01), "면적이 일치하지 않습니다.")
            center = geom.centroid().asPoint()
            x = -38 + 36 * (i - 1)
            delta = math.hypot(center.x() - (200000 + x * 0.966), center.y() - (600000 + x * 0.259))
            verify(delta < 0.01, "필지 중심이 1cm 이상 달라졌습니다.")
            total += area
        print(f"QGIS {Qgis.QGIS_VERSION} · {path.stem} · 3필지 · {total:.2f} m² · 읽기 전용")
    finally:
        del layer
        app.exitQgis()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sample", type=Path, help="필지 추출 예제에서 저장한 result.gpkg")
    source = parser.parse_args().sample
    verify(source.suffix.lower() == ".gpkg" and 0 < source.stat().st_size <= 1024**2,
           "1MB 이하의 예제 GeoPackage를 선택하세요.")
    original = digest(source)
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    ctx = multiprocessing.get_context("spawn")
    ready = ctx.Barrier(2)
    with TemporaryDirectory(prefix="qgis-read-") as folder:
        copies = [Path(folder) / name for name in ("A.gpkg", "B.gpkg")]
        for path in copies:
            shutil.copyfile(source, path)
            verify(digest(path) == original, "복사한 파일의 SHA-256이 다릅니다.")
        workers = [ctx.Process(target=inspect_copy, args=(path, ready)) for path in copies]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join(60)
            if worker.is_alive():
                worker.terminate()
                worker.join()
        verify(all(worker.exitcode == 0 for worker in workers), "QGIS 동시 열람 검사 실패")
        verify(all(digest(p) == original for p in [source, *copies]), "열람 후 파일이 변경됐습니다.")
        print(f"원본과 사본 2개 일치 · SHA-256 {original}")


if __name__ == "__main__":
    main()
