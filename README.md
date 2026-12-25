# geo-workbench

[서울 교통 자동 수집과 지도 반영 준비 · 무료 한도와 검증 범위](docs/seoul-traffic.md)

[필지·도로·통계 검증과 한국어 질문 개선](docs/verified-gis-results.md) · [내 위치 도로 비교와 짧은 통계지도 질문](docs/facility-routes.md)

[주변 시설과 카페 입지 질문 · 국내 자바 운영 후보](docs/nearby-talk.md) · [한국어 챗봇 개선과 서울 Java 검토](docs/seoul-release.md) · [자료별 이용조건과 보류 기준](docs/site-data-70-80.md)

한국의 주소와 필지를 조회하고 공간 데이터를 추출하거나 경계 오류를 검토하는 GIS 작업실이다. 이 저장소는 다섯 모듈의 진입점이다.

**[2D·3D 지도 열기](https://geo-workbench-33r.pages.dev/)**　[Windows 설치 파일](https://github.com/jsb3182/geo-workbench-desktop/releases/download/v0.2.2/GeoWorkbench-0.2.2.exe)　[릴리스와 SHA256](https://github.com/jsb3182/geo-workbench-desktop/releases/tag/v0.2.2)

[기기 AI와 대화 기억](docs/chat-device.md) · [일상어로 묻고 주변 장소 찾기](docs/chat-free.md) · [챗봇에 이어서 질문하기](docs/chat-turns.md) · [지적도·주제도 겹쳐 보기](docs/theme-layers.md) · [화면·디자인·Java·DB 파일 안내](docs/architecture.md) · [프론트엔드 소스](https://github.com/jsb3182/geo-workbench-web/tree/main/src) · [백엔드 소스](https://github.com/jsb3182/geo-workbench-backend/tree/main/src/main/java/kr/workbench) · [공개 API 함수](https://github.com/jsb3182/geo-workbench-infra/tree/main/functions)

[진행 현황과 개발 계획](docs/roadmap.md) · [3D 침수 비교와 QGIS 검증](docs/flood-comparison.md) · [12월 14일 QGIS 공유 검토](docs/map-sharing.md) · [12월 13일 작업일지](docs/worklog-2026-12-13.md)

[이전 버전 0.2.0의 검증 기록](docs/verification-2026-12-12.md) · [배포 버전과 설치 파일 확인](scripts/test-release.ps1)

## 공간정보 GIS 사용법

[주소 지오코딩과 역지오코딩](https://geo-workbench-33r.pages.dev/guides/geocoding/) · [GPS 좌표 변환](https://geo-workbench-33r.pages.dev/guides/coordinates/) · [연속지적도와 GIS 데이터 추출](https://geo-workbench-33r.pages.dev/guides/gis-data/) · [폴리곤 경계 공간분석](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/)

각 문서에서 해당 작업 도구를 열 수 있다. 작업 중에는 상단의 **GIS 사용법**을 누르면 새 탭에 문서가 열려 현재 파일과 지도를 유지한다.

## 전국 건물을 파일 없이 보는 방법

[전국 3D 거리 찾기](https://geo-workbench-33r.pages.dev/#street)에서 지역을 고르거나 **지도에서 선택**을 누르고 한 지점을 찍으세요. 주소와 장소 검색도 가능합니다. 방문자의 브라우저가 브이월드에서 직접 건물과 지형을 읽습니다. 건물을 누르면 제공된 높이와 면적을 확인하고 **건물 확대**로 가까이 볼 수 있습니다. 창문과 옥상 마감은 가상 표현입니다. [자료 출처와 운영 범위](docs/school-street.md#전국-자동-조회의-운영-범위)

## 통합건물 캐시로 같은 지역 다시 보기

국내 PC에서 [GeoServer 캐시](https://github.com/jsb3182/geo-workbench-infra/blob/main/docs/building-cache.md)를 만들면 [거리 상세](https://geo-workbench-33r.pages.dev/#street)에서 건물 배치와 입체 건물을 반복해서 볼 수 있습니다. 파일은 서버로 업로드하지 않습니다. [사용법과 실측 결과](docs/school-street.md#geoserver-건물-캐시)

## 3D 거리에서 통학로 살펴보기

[거리 상세](https://geo-workbench-33r.pages.dev/#street)에서 학교 주변을 검색하고 원하는 결과를 선택하세요. **통학로**에서 지면에 경로를 직접 그리면 수평 거리를 보면서 걸을 수 있습니다. **실내지도**는 보유한 층별 도면을 열고, **거리뷰**는 360도 사진이나 카카오 로드뷰로 주변을 확인합니다. 보도와 통행 가능 여부는 검증하지 않습니다. [사용법과 자료 범위](docs/school-street.md)

## 69단계 · 전국 고도·경사도·지형단면

[전국 지형](https://geo-workbench-33r.pages.dev/#terrain)에서 지역을 고르고 **고도·경사·단면 분석**을 누른다. 지형도의 한 지점을 선택하거나 경로를 그어 거리별 높이와 누적 상승·하강을 살펴볼 수 있다. [지형 분석 기준과 검증 기록](docs/terrain-profile.md)에 사용한 자료와 계산 방법, 챗봇이 지원하는 질문과 한계를 정리했다.

## 68단계 · 누락·미완료 지번 교정

[필지 검색](https://geo-workbench-33r.pages.dev/#parcels)에서 경계가 없거나 미완료인 지번을 골라 새 번호를 입력한다. [수정한 지번만 조회](docs/parcel-correction.md)하면 확인한 경계와 고치지 않은 항목은 그대로 남는다. [연속지적도와 브이월드 분석 기능 검토](docs/vworld-feasibility.md)에 API·다운로드·학습 조건과 27개 메뉴별 구현 범위를 정리했다.

## 67단계 · 다중 지번 조회 재개

[필지 검색](https://geo-workbench-33r.pages.dev/#parcels)에서 조회를 멈춰도 확인한 경계는 같은 탭에 남는다. [남은 지번 이어서 조회](docs/parcel-resume.md)로 미완료 지번부터 계속한다. 경계가 없는 지번은 따로 다시 확인할 수 있다. 모든 경계가 확인되어야 합치기와 면적 합계, 파일 저장이 가능하다.

## 66단계 · 브이월드 사용량 확인과 일괄 조회 재개

상단 열쇠 버튼에서 주소·장소·공간자료·건물 WFS 요청 횟수를 확인한다. [파일 일괄](https://geo-workbench-33r.pages.dev/#batch)에서 통신·인증·한도 오류로 중단되면 [미완료 행부터 이어갈 수 있다](docs/batch-resume.md). 이동량 추가 학습과 검증은 [로컬 AI 저장소](https://github.com/jsb3182/geo-workbench-ai/blob/main/TRAINING.md)에 기록했다.

## 65단계 · 주제도 표시 점검과 로컬 학습

[지적도·주제도](docs/theme-layers.md)에서 건물과 용도지역을 켜도 행정경계가 위에 남는다. 목록 순서나 사용자가 선택한 순서에 영향을 받지 않는다.

[시군구 이동량 질문 분류 실험](https://github.com/jsb3182/geo-workbench-ai/blob/main/TRAINING.md)은 로컬 전용이다. 공개 지도와 방문자용 챗봇에는 이동량 원본이나 학습한 모델을 연결하지 않는다.

## 64단계 · 3D 지도에서 누락 건물 자동 표시

[3D 지도](https://geo-workbench-33r.pages.dev/#3d)에서 줌 15 이상으로 확대하고 이동을 멈추세요. 중심 주변의 지면과 공개 건물을 대조해 누락 후보를 표시합니다. **자동 보완 N개**를 누르면 원본만 볼 수 있습니다. [사용법과 한계](docs/globe-fill.md)

## 63단계 · 전국 건물 자동 보완

[3D 지도](https://geo-workbench-33r.pages.dev/#3d)에서 원하는 곳으로 이동한 뒤 **건물 보완**을 누르세요. 거리 상세와 침수 실험에서도 브이월드 외곽을 공개 건물과 자동으로 비교합니다. **높이 근거**로 명시값과 추정값을 구분할 수 있습니다. [전국 자료와 검증 범위](docs/public-buildings.md)

## 62단계 · 전국 지형과 건물로 3D 거리와 침수 비교

[전국 지형](https://geo-workbench-33r.pages.dev/#terrain)에서 지역이나 경위도를 고르면 브이월드 연결 없이 주변 320m를 볼 수 있습니다. [침수 실험](https://geo-workbench-33r.pages.dev/#rain)에서 투수 면적에 따른 차이를 비교하세요. 재난 예보에는 사용할 수 없습니다. [사용 방법과 자료의 한계](docs/national-3d.md)

## 61단계 · 교차 검수 비교 보고서와 검색 안내

[엑셀 주소 변환](https://geo-workbench-33r.pages.dev/guides/excel-geocoding/)에서 주소 열을 정리하고 위도·경도를 찾는 예시를 확인하세요. [도로 최단거리와 거리표 검수](https://geo-workbench-33r.pages.dev/guides/distance-review/)에서 수정본까지 비교하면 **비교 보고서 엑셀 저장**으로 전후 판정과 오류를 네 시트에 정리할 수 있습니다. [보고서 사용 방법과 검색 개선 내역](docs/revision-report.md)

## 60단계 · 수정한 변화표의 오류 비교

[거리표 엑셀 검수](https://geo-workbench-33r.pages.dev/#geocoding)에서 파일 3개를 교차 검수한 뒤 **수정한 변화표 불러오기**를 누르세요. 첫 변화표와 수정본의 오류를 지도 번호별로 비교해 **해소·남음·신규**로 구분합니다. [수정 전후 비교 방법](docs/cross-revision.md)

## 59단계 · 교차 검수 오류 지도와 엑셀 저장

[단건 조회](https://geo-workbench-33r.pages.dev/#geocoding)와 [공간분석 대화](https://geo-workbench-33r.pages.dev/#chat)에서 **거리표 엑셀 검수 → 3개 파일 교차 검수**를 실행하세요. 핀이 붙은 장소명을 누르면 검수한 좌표로 이동합니다. **오류 엑셀 저장**으로 누락·대상 외·불일치와 변화표 자체 오류를 보관할 수 있습니다. [지도와 엑셀 사용법](docs/cross-error-map.md)

## 58단계 · 두 시점의 거리표와 변화표 교차 검수

[단건 조회](https://geo-workbench-33r.pages.dev/#geocoding) 또는 [공간분석 대화](https://geo-workbench-33r.pages.dev/#chat)에서 **거리표 엑셀 검수 → 3개 파일 교차 검수**를 여세요. 이전과 현재의 전체 거리표, 변화표를 넣으면 빠진 장소와 잘못 포함된 장소, 원본과 값이 다른 행을 찾습니다. [파일 준비와 결과 읽기](docs/distance-cross-check.md)

## 57단계 · 저장한 거리 변화표 자동 검수

[단건 조회](https://geo-workbench-33r.pages.dev/#geocoding)와 [공간분석 대화](https://geo-workbench-33r.pages.dev/#chat)의 **거리표 엑셀 검수**에서 변화표를 열어 보세요. 전체·저장 건수와 변화 유형, 정렬, 증감을 검수하고 오류가 있는 엑셀 행을 표시합니다. [오류별 확인 방법](docs/distance-change-review.md)

## 56단계 · 도로 거리 변화로 목적지 찾기

[공간분석 대화](https://geo-workbench-33r.pages.dev/#chat)에서 좌표 포함 거리표를 검수하고 **관심 장소 복원 → 재계산 비교**를 누르세요. **변화 유형**으로 표와 지도를 좁힌 뒤 **변화표 저장**으로 해당 목적지만 저장할 수 있습니다. 다시 불러올 전체 거리표는 **좌표 포함 → 엑셀 저장**을 이용하세요. [계산 기준과 두 파일의 차이](docs/distance-changes.md)

## 55단계 · 관심 장소 복원과 저장 거리 비교

[단건 조회](https://geo-workbench-33r.pages.dev/#geocoding) 또는 [공간분석 대화](https://geo-workbench-33r.pages.dev/#chat)에서 좌표 포함 거리표를 검수한 뒤 **관심 장소 복원 → 재계산 비교**를 누른다. 저장한 도로 거리와 이번 계산값의 차이, 연결 상태 변화를 확인한다. [사용법과 주의점](docs/distance-restore.md)

## 54단계 · 저장한 거리표 엑셀 검수

[단건 조회](https://geo-workbench-33r.pages.dev/#geocoding)와 [공간분석 대화](https://geo-workbench-33r.pages.dev/#chat)에서 **거리표 엑셀 검수**를 연다. 누락·중복과 건수 차이를 확인하고, 좌표가 있는 정상 파일은 지도에서 장소를 찾는다. [검수 방법과 지원 범위](docs/distance-review.md)

## 53단계 · 정렬한 거리 비교표 엑셀 저장

[거리 비교표](https://geo-workbench-33r.pages.dev/#geocoding)를 직선거리나 도로 최단거리로 정렬한 뒤 **엑셀 저장**을 누른다. 장소명과 주소는 기본으로 들어간다. 출발지와 목적지의 경위도는 **좌표 포함**을 선택한 경우에만 추가한다. [저장 방법과 엑셀 항목](docs/distance-excel.md)

## 52단계 · 여러 목적지까지의 거리 비교표

[장소 비교](https://geo-workbench-33r.pages.dev/#geocoding)에서 관심 장소를 담고 출발지 한 곳만 고르세요. **거리 비교표**에서 직선거리 또는 도로 최단거리 열 제목을 눌러 정렬하고, 행을 누르면 지도에서 경로를 볼 수 있습니다. [사용법과 계산 기준](docs/place-distances.md)

## 51단계 · 관심 장소를 한 지도에서 비교하기

[단건 조회](https://geo-workbench-33r.pages.dev/#geocoding)에서 **장소명**을 고르고 “중앙역”을 입력한 뒤 **장소 비교**를 누르세요. 여러 페이지에서 책갈피로 장소를 담고 **관심 장소 비교**에서 출발지와 도착지를 지정하세요. [두 지점 분석과 방향 전환](docs/place-compare.md)

## 50단계 · 검색 지역과 페이지 선택

[공간분석 챗봇](https://geo-workbench-33r.pages.dev/#chat)에 “중앙역에서 서울역까지 직선거리”라고 입력하세요. 출발지 선택창에서 시·도를 고르고 **지역 검색**을 누르세요. **다음**으로 결과를 넘긴 뒤 원하는 장소를 지도에서 확인할 수 있습니다. [지역 지정과 페이지 이동](docs/place-pages.md)

## 49단계 · 같은 이름의 장소 고르기

[공간분석 챗봇](https://geo-workbench-33r.pages.dev/#chat)에서 “중앙역에서 시청역까지 직선거리”라고 물어보세요. 여러 곳이 검색되면 지도 번호와 주소를 비교한 뒤 출발지와 도착지를 확정하세요. 단건 장소 검색과 필지·교통 기준점도 같은 방식으로 선택합니다. [선택과 취소 방법](docs/place-choice.md)

## 내 위치 조회

[지도](https://geo-workbench-33r.pages.dev/) 오른쪽 집 모양 아래 **내 위치 조회**를 누르거나 챗봇에서 “지금 나 어디야?”라고 물어보세요. 한 번씩 위치를 조회해 점과 위도·경도, 예상 오차를 표시합니다. [권한 설정과 사용법](docs/my-location.md)

## 48단계 · 한국어로 이어서 공간분석하기

[공간분석 챗봇](https://geo-workbench-33r.pages.dev/#chat)에서 “서울역이랑 용산역 얼마나 떨어져 있어?”라고 입력하고 거리 방식을 고르세요. 이어서 “반대로 차로 가면요?”라고 물어볼 수 있습니다. 필지 집계는 “전체 1천㎡ 이상 필지는 몇 개야?” 다음에 “그럼 평균은요?”처럼 같은 조건을 이어서 사용합니다.

[사용법과 검증 기록](docs/chat-intent.md) · [선택형 OpenMausBot 도구 연결](https://github.com/jsb3182/geo-workbench-ai/blob/main/OPENMAUSBOT.md) · [학습 모델과 실제 연결 시험](docs/chat-model-check.md)

## 47단계 · 중단한 주소와 필지 조회 이어가기

[파일 일괄](https://geo-workbench-33r.pages.dev/#batch)에서 대량 지오코딩이나 PNU 필지 조회를 중단하면 완료한 행을 먼저 저장할 수 있습니다. 공용 키 잔여 횟수가 없으면 개인 키를 적용하고 전송에 다시 동의해 남은 행부터 조회하세요. [사용법과 검증 기록](docs/batch-resume.md) · [챗봇 파인튜닝 확인과 OpenMausBot 연계 검토](docs/chat-model-check.md)

## 46단계 · 검수 프로젝트를 저장하고 이어서 작업하기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 **프로젝트 저장**을 누르면 레이어 설정과 필지 선택, 엑셀 대조 이력을 내 기기에 저장합니다. 나중에 원본 경계를 먼저 열고 **프로젝트 열기**에서 `.gwp.json`을 선택한 뒤 **프로젝트 복원**을 누르세요. 원본과 분석 결과, 경계 보정본은 따로 보관하세요. [복원 범위와 검증 기록](docs/snap-project.md)

## 45단계 · 검수 차이를 지도와 엑셀에서 확인하기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)의 저장 파일 검수 결과에서 **차이 사유**를 고르세요. 원본 필지가 연결된 항목은 **지도 이동**으로 확인하고, **차이 엑셀 저장**으로 조회한 모든 페이지를 한 번에 받을 수 있습니다. [사용법과 검증 기록](docs/history-differences.md)

## 44단계 · 저장한 필지 파일 다시 검수하기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 저장할 때와 같은 회차와 변화 유형을 고른 뒤 **저장 파일 검수**를 누르세요. GeoPackage와 엑셀을 다시 열면 누락·중복·건수 불일치가 표시됩니다. [판정 기준과 검증 기록](docs/history-file-check.md)

## 43단계 · 회차와 변화 유형별 파일 저장

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)의 **필지별 보기 → 엑셀 미리보기**에서 회차와 변화 유형을 고르세요. 목록의 모든 페이지에서 연결된 필지는 GeoPackage로, 도형 없는 항목은 엑셀로 따로 받을 수 있습니다. [QGIS와 엑셀에서 건수 확인하기](docs/history-export.md)

## 42단계 · 변화 유형에 해당하는 필지 전체 보기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 회차별 변화 유형을 고르고 **전체 지도 보기**를 누르세요. 모든 페이지의 해당 필지를 주황색으로 강조하고 화면에 맞춰 확대합니다. 숨긴 필지는 강조하는 동안만 보이며, 도형이 없는 항목 수와 오류 건수도 확인할 수 있습니다. [사용법과 검증 기록](docs/history-extent.md)

## 41단계 · 변화 유형에서 필지 찾기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)의 필지별 이력에서 항목을 선택하세요. **엑셀 미리보기 → 회차별 변화 건수 → 변화 유형**을 누르면 원본 행별 오류 건수가 나옵니다. **지도**로 도형과 속성표를 확인하고 돌아와도 검색과 선택, 목록 위치가 유지됩니다. [사용법과 검증 기록](docs/history-parcels.md)

## 40단계 · 회차별 변화 상세와 게시판

[필지 이력의 변화 건수](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/#history-detail)를 눌러 다섯 유형의 건수와 합계를 대조한다. 상단 [게시판](https://geo-workbench-33r.pages.dev/#board)에서 공지를 읽고 질문과 제안을 검색하거나 새 글을 쓸 수 있다. 일반 글은 작성한 브라우저에서 수정한다. 교통은 수집 주기가 지났거나 빠진 자료를 확인하고 서울 PostGIS에 변경분만 반영한다. [사용법과 검증 기록](docs/history-detail.md)

## 39단계 · 선택 이력 엑셀 미리보기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)의 **수정 이력 → 필지별 보기**에서 항목을 고르고 **엑셀 미리보기**를 펼친다. 저장 전에 회차별 기록 항목 수와 변화 건수를 확인할 수 있다. [표 읽는 법과 검산 기록](docs/history-preview.md)

## 38단계 · 조회한 필지 이력 한 번에 선택

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)의 **수정 이력 → 필지별 보기**에서 조건에 맞는 모든 페이지를 한 번에 선택한다. **일괄 선택 취소**는 마지막에 더한 항목만 해제한다. [선택 범위와 검산 결과](docs/filtered-history.md)

## 37단계 · 선택한 이력만 엑셀로 저장

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 **수정 이력 → 필지별 보기**로 이동해 필요한 행을 체크한다. **선택 이력 엑셀 저장**은 고른 항목의 모든 회차만 저장한다. 기존 전체 이력 저장도 그대로 사용할 수 있다. [두 파일의 차이와 검증 기록](docs/selected-history.md)

## 36단계 · 필지별 오류 이력 조회

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 **수정 이력 → 필지별 보기**로 들어가 원본 행을 검색한다. 한 필지의 여러 회차를 펼쳐 해결과 재발을 확인하고 도형이 있으면 지도로 이동한다. [검색 방법과 검증 기록](docs/parcel-history.md)

## 35단계 · 여러 수정본에서 재발한 오류 찾기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 같은 선택 그룹의 수정본을 순서대로 열고 **수정 이력**을 펼친다. 회차마다 계속 남은 오류와 해결 후 재발한 오류를 구분하고 필지 위치를 확인한다. 두 시트의 엑셀로 이력을 저장할 수 있다. [판정 예시와 대용량 시험 기록](docs/revision-history.md)

## 34단계 · 검토 필지를 QGIS에서 확인하기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 수정본 오류를 고르면 같은 필지의 경계를 한 번만 저장하고 해당 오류를 별도 표로 연결한다. 도형을 찾을 수 없는 오류만 엑셀로 따로 받을 수 있다. [QGIS에서 두 표 열기와 검증 기록](docs/review-parcels.md)

## 33단계 · 남은 오류 검토와 선택 엑셀 저장

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 수정 전후를 비교한 다음 남은 오류를 여러 페이지에서 골라 검토 완료 또는 보류로 표시한다. 선택 내역과 실제 대조 결과를 구분해 엑셀로 저장할 수 있다. [선택 방법과 검토표 해석](docs/group-review.md)

## 32단계 · 수정 전후 오류 비교

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 같은 선택 그룹 GeoPackage에 수정 전후 엑셀을 대조한다. 잔여·신규·해결과 연결할 수 없는 항목을 구분하고, 지도에서 필지를 찾거나 요약과 전체 내역을 엑셀로 저장한다. [비교 기준과 사용법](docs/group-changes.md)을 참고한다.

## 31단계 · 대조 오류 검토와 엑셀 저장

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 비교 오류를 유형과 엑셀 행 번호로 찾는다. 원본 행이 남아 있으면 지도와 속성표에서 해당 필지를 확인한다. [전체 오류 검토표](docs/group-issues.md)는 검색 조건에 관계없이 모든 오류를 저장하며 좌표와 속성값을 제외한다.

## 30단계 · 저장한 그룹을 지도에서 다시 비교하기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 선택 그룹 GeoPackage를 열면 그룹별 색과 통계가 복원된다. 엑셀을 함께 열거나 복원 표의 **엑셀로 대조**를 누르면 원본 행의 누락·중복과 면적 차이를 확인할 수 있다. [사용법과 검증 기준](docs/reopen-groups.md)을 참고한다.

## 29단계 · 여러 그룹을 한 GeoPackage에 저장하기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)의 **거리 구간 → 여러 그룹 비교**에서 선택한 그룹들을 한 레이어로 저장한다. 필지 전체 경계와 구간에 걸친 부분 중 하나를 고른다. [QGIS에서 열기와 엑셀 대조](docs/group-package.md)를 참고한다.

## 28단계 · 같은 거리에서 여러 지목 비교하기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 **면 분석 → 거리 구간**을 계산하고 B 레이어의 지목이나 용도지역 열을 고른다. **여러 그룹 비교**를 켜면 최대 8개 그룹을 지도에서 색으로 구분하고 고유 필지 수와 교차 면적을 비교할 수 있다. [비교 엑셀과 합계 기준](docs/band-compare.md)을 참고한다.

## 27단계 · 거리 구간과 속성으로 필지 찾기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 **면 분석 → 거리 구간**을 계산하고 속성값을 누르면 해당 필지의 전체 경계가 강조된다. 행 번호로 원본을 확인하고 선택한 필지만 엑셀이나 GeoPackage로 저장할 수 있다. [선택 범위와 파일 구성](docs/band-selection.md)을 참고한다.

## 26단계 · 거리 구간과 필지 속성 교차 집계

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)의 **면 분석 → 거리 구간**을 계산한 뒤 지목이나 용도지역 열을 선택한다. 각 거리 구간에서 속성별 필지 수와 교차 면적을 비교하고 엑셀로 내보낼 수 있다. [사용법과 3D 렌더링 점검 기록](docs/band-groups.md)을 참고한다.

## 25단계 · 거리 구간별 필지 통계와 엑셀 비교

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)의 **면 분석 → 거리 구간**에서 사업 구역 바깥을 2~5개 띠로 나눈다. 지도에서 구간을 확대하고 엑셀에서 필지 수와 교차 면적의 증감 및 원본 행별 비율을 비교한다. [집계 기준과 검증 예시](docs/distance-bands.md)를 참고한다.

## 24단계 · 교차 면적과 비율로 필지 선별하기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)의 **버퍼 → 영향권 필지 찾기**에서 최소 교차 면적과 비율을 입력한다. 지도와 표에서 선별한 필지를 확인하고 엑셀로 목록과 적용 기준을 함께 저장한다. [선별 예시와 저장 기준](docs/impact-filter.md)을 참고한다.

## 23단계 · 영향권 필지 찾기

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 만든 버퍼나 바깥 띠를 다른 레이어와 바로 비교한다. 완전히 들어온 필지와 일부만 겹친 필지의 교차 면적과 비율을 확인하고 원본 행 번호로 지도에서 찾아본다. 필지 전체 경계를 분류별로 저장할 수 있다.

[사용 예시](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/#impacts) · [집계 기준과 QGIS 대조](docs/buffer-parcels.md)

## 22단계 · 거리별 버퍼와 바깥 띠

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에 면 레이어를 올리고 **면 분석 → 버퍼**에서 거리를 정한다. 겹친 부분을 한 번만 세거나 각 필지를 따로 계산한다. 원본을 뺀 바깥 띠와 원본을 포함한 전체 버퍼를 지도에서 비교하고 각각 GeoPackage로 저장할 수 있다.

[버퍼 사용법](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/#buffer) · [계산 기준과 QGIS 대조](docs/layer-buffer.md)

## 21단계 · 속성값별 디졸브

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에 면 레이어를 추가하고 **면 분석 → 디졸브**에서 기준 열을 고른다. 그룹별 원본 건수, 합치기 전후 면적과 차감한 면적을 비교하고 표에서 원하는 그룹을 지도에 강조한다. 전체 순면적이 필요하면 **전체를 한 그룹으로**를 선택한다.

[계산 예시와 사용법](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/#dissolve) · [저장 필드와 QGIS 검증 기록](docs/layer-dissolve.md)

## 20단계 · 잘라내기와 차집합

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에 2D 면 레이어 두 개를 추가한다. **면 분석**에서 잘라내기나 차집합을 고르고 A에 필지, B에 사업 구역을 지정하면 구역 안팎의 면적을 함께 볼 수 있다. 두 결과를 각각 지도에 표시하고 GeoPackage로 저장할 수 있다.

[계산 예시](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/#partition) · [QGIS 대조와 검증 기록](docs/layer-intersection.md#partition)

## 19단계 · 두 레이어 교차 영역 추출

[스냅 검수](https://geo-workbench-33r.pages.dev/#snap)에서 두 면 레이어를 추가한 뒤 **면 분석 → 교차**를 선택한다. 두 입력에서 각각 전체 면이나 선택한 면을 고른다. 겹치는 부분은 새 결과 레이어로 확인하고 원본 행 번호와 면적을 담아 GeoPackage로 저장할 수 있다.

[교차 분석 사용법](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/#intersection) · [QGIS 대조와 검증 기록](docs/layer-intersection.md)

## 18단계 · 첫 침수와 최고 수심 시각 바로가기

[침수 실험](https://geo-workbench-33r.pages.dev/#flood)에서 건물 밖 지면을 누르고 **수심 그래프**를 연다. **첫 침수** 또는 **최고 수심 · 시각**의 숫자를 누르면 재생이 멈추고 해당 시각으로 이동한다. 한 지점의 두 강우 조건이나 같은 조건에서 최대 세 지점의 누적 침수 시간도 확인할 수 있다.

[시각 이동 사용법](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/#rain-jumps) · [재현 순서와 검증 기록](docs/flood-comparison.md#time-jumps)

## 17단계 · 한 강우 조건에서 세 지점의 수심 비교하기

[침수 실험](https://geo-workbench-33r.pages.dev/#flood)을 계산한 뒤 지면을 누르고 **수심 그래프 → 지점 비교**를 연다. 두 곳을 더 고르면 세 곳의 수심과 침수 시간을 한 그래프에서 볼 수 있다. A·B 조건을 바꿔도 시각과 지점을 유지한다.

[지점 비교 사용법](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/#rain-points) · [재현 방법과 검증 기록](docs/flood-comparison.md#point-comparison)

## 16단계 · 선택 지점 수심 그래프

[3D 침수 실험](https://geo-workbench-33r.pages.dev/#flood)을 계산하고 건물 밖 지면을 누른 뒤 **수심 그래프**를 연다. A 실선과 B 점선은 같은 칸의 수심이고 색 띠는 수심 1cm 이상인 구간이다. 그래프를 누르면 지도도 해당 시각으로 이동한다.

[그래프 사용법](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/#rain-depth) · [수림동 재현 사례와 검증 기록](docs/flood-comparison.md#depth-chart)

## 15단계 · 처음 잠긴 시각과 누적 침수 시간 확인하기

[3D 침수 실험](https://geo-workbench-33r.pages.dev/#flood)을 계산한 뒤 **시간 지도**를 누른다. 처음 잠긴 곳과 오래 잠긴 곳을 나눠 보고, **종료 시 침수만**으로 마지막 시점에 남은 구역을 확인한다. 지면을 누르면 침수 횟수도 표시된다.

[합성 실험과 QGIS 검증](docs/flood-comparison.md#timing-map)에 2분 간격의 집계 방법과 한계를 기록했다. 실험이 끝난 뒤의 침수 여부는 알 수 없다. 실제 침수 예보나 대피 판단에 사용할 수 없다.

## 14단계 · 침수 위치가 달라진 곳 찾기

[3D 침수 실험](https://geo-workbench-33r.pages.dev/#flood)에서 두 강우 조건을 계산한 뒤 표의 **증감 지도**를 누른다. 같은 시각에 한 조건에서만 잠긴 곳과 두 조건 모두 잠긴 곳의 수심 변화를 확인할 수 있다.

[수림동 36분 예제와 QGIS 확인 방법](docs/flood-comparison.md#change-map)에서는 전체 침수 면적이 64㎡ 늘지만 침수 여부가 달라지는 구역은 9,728㎡다. 조건별 차이를 보여 주는 가상 실험이므로 실제 침수 예보나 대피 판단에 사용할 수 없다.

## 13단계 · 같은 지역의 두 강우 조건 비교하기

[3D 침수 실험](https://geo-workbench-33r.pages.dev/#flood)에서 지역을 정하고 **비교 조건 추가**를 누른다. 두 조건을 계산하면 같은 시각의 침수 면적과 최대 수심을 비교할 수 있다. 지도에서 한 지점을 누르면 그 위치의 수심 차이를 확인할 수 있다.

실제 지형의 계산 결과는 위치를 뺀 시간별 집계 CSV로 저장한다. [합성 지형으로 연습](https://jsb3182.github.io/geo-workbench-web/#flood)에서는 격자도 GeoPackage로 저장해 [QGIS에서 대조](docs/flood-comparison.md)할 수 있다. 가상 실험이므로 실제 재난 예보나 대피 판단에 사용할 수 없다.

## 12단계 · 같은 레이어를 QGIS에서 검토하기

[합성 지도](https://jsb3182.github.io/geo-workbench-web/)의 **필지 추출 예제**에서 GeoPackage를 한 번 내려받고 각자 사본을 연다. 같은 파일인지 SHA-256으로 확인한 뒤 `result` 레이어에서 필지 3개와 EPSG:5186을 확인한다. [공유 절차와 시험 결과](docs/map-sharing.md)에 원본과 사본을 비교하는 방법과 기존 벡터 타일의 제공 범위를 정리했다. 현 단계에서는 PostGIS·GeoTools를 유지한다.

## 11단계 · 한국어로 필지 분석하기

1. [공간분석 챗봇](https://geo-workbench-33r.pages.dev/#chat)에 “전체 1000㎡ 이상 필지 개수”를 입력한다. 검색한 필지, 스냅 검수의 도면, 엑셀 연결 결과 또는 추출한 면 중 하나를 고른다. 자료가 없으면 가상 필지 3개로 연습할 수 있다.
2. 범위와 조건을 확인하고 **분석 실행**을 누른다. “현재 화면 500㎡ 이하 필지 평균 면적”, “여기 반경 500m에 걸치는 필지 면적 합계”도 사용할 수 있다. 결과에서 레이어 이름, 전체·해당 건수와 계산 기준을 확인한다. 자세한 내용은 [분석 사용법](https://geo-workbench-33r.pages.dev/guides/chat/#parcels)에 있다.
3. 공개판은 설치 없이 브라우저에서 해석하고 계산한다. 이 PC의 Qwen을 선택하면 질문만 로컬 추론기에 전달하고 조건이 일치할 때 계산한다. [학습과 평가 기록](https://github.com/jsb3182/geo-workbench-ai/blob/main/TRAINING.md#spatial)에서 필지와 경로에 다른 모델을 쓰는 이유를 확인할 수 있다.

## 10단계 · 엑셀과 공간자료 연계

1. [파일 일괄](https://geo-workbench-33r.pages.dev/#batch)에서 CSV나 XLSX 첫 시트를 연다. 자동 추천된 주소 열을 확인한다. 19자리 필지 고유번호(PNU)는 엑셀에서 처음부터 텍스트로 저장한다.
2. 검색한 필지나 스냅 검수에서 불러온 도면을 선택하고 **공간자료 열**을 지정해 **필지 연결**을 누른다. 도면과 표의 대조는 브라우저에서 한다. 실제 좌표나 경계를 새로 조회하려면 [브이월드 조회 방법과 전송 범위](https://geo-workbench-33r.pages.dev/guides/geocoding/#batch)를 확인한다.
3. 중복·미일치·실패를 따로 보고 잘못된 입력만 고친 뒤 **표시한 행 다시 처리**를 누른다. Excel·CSV에는 해당 필터의 모든 페이지와 원본 행 번호가 들어간다. 필지 GeoPackage에는 성공한 경계를 한 번씩 담는다. 합계와 중복 사유는 전체 보고서에서 확인한다.

## 9단계 변경 사항

- [2D 스냅 검수 열기](https://geo-workbench-33r.pages.dev/#snap)에서 레이어를 끌어 순서를 바꾸고 표시와 투명도를 조절한다. 지도에서 숨긴 레이어도 검수와 전체 파일 저장에 포함한다.
- 표 아이콘을 눌러 속성을 검색한다. 표와 지도에서 여러 면을 선택하고 GeoPackage·SHP ZIP으로 따로 저장한다. 보정 전후 비교에서 오류 위치로 확대하면 양쪽 화면을 같은 축척으로 볼 수 있다.
- [제작자 소개](https://geo-workbench-33r.pages.dev/guides/creator/)에서 정성범의 GIS 프로젝트를, [참고 자료와 출처](https://geo-workbench-33r.pages.dev/guides/about/)에서 공개 자료와 모듈별 소스 코드를 확인한다.

## 8단계 변경 사항

- [스냅 검수](https://geo-workbench-33r.pages.dev/guides/spatial-analysis/)에서 기준 레이어와 보정 허용오차를 고른다. 오류를 선택해 보정하면 다시 검사하며 실행 취소로 직전 변경을 되돌린다.
- 원본과 별도로 GeoPackage 또는 SHP ZIP을 저장한다. 검토 사유와 남은 오류는 CSV·Excel 보고서로 내려받는다. 2차원 면을 지원하며 SHP 속성은 UTF-8 문자로 저장한다.
- 사이트는 로그인 없이 접속할 수 있다. 공개 웹에서 파일 검수는 브라우저가 처리한다. 지도와 주소 조회에는 브이월드를 사용한다. Windows 0.3.0은 PC에서만 검증했고 공개 설치판은 0.2.2를 유지한다.

## 7단계 변경 사항

- [지오 워크벤치](https://geo-workbench-33r.pages.dev/)의 검색용 이름에 geo-workbench와 지오워크벤치를 함께 명시했다. 검색 결과가 나오지 않으면 주소창에 `geo-workbench-33r.pages.dev`를 입력한다.
- 필지의 법정동 코드와 공간자료 추출의 읍면동 코드를 분리했다. 입력을 바꾸면 이전 선택과 그에 의존하는 결과를 지우고 뒤늦은 응답을 무시한다. 지도 타일이 늦게 실패해도 입력 오류 안내가 먼저 보인다.
- 스냅 검수에서 대향 경계의 단면을 비교해 가운데만 벌어진 10cm 틈을 찾고, 모서리만 가까운 경우를 제외한다. 원본 ID, SHP 레코드 번호 또는 GeoPackage 정수 기본키가 있으면 결과에 표시한다.
- 공개 웹에서 검수 작업량을 제한하고 공용 키 조회 횟수를 탭 안에서만 센다. 선택형 터널은 업무 API와 분리했다. 운영 지도의 브이월드 요청은 국내 서비스로 직접 보낸다.

## 배포 상태

[12월 14일 배포 실패 원인과 복구 기록](docs/deployment-check-2026-12-14.md) · [운영 버전](https://geo-workbench-33r.pages.dev/revision.txt) · [데모 버전](https://jsb3182.github.io/geo-workbench-web/revision.txt)

|항목|확인한 범위|
|---|---|
|[운영 지도](https://geo-workbench-33r.pages.dev/)|브이월드 하이브리드와 3D 건물, 도로명·지번·장소 검색, 필지와 레이어 조회를 지원한다. [GitHub Pages 예비 주소](https://jsb3182.github.io/geo-workbench-web/)에서도 실행할 수 있다. 예비 주소에서는 합성 지도로 시작한다.|
|[Windows 앱](https://github.com/jsb3182/geo-workbench-desktop/releases/tag/v0.2.2)|자바 런타임을 포함한 서명 없는 64비트 설치판이다.|
|[서울 DB 점검](https://github.com/jsb3182/geo-workbench-infra/actions/workflows/keepalive-supabase.yml)|Supabase 서울에 PostGIS를 적용했다. 상태 전용 함수가 SQL 응답과 공간 확장 및 테이블 존재 여부를 확인한다. 매 3일 점검한다.|
|[Java 컨테이너](https://github.com/jsb3182/geo-workbench-backend/actions/workflows/container.yml)|격리된 PostGIS에서 검증하고 GHCR에 게시했다. 실제 좌표 처리는 국내 호스팅과 연결 경로 검증이 필요하다.|

서울 DB의 두 테이블에는 행 수준 보안을 적용했다. 일반 클라이언트의 테이블 직접 접근을 차단했고, 상태 함수는 성공 여부만 반환한다. [운영 가이드](https://github.com/jsb3182/geo-workbench-infra#readme)에서 실행 리전과 점검 범위를 확인할 수 있다.

## 지도 보기

[운영 지도](https://geo-workbench-33r.pages.dev/)는 서울시청 주변 2D 하이브리드로 시작한다. 오른쪽 위의 **3D**를 누르면 브이월드 지형과 건물이 표시된다. 건물 표시, 기울기와 회전을 조절하고 기본·위성·하이브리드 사이를 전환할 수 있다. **2D**로 돌아오면 같은 위치를 평면에서 볼 수 있다. 주소를 검색하거나 지도 위 한 지점을 누르면 브이월드에 직접 조회한다.

## 주소와 필지 찾기

1. **장소명**으로 서울시청을 검색하면 이름이 일치하는 결과가 먼저 보인다. **도로명주소**로 서울특별시 중구 세종대로 110을 검색할 수도 있다.
2. **지번주소**로 서울특별시 중구 태평로1가 31을 검색한 다음 **이 필지 조회**를 누르면 경계를 확인할 수 있다. **필지 검색**에서는 법정동 코드와 지번 목록을 입력한다. 여러 지번은 쉼표나 줄바꿈으로 나눈다.
3. **데이터 추출**에서 지도 영역, 선택 필지, 읍면동 중 하나로 조회 범위를 정한다. 공개판은 한 번에 최대 1,000건을 표시한다. 실제 주소 파일은 **파일 일괄**에서 처리한다. 공용 키로 일괄 조회할 수 있는 잔여량은 이 탭의 20회에서 이미 보낸 요청 수를 뺀 값이다.

공개판은 운영 주소에서만 공용 지도 키를 받는다. 검색어와 조회 영역은 국내 브이월드에 직접 요청한다. [사이트맵](https://geo-workbench-33r.pages.dev/sitemap.xml)과 [검색 로봇 안내](https://geo-workbench-33r.pages.dev/robots.txt)는 배포 때 외부에서 읽을 수 있는지 확인한다.

## 스냅 검수

웹의 **스냅 검수 → 레이어 추가**에서 GeoJSON, SHP 또는 SHP ZIP, GeoPackage 파일을 여러 개 선택한다. 파일을 합쳐 최대 20MB, 면 레이어 8개까지 검사한다. 웹에서는 면 2만 건, 정점 40만 개, 비교 후보 10만 쌍, 작업당 60초를 한도로 둔다. SHP의 .prj를 함께 선택하거나 좌표계를 직접 지정한다. GeoPackage에서는 면 테이블마다 한 레이어로 센다. 레이어별 또는 레이어 간 검사를 선택할 수 있다. 도형은 브라우저에서만 처리하고 원본 파일을 변경하지 않는다. [검수 범위와 보정 기준](https://github.com/jsb3182/geo-workbench-web#스냅-검수)

## 합성 예제 사용하기

1. 웹에서 **필지 추출 예제**를 누른다. 수림동 가상 필지 3개가 선택된다. 좌표계를 선택한 뒤 GeoPackage 또는 CSV를 내려받는다.
2. **경계 검수 예제**에서 3cm 떨어진 경계와 보정 전후 면적을 비교한다. 오류 행을 누르면 해당 위치로 확대한다.
3. **위치 브리핑 예제**를 누르고 근거 JSON을 연다. 공개판은 브라우저가 계산한 결과를 보여준다. 로컬 앱에서는 Ollama를 연동할 수 있다.

|기능|공개 웹|로컬 Windows 앱|
|---|---|---|
|지도와 주소|브이월드 2D·3D, 도로명·지번·장소 검색과 클릭 위치 조회, 수림동 합성 예제|브이월드 키와 선택적 geocoder-kr 연동|
|입출력|CSV·XLSX 읽기, 조회 결과 GPKG와 CSV 출력|GeoTools 기반 GPKG·SHP.zip·CSV 출력, 폴더 읽기|
|검수|GeoJSON·SHP·GeoPackage 면 레이어 최대 8개, 레이어 내부와 레이어 간 검수|웹과 동일한 8개 면 레이어 검수, 로컬 기록 저장|
|위치 안내|좌표 계산|OpenAI 호환 모델과 증거 데이터, SQLite 기록|

실제 지적 정보와 개인 주소를 공개 데모의 예제로 사용하지 않는다. 공개판은 Cloudflare Pages와 GitHub Pages에서 실행되며 업무용 백엔드나 Supabase에 연결하지 않는다. 공용 브라우저 키는 등록한 Cloudflare 운영 주소에만 제공하며 방문자에게 보인다. 예비 주소는 합성 지도로 시작한다. 실지도와 예제 지도는 분리했다. 실제 배경지도 출처는 국토교통부 브이월드다.

## Windows 64비트

설치 파일에는 Java 17 런타임이 들어 있다. 디지털 서명이 없는 설치판이므로 [체크섬](https://github.com/jsb3182/geo-workbench-desktop/releases/download/v0.2.2/GeoWorkbench-0.2.2.exe.sha256)과 대조한다.

```powershell
Get-FileHash .\GeoWorkbench-0.2.2.exe -Algorithm SHA256
```

시작 메뉴에서 GeoWorkbench를 실행하면 127.0.0.1의 임의 포트로 브라우저가 열린다. 실제 주소 조회 전 브이월드 키를 설정한다. 지오코더 미연결이나 미일치 시 브이월드로 주소가 전달될 수 있다. 외부 전송이 불가능한 자료를 입력하지 않는다. 서버 프로세스는 창을 닫은 뒤 작업 관리자에서 종료한다. 로컬 파일 폴더 설정은 [데스크톱 안내](https://github.com/jsb3182/geo-workbench-desktop#readme)를 참조한다.

## 모듈과 처리 흐름

|저장소|역할|
|---|---|
|[geo-workbench-web](https://github.com/jsb3182/geo-workbench-web)|Vue 3, MapLibre GL JS, 브이월드 WebGL 3.0과 KRDS 작업 패널|
|[geo-workbench-backend](https://github.com/jsb3182/geo-workbench-backend)|Java 17, eGovFrame Boot 5.0.1, JTS, GeoTools, PostGIS API|
|[geo-workbench-ai](https://github.com/jsb3182/geo-workbench-ai)|GIS·법정동·KTDB 자료 처리, QLoRA 학습·평가, 로컬 경로·필지 질문 해석|
|[geo-workbench-desktop](https://github.com/jsb3182/geo-workbench-desktop)|웹 정적 파일과 API 통합, jpackage 설치 파일 제작|
|[geo-workbench-infra](https://github.com/jsb3182/geo-workbench-infra)|배포 워크플로, Uptime Kuma, 선택형 터널, 서울 DB 적재|

```mermaid
flowchart LR
  web[지도 작업실] --> api[국내 또는 로컬 API]
  web --> tiles[브이월드 WMTS와 WebGL 3D, 주소·장소·필지·레이어 조회]
  api --> local[로컬 geocoder-kr]
  api --> vworld[브이월드 주소 및 레이어]
  api --> jts[JTS와 GeoTools]
  api --> db[SQLite 또는 서울 PostGIS]
  api --> llm[로컬 Ollama 또는 국내 모델]
  ai[GIS 및 한국어 질의 자료] --> train[로컬 GPU 학습과 평가]
  train -. 검증한 모델만 수동 반영 .-> llm
```

- [geocoder.gimi9.com](https://geocoder.gimi9.com/)과 [gisman/geocoder-kr](https://github.com/gisman/geocoder-kr)을 참고했다. geocoder-kr은 [CC BY-NC 4.0](https://github.com/gisman/geocoder-kr/blob/main/LICENSE)의 저작자 표시·비상업적 무료 이용 조건을 준수한다. 상업 이용은 제공자와 협의한다. 지오코더 DB는 배포물에 포함되지 않는다.
- 브이월드와 연속지적도 원본 좌표의 국외 반출을 금지한다. 국내 처리를 확인한 서버와 DB에만 연결한다. 해외 정적 호스팅에는 소스에서 빌드한 웹 화면과 합성 예제만 배포하며 사용자 좌표와 검색어는 보내지 않는다. 키·비밀번호와 학습 산출물은 커밋하지 않는다.

## 개발과 운영

```powershell
git clone https://github.com/jsb3182/gis_search_retry_2.git
Set-Location gis_search_retry_2
foreach ($part in 'web','backend','ai','desktop','infra') {
    git clone "https://github.com/jsb3182/geo-workbench-$part.git"
}
.\geo-workbench-ai\scripts\init-data.ps1
```

데이터 초기화는 E:가 있는 로컬 학습 환경에서만 필요하다. E:\geo_ai_data 아래 datasets에는 학습·평가용 JSONL, cache에는 모델 캐시, outputs에는 체크포인트와 어댑터, geocoder_db에는 로컬 DB를 저장한다. 코드·환경설정·가상환경·저장소는 모두 분리한다.

개발 시 백엔드에서 LOCAL_PORT=18761을 지정한 뒤 Maven으로 패키징하고 웹에서 npm ci와 npm run dev를 실행한다. 테스트와 실행 명령은 모듈별 README에 있다. 최초 합성 자료 800건과 평가 자료 200건에 경로·KTDB·필지 질의를 더해 v0.5.0은 학습 3,254건, 평가 572건으로 검증했다. 학습·평가는 별도 GPU 작업이다.

서버 측 대량 처리와 공간자료 추출에는 국내 API와 서버 전용 DB 계정, 별도의 브이월드 키를 준비한다. [운영 가이드](https://github.com/jsb3182/geo-workbench-infra#readme)에 등록 위치, 리전 조건과 모니터링 절차가 있다. 무료 서비스의 상시 가동은 보장되지 않는다.

### 설치 없이 쓰는 공간분석

[공개 챗봇](https://geo-workbench-33r.pages.dev/#chat)에서 한국어로 장소 두 곳의 최단거리, 반경, 면적과 도심 소통정보를 요청할 수 있다. [사용법](https://geo-workbench-33r.pages.dev/guides/chat/)과 [jsb3182의 제작자 소개 및 출처](https://geo-workbench-33r.pages.dev/guides/about/)를 참고한다. 공개판은 브라우저의 경량 분류기와 공개 도로망을 사용하고 로컬 Qwen과 KTDB 원본은 별도로 관리한다.
