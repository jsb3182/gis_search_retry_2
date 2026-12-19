# 62단계 · 전국 지형과 건물로 3D 거리와 침수 실험 열기

[전국 지형](https://geo-workbench-33r.pages.dev/#terrain) · [침수 실험](https://geo-workbench-33r.pages.dev/#rain) · [자료 설명](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/#national) · [계획](roadmap.md)

> 아래 건물 출처와 표본 수는 62단계 당시의 기록이다. 현재 사용하는 건물 자료, 새 타일 형식과 높이 근거는 [63단계 건물 자동 보완](public-buildings.md)을 참고한다.

## 시작하기

1. 지도 위 **전국 지형**을 누른다. 위 바로가기로 시작하면 브이월드 인증키도 요청하지 않는다. 인터넷과 WebGL 2가 필요하다.
2. 지도에서 지점을 누르거나 17개 시도와 섬의 대표 위치를 고른다. 한 블록을 정확히 찾으려면 WGS84 경도와 위도를 입력한다. 지도 확대는 위치 선택을 돕는다.
3. **3D 거리 보기**에서 가로·세로 320m 범위의 표고, 건물 수, 등록 높이를 확인한다. 건물을 숨기고 지형부터 살펴봐도 된다. **이곳 침수 실험**은 같은 자료를 재사용한다.
4. **강우 조건 → 토양 침투 비교**에서 A와 B의 강우와 배수를 같게 두고 건물 밖 투수 면적만 바꾼다. **두 조건 계산**을 누른 뒤 A와 B 지도를 번갈아 보며 누적 침투량과 1cm 이상 침수 면적을 비교한다.
5. 다른 지역에서 다시 시작할 때는 **다른 지역**을 누른다. 브이월드가 정상이면 기존 거리 상세에서 주소 검색·위성영상과 통합건물도 볼 수 있다. 독립 화면은 지점·좌표로 작동한다.

**가상 실험이다.** 관측 강우, 실제 하수관망, 하천 범람, 조석·해일이나 방재 시설의 효과를 예측하지 않는다. 경보·대피나 시설 설계의 근거로 사용할 수 없다.

## 어떤 자료가 반영되는가

|자료|구축 및 해석|
|---|---|
|[Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/)|[Skadi](https://github.com/tilezen/joerd/blob/master/docs/formats.md#skadi) 72장으로 124~132.5°E, 32~40°N 범위의 0.25° 타일 1,088개를 만든다. 1초 간격의 과거 표고를 쓰며 계산 격자 4m는 보간 간격이다. USGS SRTM·GMTED2010, NOAA ETOPO1 등 [원자료와 표기](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)를 참조한다.|
|[Copernicus GLO-30](https://registry.opendata.aws/copernicus-dem/)|과거 표고가 0 이하이고 공개 표면 자료에서 양수인 표본을 보완한다. 49장에 대해 제공 목록, 파일 식별자, 격자 좌표와 범위를 검사한다. 옛 자료에 해저로 기록된 송도 대표점의 가장 가까운 원본 격자는 −3m에서 11m로 바뀐다. 제작 시기와 높이 기준이 다르고 건물·수목의 영향이 있다.|
|[Geofabrik 한국 추출본](https://download.geofabrik.de/asia/south-korea.html)|© OpenStreetMap contributors. 0.1° 타일로 나누고 안뜰을 유지하며 경계를 넘는 외곽은 한 번만 센다. 도형 수는 공적 건물 수와 다르다. 높이 태그, 층당 3.2m 추정, 둘 다 없으면 6m 가정을 차례대로 쓴다. 건물 데이터가 없거나 파일 검증에 실패하면 상태를 구분하고 지형만 계산한다.|
|[미국 EPA SWMM 공개 소스](https://github.com/USEPA/Stormwater-Management-Model/blob/07c371f8a0d477da1d9d4e7c0d75719664f62fec/src/solver/infil.c#L384-L449)|호튼 침투능의 시간 변화식을 참고해 기존 격자 물 흐름 계산에 결합했다. 초기 40mm/h, 최저 5mm/h, 감쇠 3/h와 투수 면적 20%·80%는 비교용 가정이다. 5초씩 적분하고 실제 이용 가능한 물만 침투시킨다. 건조 시 회복과 SWMM 전체 관망 계산은 생략했다.|

[Copernicus 자료 표시](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)

> produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

건물 파생 데이터는 [ODbL 1.0](https://www.openstreetmap.org/copyright)으로 배포한다. [색인](https://geo-workbench-33r.pages.dev/korea/buildings/index.json)의 62단계 버전에서 tiles 키에 .bin을 붙여 같은 경로에서 받는다. gzip을 풀면 외곽 번호, 높이(m), 지상층 수, 고리 목록 순서의 JSON 배열이다. 0은 높이 또는 층수 미상이다. 첫 고리가 외곽이고 이후는 구멍이다. 경도·위도 정수는 100만으로 나누면 된다. [건물 변환기](https://github.com/jsb3182/geo-workbench-infra/blob/main/scripts/korea_buildings.py) · [지형 변환기](https://github.com/jsb3182/geo-workbench-infra/blob/main/scripts/korea_terrain.py)

## 계산과 보안 경계

- 기기에서 EPSG:5186으로 투영해 표고점 81×81개와 계산 칸 80×80개를 만든다. 0m 이하 칸은 강우·침수 면적에서 제외하며 육지에 맞닿는 변은 유출 경계다. 실제 저지대가 제외될 수 있다. 지형을 못 읽거나 전부 해수면 이하면 중단한다.
- 건물·지형을 직접 올리지 않아도 된다. 선택 화면에서 전국 축소판을 받고 분석 시 해당 타일만 읽는다. 정적 파일 번호로 대략적인 지역을 추론할 수 있다. 입력한 좌표, 주소, 사진과 계산 결과를 원격 요청에 넣지 않는다. 실지형 CSV는 원본 도형과 위치를 제외한다.
- 색인과 타일은 동일 출처 HTTPS만 허용한다. 자격 증명과 리퍼러를 빼고 리디렉션을 막는다. SHA-256, 인코딩, 압축 전후 크기, 점 개수 및 좌표를 검증한다. 타일에 미등록 건물이 있을 수 있으며 넓이와 복잡도 한도를 넘는 외곽은 변환에서 빠진다.
- 브이월드의 지형·건물 원본, 개인 신청 자료, 사용자 장비와 E 드라이브에 의존하지 않는다. 원본 공개 자료는 GitHub 표준 실행기에서 처리하고 Git에는 변환기와 시험만 남긴다.

## 무료 운영 범위

[Cloudflare Pages의 정적 요청](https://developers.cloudflare.com/pages/functions/pricing/)으로 파일을 제공한다. [무료 플랜 한도](https://developers.cloudflare.com/pages/platform/limits/)는 사이트 20,000파일, 파일당 25MiB, 월 500회 빌드다. [GitHub Actions 공개 저장소의 표준 실행기와 캐시](https://docs.github.com/en/billing/concepts/product-billing/github-actions)를 사용한다. 추가 유료 서버를 만들지 않았다. 요금제·공개 저장소·캐시 용량·데이터 이용 조건이 달라지면 다시 확인한다.

[월별 자료 검증](https://github.com/jsb3182/geo-workbench-infra/blob/main/.github/workflows/korea-cache.yml)은 같은 달의 검증본을 재사용한다. 캐시가 만료되거나 변환기가 바뀌면 다시 생성한다. 예약 배포는 웹 버전과 변환 월을 비교한다. [운영 배포](https://github.com/jsb3182/geo-workbench-infra/blob/main/.github/workflows/deploy-web.yml)는 전체 파일과 해시, 표고 표본 21곳, 무료 파일 한도를 확인한다. 원본 변경으로 지형 검사가 실패하면 기존 게시본을 유지하고 출처와 좌표계를 먼저 확인한다. 캐시 날짜는 변환일이다.

## 2026년 12월 19일 운영 검증

- [웹 main 8f8ba18](https://github.com/jsb3182/geo-workbench-web/commit/8f8ba18771826c8fdf6f4623c9fda5ef15b7f479) · [인프라 main fe2d57a](https://github.com/jsb3182/geo-workbench-infra/commit/fe2d57ac4707120b2ad8fe36e76fccc1c3e2b1a9) · [웹과 API 배포 성공](https://github.com/jsb3182/geo-workbench-infra/actions/runs/50423627200)
- [웹 브랜치 전체 시험](https://github.com/jsb3182/geo-workbench-web/actions/runs/50421475545)과 로컬 Chrome에서 각각 681건 통과, 로컬 GPU·전국 도로망 원본 및 어댑터가 필요한 LLM 시험 2건 생략. 처음 로컬에서 허용 목록에 없는 포트로 실행해 게시판 세 건이 시간 초과됐다. 허용된 5194에서 전체를 재실행했다.
- [지형·건물 생성](https://github.com/jsb3182/geo-workbench-infra/actions/runs/50421847866)은 Python 시험 13건과 색인·표고 검사 3건, [PostGIS 통합 검증](https://github.com/jsb3182/geo-workbench-infra/actions/runs/50421847739)을 통과했다. 건물 원본 서버가 연결을 거절한 경우에도 재시도하도록 수정했다. 배포 스크립트·API 회귀 66건 통과. 웹과 인프라 npm 감사에서 알려진 취약점 0건. HTTPS 전환과 보안 헤더, 비로그인 방문자의 게시판 권한·쿠키, 운영 버전과 표본 파일을 대조했다.
- [운영 색인](https://geo-workbench-33r.pages.dev/korea/index.json)을 다시 열어 지형 1,088장, 건물 1,236장, 외곽 1,403,529개와 변환 제외 28개를 확인했다. 압축 타일 합계는 약 271MiB다.
- 브이월드와 로컬 서버 등 외부 출처 및 지도 설정 요청을 차단한 새 Chrome에서 21개 구역 모두 강우 시계열을 계산했다. 별도로 기존 [거리](https://geo-workbench-33r.pages.dev/#street)와 [침수](https://geo-workbench-33r.pages.dev/#flood)에서도 브이월드 연결 실패 후 독립 자료로 서울 남산 경위도를 열었다.

|검증 구역|320m 사각형에 교차한 건물 외곽 수|
|---|---|
|서울 시청, 부산 해운대, 대구 동성로, 인천 송도, 광주 시청, 대전 시청, 울산 도심|64, 18, 212, 20, 8, 6, 16|
|세종 나성동, 경기 수원, 강원 춘천, 충북 청주, 충남 천안, 전북 전주, 전남 목포|15, 55, 28, 6, 16, 89, 3|
|경북 포항, 경남 창원, 제주 제주시, 강원 강릉, 경북 울릉 도동, 제주 서귀포, 독도|0, 34, 258, 16, 5, 65, 6|

포항 대표점 주변에는 색인에 든 건물이 없어 지형만 반영했다. 이 결과로 포항 전체의 제공 여부를 판단할 수 없다.

### 송도 비교 예시

등록 높이 2개를 포함한 건물 외곽 20개와 보간 표고 5.0~12.9m를 확인했다. 시간당 80mm의 비를 60분, 시간당 배수 10mm로 가정했다. 강우가 끝난 시점에 건물 밖 투수 면적을 20%에서 80%로 늘리면 1cm 이상 침수 면적이 24,016㎡에서 22,560㎡로 1,456㎡ 감소했다. 실제 송도의 관측값이나 사업 효과를 뜻하지 않는다.
