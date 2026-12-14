"""수림동 합성 예제의 두 조건을 QGIS로 열어 화면 및 CSV와 비교한다."""

import argparse
import csv
import math
import os
from pathlib import Path

from qgis.core import Qgis, QgsApplication, QgsVectorLayer


def check(test, reason):
    if not test:
        raise ValueError(reason)


def classify(a, b):
    if a < 1:
        return "B만 침수" if b >= 1 else "모두 1cm 미만"
    if b < 1:
        return "A만 침수"
    if abs(b - a) < 1:
        return "차이 1cm 미만"
    return "깊어짐" if b > a else "얕아짐"


def inspect_timing(grid, times, timing_path):
    from bisect import bisect_right
    from qgis.core import NULL

    with timing_path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.reader(stream))
    check(len(rows) == 21, "두 조건과 두 지도의 구간별 면적 20행이 필요합니다.")
    labels = ["10분 미만", "10~29분", "30~59분", "60~119분", "120분 이상"]
    frames = sorted(times.getFeatures(), key=lambda f: f["elapsed_min"])
    last = frames[-1]["elapsed_min"]
    for i, key in enumerate("ab"):
        areas = [[0, 0] for _ in range(10)]
        ever = remaining = accumulated = repeats = 0
        for cell in grid.getFeatures():
            first, duration, count, end = [cell[key + suffix] for suffix in ("_first_min", "_wet_min", "_events", "_end_wet")]
            if first == NULL:
                check((duration, count, end) == (0, 0, 0), "침수 기록이 없는 격자의 시간이 잘못됐습니다.")
                continue
            check(0 <= first <= last and first % 2 == 0, "첫 침수 시각이 기록 범위를 벗어났습니다.")
            check(0 <= duration <= last - first and duration % 2 == 0, "누적 시간이 기록 범위를 벗어났습니다.")
            check(end in (0, 1) and 1 <= count <= duration // 2 + end, "침수 횟수 또는 종료 상태가 잘못됐습니다.")
            area = cell.geometry().area()
            ever += area
            remaining += end * area
            accumulated += duration * area
            if count > 1:
                repeats += 1
            for j, minute in enumerate((first, duration)):
                band = 5 * j + bisect_right([10, 30, 60, 120], minute)
                areas[band][0] += area
                areas[band][1] += end * area
        check(accumulated == sum(f[key + "_m2"] * 2 for f in frames[:-1]), "시간표와 격자의 누적 면적·시간이 다릅니다.")
        check(remaining == frames[-1][key + "_m2"], "마지막 침수 면적이 다릅니다.")
        for j, values in enumerate(areas):
            row = rows[1 + 10*i + j]
            mode = "첫 침수 시각" if j < 5 else "누적 침수 시간"
            check(row[:3] == [key.upper(), mode, labels[j % 5]], "조건이나 시간 구간이 다릅니다.")
            check(list(map(int, row[3:5])) == values and int(row[5]) == last, "시간 구간별 면적 또는 모의 시간이 다릅니다.")
            check("재난 예보" in row[-1] and "2분" in row[-2], "한계 및 집계 방법을 확인하세요.")
        print(f"{key.upper()} · 침수 {ever:,.0f} m² · 종료 {remaining:,.0f} m² · 누적 {accumulated:,.0f} m²·분 · 재침수 {repeats}칸")


def inspect(grid_path, csv_path, changes=False, timing_path=None):
    minute, steps = (36, 91) if changes else (60, 61)
    conditions = [200, 30, 0, 80, 120, 20] if changes else [100, 60, 10, 60, 30, 30]
    expected = [30704, 30768] if changes else [39504, 5168]
    peak_cm = [113.3, 73.9] if changes else [123.0, 68.2]
    types = ["B만 침수", "A만 침수", "깊어짐", "얕아짐", "차이 1cm 미만"]
    areas = dict.fromkeys(types, 0)
    fields = ["added_m2", "removed_m2", "both_m2", "deeper_m2", "shallower_m2", "similar_m2"]
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.reader(stream))
    grid = QgsVectorLayer(f"{grid_path}|layername=flood_grid", "침수 격자", "ogr")
    times = QgsVectorLayer(f"{grid_path}|layername=timeline", "경과 시간", "ogr")
    check(grid.isValid() and times.isValid(), "격자와 시간표가 모두 필요합니다.")
    check(grid.crs().authid() == "EPSG:5186" and grid.featureCount() == 5260, "좌표계 또는 격자 수가 다릅니다.")
    check(len(rows) == steps + 1 and times.featureCount() == steps, "시간표 길이와 2분 간격을 확인하세요.")
    if changes:
        check(rows[0][18:21] == ["B만 침수 (m²)", "A만 침수 (m²)", "모두 침수 (m²)"], "증감 열을 확인하세요.")
    totals, peaks = [0, 0], [0, 0]
    ids = set()
    for cell in grid.getFeatures():
        geom = cell.geometry()
        check(geom.isGeosValid() and math.isclose(geom.area(), 16), "4m 격자를 확인하세요.")
        check(cell["elapsed_min"] == minute and "합성" in cell["notice"], f"수림동 합성 예제의 {minute}분 결과를 저장하세요.")
        ids.add(cell.id())
        if changes:
            label = classify(cell["a_cm"], cell["b_cm"])
            check(label == cell["change_type"], "격자 수심과 증감 분류가 다릅니다.")
            if label in areas:
                areas[label] += geom.area()
        for i, key in enumerate("ab"):
            value = cell[key + "_cm"]
            check(math.isfinite(value) and value >= 0, "올바르지 않은 수심입니다.")
            wet = geom.area() if value >= 1 else 0
            check(wet == cell[key + "_wet_m2"], "1cm 기준과 면적이 다릅니다.")
            totals[i] += wet
            peaks[i] = max(peaks[i], value)
        check(math.isclose(cell["b_cm"] - cell["a_cm"], cell["diff_cm"], abs_tol=1e-7), "격자 수심 차이가 다릅니다.")
    check(len(ids) == 5260 and totals == expected, "격자 식별자 수 또는 화면 면적과 다릅니다.")
    check([round(p, 1) for p in peaks] == peak_cm, "최대 수심이 화면과 다릅니다.")
    columns = ["elapsed_min", "a_m2", "b_m2", "diff_m2", "a_max_cm", "b_max_cm", "diff_max_cm",
               "a_rain_mmh", "a_min", "a_loss_mmh", "b_rain_mmh", "b_min", "b_loss_mmh", "grid_m", "threshold_cm"]
    for i, frame in enumerate(sorted(times.getFeatures(), key=lambda f: f["elapsed_min"])):
        check(frame["elapsed_min"] == i * 2, "경과 시간에 누락 또는 중복이 있습니다.")
        check([frame[name] for name in columns[7:]] == conditions + [4, 1], "검증 예제의 조건을 확인하세요.")
        for j, name in enumerate(columns):
            check(math.isclose(float(rows[i+1][j]), frame[name], abs_tol=1e-7), f"{i*2}분 {name} 값이 CSV와 다릅니다.")
        check(frame["b_m2"] - frame["a_m2"] == frame["diff_m2"], "침수 면적 차이가 다릅니다.")
        if changes:
            values = [frame[key] for key in fields]
            check(values == list(map(int, rows[i+1][18:])), f"{i*2}분의 증감 면적과 CSV가 다릅니다.")
            new, lost, both, up, down, same = values
            check(new + both == frame["b_m2"] and lost + both == frame["a_m2"], "한쪽만 침수된 면적이 다릅니다.")
            check(both == up + down + same, "모두 침수된 면적과 유형별 합계가 다릅니다.")
            if i * 2 == minute:
                check([new, lost, up, down, same] == [areas[key] for key in types], "격자와 시간표의 유형별 면적이 다릅니다.")
                check(values == [4896, 4832, 25872, 928, 20544, 4400], "화면의 증감 면적과 다릅니다.")
        if i * 2 == minute:
            check([frame["a_m2"], frame["b_m2"]] == totals, "격자와 시간표의 면적이 다릅니다.")
            check([frame["a_max_cm"], frame["b_max_cm"]] == peaks, "격자와 시간표의 최대 수심이 다릅니다.")
        check("재난 예보" in frame["notice"] and "합성" in frame["source"], "주의 문구 또는 출처가 누락됐습니다.")
    if timing_path:
        inspect_timing(grid, times, timing_path)
    print(f"QGIS {Qgis.QGIS_VERSION} · 격자 5,260개 · {steps}시점 일치 · 면적 {totals} m² · 최대 수심 {peaks} cm")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grid", type=Path)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--changes", action="store_true", help="14단계 증감 지도 예제의 36분 결과를 검사합니다.")
    parser.add_argument("--timing-csv", type=Path, help="15단계 시간 구간 CSV를 격자 및 시간표와 대조합니다.")
    args = parser.parse_args()
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    QgsApplication.setPrefixPath(os.environ["QGIS_PREFIX_PATH"], True)
    app = QgsApplication([], False)
    app.initQgis()
    try:
        inspect(args.grid.resolve(strict=True), args.csv.resolve(strict=True), args.changes, args.timing_csv)
    finally:
        app.exitQgis()
