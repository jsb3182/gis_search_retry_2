# 화면과 서버, 데이터베이스를 수정하는 위치

2026년 12월 16일 · [사용자 기능과 개발 계획](roadmap.md) · [지도 작업실](https://geo-workbench-33r.pages.dev/)

37단계까지의 작업 순서와 화면을 유지하면서 Vue 3 화면, 디자인, Java 업무 처리와 데이터 접근을 나눴다. 기존 다섯 저장소 안에서 변경했다. DB 전용 디렉터리는 실행 주체에 따라 Java 서버와 교통 배치에 각각 있다.

## 수정할 파일 찾기

| 하려는 작업 | 시작할 위치 |
| --- | --- |
| 도구와 패널을 연결하거나 상단 메뉴·좌표 표시 변경 | [App.vue](https://github.com/jsb3182/geo-workbench-web/blob/main/src/App.vue), [공통 화면](https://github.com/jsb3182/geo-workbench-web/tree/main/src/shell) |
| 필지 분석, 엑셀, 검수, 3D와 챗봇 기능 변경 | [기능별 Vue와 연산 코드](https://github.com/jsb3182/geo-workbench-web/tree/main/src/features), [공통 연산](https://github.com/jsb3182/geo-workbench-web/tree/main/src/core) |
| 색상, 글꼴, 간격 또는 특정 패널만 변경 | [디자인 파일 안내](https://github.com/jsb3182/geo-workbench-web/tree/main/src/design), [공통 토큰](https://github.com/jsb3182/geo-workbench-web/blob/main/src/design/krds-tokens.css) |
| 브라우저의 자료 요청과 응답 처리 변경 | [웹·로컬 API](https://github.com/jsb3182/geo-workbench-web/tree/main/src/api) |
| Java 요청 경로와 오류 응답 변경 | [컨트롤러](https://github.com/jsb3182/geo-workbench-backend/tree/main/src/main/java/kr/workbench/web), [기존 API 17개 계약](https://github.com/jsb3182/geo-workbench-backend/blob/main/src/test/java/kr/workbench/WebContractTest.java) |
| 업무 규칙, 외부 제공처, 접근 제한 변경 | [Java 구성 안내](https://github.com/jsb3182/geo-workbench-backend#소스-구성) |
| 검수 저장, 기준 도형, 벡터 타일 변경 | [Java 저장소](https://github.com/jsb3182/geo-workbench-backend/tree/main/src/main/java/kr/workbench/repository), [스키마와 질의](https://github.com/jsb3182/geo-workbench-backend/tree/main/src/main/resources/db) |
| 전국 교통 수집·권한·적재와 서울 DB 상태 확인 | [교통 DB 안내](https://github.com/jsb3182/geo-workbench-infra/tree/main/scripts/db), [교통 스키마](https://github.com/jsb3182/geo-workbench-infra/blob/main/supabase/traffic.sql), [상태 함수](https://github.com/jsb3182/geo-workbench-infra/tree/main/supabase/functions/api) |

## 적용 기준과 실행 경로

- [KRDS 디자인 토큰](https://www.krds.go.kr/html/site/style/style_07.html)의 기본값과 용도 구분을 참고했다. 현재 작업실의 색과 치수를 유지했다. 지도 패널별 스타일은 [Vue 외부 스타일 참조](https://vuejs.org/api/sfc-spec.html#src-imports)로 연결하고, 공개 안내 일곱 페이지는 직접 링크와 검색을 위해 기존 정적 HTML을 유지한다.
- Java 17 서버는 [전자정부 표준프레임워크 5.0 실행환경](https://www.egovframe.go.kr/docs/5.0/egovframe-runtime/intro/overview/)의 계층 구분을 따르고 [공통 실행 모듈 5.0.1](https://github.com/eGovFramework/egovframe-runtime/releases/tag/v5.0.1-Final)을 검수·신고 업무 예외와 한국어 안내에 사용한다. 정부기관 서비스나 표준 인증을 의미하지 않는다.
- 공개 웹은 브라우저에서 지도를 표시하고 공간자료를 분석한다. 공개 교통 함수는 검증된 수집본을 읽는다. Java 이미지 게시와 국내 Java 서버의 실제 연결은 별개이며 [배포 설정](https://github.com/jsb3182/geo-workbench-infra/blob/main/.github/workflows/deploy-web.yml)에 따른다. 방문자에게 로컬 모델이나 DB 설치를 요구하지 않는다.
- 설치판은 Vue 빌드와 동일한 Java 소스를 묶고 PC 내부에서만 서버를 연다. 개인 모델과 도로망을 쓰는 검사는 별도 로컬 환경에서 진행한다. 운영 PostgreSQL·PostGIS, 수집 PC의 사용량 관리용 SQLite, 설치판 전용 SQLite의 용도와 권한을 섞지 않는다.
- 이번 분리는 DB 구조를 변경하지 않는다. 운영 스키마를 서버 시작 시 다시 적용하지 않는다. 서울 상태 함수의 소스를 추후 올릴 때는 같은 폴더의 `index.ts`와 `database.ts`를 함께 배포한다.

## 변경 전후 확인

- 원본 [웹 b79a3be](https://github.com/jsb3182/geo-workbench-web/tree/b79a3befb738d312e677e9590c997b01b67a3100)와 수정본을 합성 데이터로 열고, PC 1360×900과 모바일 375×812에서 각각 작업실 15개 상태와 안내 7개 페이지를 비교했다. 1,434개 요소의 크기·위치 차이는 없었다.
- 캔버스를 가린 비교에서는 33,627,000화소 중 1화소의 색상 채널 값이 1 달랐다. 원본끼리 반복 측정해도 같은 수준이다. 캔버스를 포함하면 거리와 침수 화면 세 곳에서 각각 2~4화소가 달랐다. 3D 애니메이션의 매 프레임이 동일하다고 보장하지 않는다.
- 스타일 검사에서 실패나 반려된 예외는 없었다. 긴 버튼 이름, 제목 줄바꿈과 Vue 문법 등을 지적한 경고 33건과 제작자 제목 강조에 대한 권고 1건은 현재 화면 유지 방침에 따라 남겼다. PC·모바일 스냅 검수 예제에 가로 넘침이나 이름 없는 버튼은 없었다.
- 웹 공개 빌드에서 Chrome 회귀 시험 327건과 업로드 검사 3건을 통과했다. 별도 GPU 환경에서 로컬 Qwen의 필지 조건 해석과 전국 노드·링크 경로 해석 2건도 통과했다. 사용자의 원본 도로망과 학습 자료는 공개 파일에 넣지 않았다.
- Java 시험 29건은 격리된 PostgreSQL 17과 PostGIS를 포함한다. 별도로 웹을 내장한 임시 JAR에서 좌표 변환, 필지 추출, 스냅 검수와 브리핑 등 24건이 통과했다. 이 실행에서는 공개판 전용 및 별도 GPU 시험 6건을 제외했다. 설치 파일은 새로 게시하지 않았다.
- 교통 배치와 상태 확인은 Node 44건, Deno 2건을 통과했다. 격리된 DB에 스키마를 두 번 적용해 권한, 재적재와 롤백을 확인했다. 웹과 교통 배치의 npm 점검 결과는 검사 시점 기준 알려진 취약점 0건이다.

## 게시 기록

| 대상 | main | 확인 결과 |
| --- | --- | --- |
| Vue 작업실 | [fc35209](https://github.com/jsb3182/geo-workbench-web/commit/fc35209dddead4ad169c3a2dc9d1cc20b736afb8) | [웹 회귀 시험](https://github.com/jsb3182/geo-workbench-web/actions/runs/49661059449)과 [예비 사이트 게시](https://github.com/jsb3182/geo-workbench-web/actions/runs/49662733596) 성공 |
| Java 서버 | [9fa6968](https://github.com/jsb3182/geo-workbench-backend/commit/9fa69685abe5e5b628ef01a503f820046e1f15d6) | [컨테이너·격리 PostGIS 검사와 이미지 게시](https://github.com/jsb3182/geo-workbench-backend/actions/runs/49661555530) 성공 |
| 교통 DB와 배포 | [cda8357](https://github.com/jsb3182/geo-workbench-infra/commit/cda8357bf1283d55843365611c28f122ee963460) | [웹과 API 배포](https://github.com/jsb3182/geo-workbench-infra/actions/runs/49662794770)의 웹 검사, PostGIS 통합, 운영 게시 성공 |

[운영 사이트](https://geo-workbench-33r.pages.dev/)와 [GitHub Pages 예비 사이트](https://jsb3182.github.io/geo-workbench-web/)의 `revision.txt`에서 웹 main 커밋을 대조했다. 게시 뒤 운영 주소 대상 58건, 예비 주소 대상 67건이 통과했다. 운영은 HTTPS 전환과 보안 헤더를 확인했다. 새 브라우저에서 로컬 서버 접속을 차단하고 브이월드 지도 수신, 예제 3D·2D 전환, 경계 오류 선택과 위치 브리핑을 확인했다. 이 과정에서 로컬 연결 시도와 페이지 예외는 없었다.

운영 공개판은 기존 브라우저 연산과 Pages 함수 구성을 유지한다. Java 서버는 배포용 컨테이너 이미지까지 게시했다. 서울 DB 상태 함수의 기존 공개 주소에서 정상 응답을 확인했다. DB 스키마나 Supabase 함수 자체를 다시 배포하지 않았다.
