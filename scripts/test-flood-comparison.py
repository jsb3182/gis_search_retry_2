"""13단계 수림동 합성 예제의 두 조건을 QGIS로 열어 화면 및 CSV와 비교한다."""

import argparse
import csv
import math
import os
from pathlib import Path

from qgis.core import Qgis, QgsApplication, QgsVectorLayer


def check(test, reason):
    if not test:
        raise ValueError(reason)


def inspect(grid_path, csv_path):
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.reader(stream))
    grid = QgsVectorLayer(f"{grid_path}|layername=flood_grid", "침수 격자", "ogr")
    times = QgsVectorLayer(f"{grid_path}|layername=timeline", "경과 시간", "ogr")
    check(grid.isValid() and times.isValid(), "격자와 시간표가 모두 필요합니다.")
    check(grid.crs().authid() == "EPSG:5186" and grid.featureCount() == 5260, "좌표계 또는 격자 수가 다릅니다.")
    check(len(rows) == 62 and times.featureCount() == 61, "0~120분을 2분 간격으로 저장하세요.")
    totals, peaks = [0, 0], [0, 0]
    ids = set()
    for cell in grid.getFeatures():
        geom = cell.geometry()
        check(geom.isGeosValid() and math.isclose(geom.area(), 16), "4m 격자를 확인하세요.")
        check(cell["elapsed_min"] == 60 and "합성" in cell["notice"], "수림동 합성 예제의 60분 결과를 저장하세요.")
        ids.add(cell.id())
        for i, key in enumerate("ab"):
            value = cell[key + "_cm"]
            check(math.isfinite(value) and value >= 0, "올바르지 않은 수심입니다.")
            wet = geom.area() if value >= 1 else 0
            check(wet == cell[key + "_wet_m2"], "1cm 기준과 면적이 다릅니다.")
            totals[i] += wet
            peaks[i] = max(peaks[i], value)
        check(math.isclose(cell["b_cm"] - cell["a_cm"], cell["diff_cm"], abs_tol=1e-7), "격자 수심 차이가 다릅니다.")
    check(len(ids) == 5260 and totals == [39504, 5168], "격자 식별자 수 또는 화면 면적과 다릅니다.")
    check([round(p, 1) for p in peaks] == [123.0, 68.2], "최대 수심이 화면과 다릅니다.")
    columns = ["elapsed_min", "a_m2", "b_m2", "diff_m2", "a_max_cm", "b_max_cm", "diff_max_cm",
               "a_rain_mmh", "a_min", "a_loss_mmh", "b_rain_mmh", "b_min", "b_loss_mmh", "grid_m", "threshold_cm"]
    for i, frame in enumerate(sorted(times.getFeatures(), key=lambda f: f["elapsed_min"])):
        check(frame["elapsed_min"] == i * 2, "경과 시간에 누락 또는 중복이 있습니다.")
        check([frame[name] for name in columns[7:]] == [100, 60, 10, 60, 30, 30, 4, 1], "검증 예제의 조건을 확인하세요.")
        for j, name in enumerate(columns):
            check(math.isclose(float(rows[i+1][j]), frame[name], abs_tol=1e-7), f"{i*2}분 {name} 값이 CSV와 다릅니다.")
        check(frame["b_m2"] - frame["a_m2"] == frame["diff_m2"], "침수 면적 차이가 다릅니다.")
        if i == 30:
            check([frame["a_m2"], frame["b_m2"]] == totals, "격자와 시간표의 면적이 다릅니다.")
            check([frame["a_max_cm"], frame["b_max_cm"]] == peaks, "격자와 시간표의 최대 수심이 다릅니다.")
        check("재난 예보" in frame["notice"] and "합성" in frame["source"], "주의 문구 또는 출처가 누락됐습니다.")
    print(f"QGIS {Qgis.QGIS_VERSION} · 격자 5,260개 · 61시점 일치 · 면적 {totals} m² · 최대 수심 {peaks} cm")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grid", type=Path)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    QgsApplication.setPrefixPath(os.environ["QGIS_PREFIX_PATH"], True)
    app = QgsApplication([], False)
    app.initQgis()
    try:
        inspect(args.grid.resolve(strict=True), args.csv.resolve(strict=True))
    finally:
        app.exitQgis()
