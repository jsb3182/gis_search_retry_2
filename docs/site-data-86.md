# 86단계 · 저지대 보완 원본 확인

변경 전 대장은 [70~80 자료 대장](site-data-70-80.md)에 있다. 2026-12-20에 [공식 GLO-30 Public 배포 안내](https://registry.opendata.aws/copernicus-dem/)와 [Copernicus 이용 조건](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)을 확인하고 AWS 공개 원본 중 기존 서울권 표본 대조에서 비어 있던 두 장을 수집했다. 각각의 원본 URL, 바이트, 저장 SHA-256, 서버 수정시각, 수집시각과 출처 문구는 `E:\geo_ai_data\datasets\geo-public-86`의 TIFF 옆에 있는 JSON에 기록했다. 두 파일의 Last-Modified는 2022-05-09 UTC이며 현장 측량일을 뜻하지 않는다. 합계 79,266,369바이트다.

> produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

공개 GLO-30의 사용 조건에 따른 출처 문구다. 원본과 파일별 메타데이터는 코드 저장소 밖에만 두었다. 송도 타일은 기존 제작 코드의 고정 해시도 대조했다. N37E127은 이번 수집본 자체 해시다. 원본 3,600×3,600, 각도 간격 1초, EPSG:4326, 북서 표본 위치와 수치 범위를 검사했다. 기존 30 m급 표면 자료를 확인하는 작업이며 원래 웹 자료 버전을 바꾸지 않는다. VWorld 90 m DEM이나 서울시 대장 HG는 이 검증에 쓰지 않는다.

|기존 타일|기존 0 이하 유효 표본|GLO-30 양수 보충|배포 격자와 불일치|
|---|---:|---:|---:|
|507-149|20,975|18,111|0|
|507-150|917|917|0|
|508-149|43|43|0|
|508-150|48|48|0|
|합계|21,983|19,119|0|

각 901×901의 동·남 중복 경계를 제외한 900×900 표본에서 기존 Skadi의 결측값을 빼고 검사했다. 양수만 반올림하되 최소 1 m로 둔다. 이전 기록의 22,059쌍과 집계 경계가 다르다. 서비스 제작 규칙과 표본의 일치만 검증하며 지표·수목·건물 높이의 실측 정확도나 전국의 침수 위험을 보증하지 않는다.

허브에서 5179 로컬 서버를 실행한 뒤 `& .\geo-workbench-ai\build\cuda\Scripts\python.exe -B -X utf8 scripts/audit_glo30.py`를 실행한다. 처음에는 공식 경로에서 받아 저장하고 이후에는 저장 해시를 대조한다. 웹 타일은 개발 서버에서 기존 공개 해시와 함께 확인한다.

[서울시 강우량계 위치데이터](https://data.seoul.go.kr/dataList/OA-22824/F/1/datasetView.do)는 목록상 공공누리 제1유형과 파일 날짜 2026-09-15, 2025-11-21이 보였지만 실제 공개 화면은 서비스 종료를 안내했다. 내려받기 응답도 XLSX가 아니어서 수집하지 않았다. 우회·계정 연결이나 약관 동의를 하지 않았다. 측정기 위치와 실제 강우량은 서로 다른 자료다. 현재 분석은 가상 조건만 사용한다.
