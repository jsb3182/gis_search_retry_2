# 12단계 · 여러 QGIS 사용자가 같은 레이어를 보는 방법

2026년 12월 14일 결정 · [개발 계획](roadmap.md) · [프로젝트 홈](../README.md)

**현재는 PostGIS·GeoTools를 유지하고 GeoServer 도입을 보류한다.** 확정한 한 시점의 면과 속성은 GeoPackage 사본으로 전달할 수 있다. 기관이 공통 주소로 최신 레이어를 받아야 한다는 요구는 아직 확인되지 않았다. 원본을 처리할 국내 상시 서버의 운영 조건도 정해지지 않았다. 이번 단계에서는 외부 서비스를 개설하거나 DB 권한을 바꾸지 않았다.

## 지금 두 사람이 같은 자료를 보려면

1. [공개 예제](https://jsb3182.github.io/geo-workbench-web/)에서 **필지 추출 예제**를 열고 **3개 필지 선택**을 확인한다. GeoPackage와 EPSG:5186을 유지한 채 **다운로드**를 한 번 눌러 `result.gpkg`를 받는다.
2. 담당자가 파일에 기준일과 버전을 붙인다. 예를 들어 `수림동_20261214_v1.gpkg`와 함께 좌표계, 레이어명, 필지 수, 아래 명령으로 얻은 SHA-256 값을 전달한다. 실제 업무 자료는 공유가 허용된 항목만 승인된 경로로 전달한다.
3. 두 사용자가 받은 파일을 각자 PC에 복사한 뒤 파일의 SHA-256을 담당자가 전달한 값과 대조한다. QGIS에서 파일을 끌어 놓고 `result` 레이어의 좌표계와 속성표를 확인한다. 새 판이 나오면 같은 절차로 새 파일을 받아 교체한다. 수정본은 별도 이름으로 저장한다.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\수림동_20261214_v1.gpkg
```

같은 파일의 복사본끼리 비교한다. 개별 다운로드는 생성 시각 등으로 파일 내용이 달라질 수 있다. [GeoPackage](https://www.geopackage.org/)는 SQLite 기반의 공간자료 교환 형식이다. 운영 교통 DB는 서울 PostgreSQL·PostGIS를 계속 사용한다. 네트워크 폴더의 한 파일을 여러 사용자가 동시에 수정하면 [파일 잠금과 동기화 문제](https://www.sqlite.org/useovernet.html)가 생길 수 있어 이 방식은 권하지 않는다.

## 필요한 기능별 판단

|사용 목적|권장 경로|확인할 점|
|---|---|---|
|같은 기준일의 도형과 속성을 QGIS에서 검토|버전이 표시된 GeoPackage 사본|파일을 배포한 뒤 변경한 내용은 기존 사본에 자동 반영되지 않는다.|
|여러 기기에서 많은 면을 확대·축소하며 조회|국내 API를 확보하면 기존 [PostGIS 벡터 타일](https://postgis.net/docs/ST_AsMVT.html)을 먼저 시험|현 구현은 타일 경계에서 도형을 자르고 좌표를 격자에 맞춘다. 정밀 면적 측정에는 원본 도형을 쓴다.|
|기관이 정한 색상·범례로 같은 화면을 표시|지도 이미지가 필요한 기관과 [WMS](https://www.ogc.org/standards/wms/)를 검토|이미지를 받는 방식으로는 원본 면과 전체 속성표를 전달할 수 없다.|
|항상 최신 도형을 조건별로 검색·다운로드|기관의 [QGIS 지원 버전](https://docs.qgis.org/latest/en/docs/user_manual/working_with_ogc/ogc_client_support.html)을 확인해 [WFS](https://www.ogc.org/standards/wfs/) 또는 [OGC API Features](https://docs.ogc.org/is/17-069r4/17-069r4.html)의 읽기 기능을 비교|지도에 보이는 범위로 제한해도 속성과 도형이 제공된다. 공개 가능한 필드와 최대 조회량을 먼저 정한다.|
|여러 담당자가 원본을 공동 편집|국내 업무망의 별도 편집 환경을 설계|사용자별 권한, 동시 변경 충돌, 변경 이력과 복구 절차가 필요하다. 공개 타일이나 공용 DB 계정을 편집 경로로 쓰지 않는다.|

## 운영 환경에서 확인한 범위

- [백엔드 API](https://github.com/jsb3182/geo-workbench-backend/blob/f15a51f4a67ca32b604d3ee49f9d0be7537f8fd2/src/main/java/kr/workbench/Api.java#L49-L52)에 `GET /api/tiles/{z}/{x}/{y}.pbf`가 있다. [타일 SQL](https://github.com/jsb3182/geo-workbench-backend/blob/f15a51f4a67ca32b604d3ee49f9d0be7537f8fd2/src/main/java/kr/workbench/Storage.java#L69-L82)은 `geo_features`에서 `id`와 도형을 가져와 `parcels` 레이어를 만든다. 지번·소유자 속성이나 교통 자료를 함께 제공하지 않는다.
- 12월 14일 확인 시 [배포 워크플로](https://github.com/jsb3182/geo-workbench-infra/blob/90c1b6a6a78a4169989b650e9ada10628de7033c/.github/workflows/deploy-web.yml)의 국내 업무 API 연결 조건이 충족되지 않았다. 공개 웹이나 서울 DB의 상태 조회 주소는 QGIS 타일 서비스 주소로 사용할 수 없다.
- [현재 DB 권한](https://github.com/jsb3182/geo-workbench-backend/blob/f15a51f4a67ca32b604d3ee49f9d0be7537f8fd2/src/main/resources/postgis.sql)은 API 역할에 `geo_features` 전체 행의 읽기를 허용한다. 기관별 분리가 필요하면 허용 뷰 또는 행별 정책, 인증과 권한 회수, 권한별 캐시 분리를 먼저 검증한다. 운영 DB나 API 계정을 방문자에게 배포하지 않는다.

## 검증 기록

### GeoPackage 배포본

[웹 a8045f4](https://github.com/jsb3182/geo-workbench-web/commit/a8045f400dbd5e03f532e0f1033b1e1379cc1138)의 합성 예제에서 내려받은 파일을 확인했다. 한 PC에서 두 개의 QGIS 4.2.0 프로세스가 사본을 하나씩 열어 동시에 읽었다. 두 계정의 권한 분리, 네트워크 동시 편집, 실사용 부하는 이번 검증 범위에 포함하지 않았다.

|검사 항목|결과|
|---|---|
|레이어와 속성|두 사본 모두 `result`와 EPSG:5186, 수림동 4-1~4-3의 번호·한글명·PNU 일치|
|도형|각 면의 유효성, 중심 위치 오차 1cm 미만, 면적 오차 0.01㎡ 이내 확인. 두 사본 각각 총 6,265.48㎡|
|수정 방지와 무결성|두 QGIS 레이어에서 편집 시작 거부. 열람 전후 원본과 두 사본의 SHA-256 일치|
|오류 검출|별도 시험 사본에서 한글명 변경, 면적이 같은 다른 위치로 도형 교체, 행 하나 누락을 각각 거부|

[검사 스크립트](../scripts/test-qgis-sharing.py)는 위 합성 예제 전용이다. QGIS가 설치된 Windows의 허브 폴더에서 아래와 같이 실행한다. 받은 원본은 그대로 두고 임시 사본은 검사 후 정리한다. 읽기 전용은 이 시험의 QGIS 레이어 설정이며 파일의 복제와 편집을 통제하는 보안 기능은 아니다.

```powershell
& 'C:\Program Files\QGIS 4.2.0\bin\python-qgis.bat' .\scripts\test-qgis-sharing.py "$HOME\Downloads\result.gpkg"
```

### 기존 벡터 타일 경로

- JDK 17에서 현재 백엔드의 기본 시험 17개가 통과했다. PostgreSQL 17.10과 PostGIS 3.6.2를 임시로 구동해 [별도 시험 2개](https://github.com/jsb3182/geo-workbench-backend/blob/f15a51f4a67ca32b604d3ee49f9d0be7537f8fd2/src/test/java/kr/workbench/PostgisTest.java)도 통과했다. 스키마를 두 번 적용하고 앱 역할과 브라우저 역할의 권한, 근접 조회, 타일 생성과 범위 검사를 확인했다.
- 테스트 전용 합성 사각형을 이용했다. 웹 프로필 Java API는 앱 역할을 부여한 임시 계정으로 실행했다. DB와 API는 `127.0.0.1`에만 바인딩했고 시험 후 종료했다. 운영 DB, 실제 필지, 신청받은 원본은 사용하지 않았다.
- 확대 단계 16의 대상 타일에서 50바이트의 MVT를 받았다. GDAL의 MVT 드라이버에서 `parcels` 피처 1개와 `id` 필드를 확인했다. 빈 타일은 0바이트, 범위를 넘는 타일 요청은 HTTP 400이었다.
- QGIS 4.2의 XYZ 벡터 타일 레이어에서 `http://127.0.0.1:<시험 포트>/api/tiles/{z}/{x}/{y}.pbf`를 사용했다. EPSG:3857로 표시한 시험 필지 중심과 동쪽 5km의 빈 구역을 비교했다. 420×420 화면에서 두 픽셀 간격으로 조사한 배경색 이외의 점은 각각 529개와 0개였다. 두 화면 모두 렌더링 오류가 없었다. 위 주소는 시험 때만 유효하다.

## 언제 다시 결정할까

기관이 **URL로 공통 레이어를 조회**해야 할 때 아래 항목을 확인한 후 별도 도입안을 만든다.

1. 필요한 기관, 클라이언트와 버전, 레이어, 갱신 주기, 예상 동시 사용자 수를 기록한다. 같은 그림이 필요한지, 피처와 속성 조회가 필요한지, 편집까지 필요한지 구분한다.
2. 제공 권한과 국외 반출 제한을 확인한다. 원본·요청 영역·로그·캐시·백업의 처리 위치, 국내 호스팅 비용과 장애 대응 담당자를 확인한다.
3. 격리 환경에서 허용된 합성 레이어로 접속·권한 회수, 기관 간 데이터 분리, 좌표계·축 순서, 대량 요청 제한과 이전 버전 복구를 검증한다. 요구한 표준을 현 구조로 충족하기 어려울 때 전용 서버의 운영비와 유지보수 부담을 비교한다.
