# 서울 교통 수집과 지도 갱신 검증

2026년 12월 25일 · [지도](https://geo-workbench-33r.pages.dev/#stats) · [기존 수집본 검증](verified-gis-results.md)

## 적용 범위

서울 DB의 예약과 지도 서버의 읽기 경로를 적용했다. [운영 검증 결과](#21시-15분-기준-검증-결과)에서 지도 자동 갱신과 ITS 원격 접속 상태를 구분한다. 실제 갱신은 예약 기록, 기관 연결 확인, 자료 수집 시각 증가, 공개 지도 응답을 차례로 검증한다. 예약의 성공 이력만으로는 수집 완료를 판정할 수 없다.

1. [기존 서울 리전](https://supabase.com/docs/guides/platform/regions)의 [Supabase Cron](https://supabase.com/docs/guides/cron)이 5분마다 실행한다. 최초 연결과 장애 복구 시에는 키 없이 돌발정보 공식 주소에 HTTPS로 접속해 인증 필요 응답(401)을 확인한다. 연결되지 않으면 시간당 최대 한 번만 다시 시도한다. 확인 전에는 인증키를 보내지 않고 서비스별 예약량도 차감하지 않는다. 정상 연결 뒤에는 만료된 대상 한 개를 먼저 예약하고 한국 시각의 월 사용량을 기록한다.
2. [HTTP 확장](https://supabase.com/docs/guides/database/extensions/http)으로 서울 DB에서 [국가교통정보센터](https://www.its.go.kr/opendata/opendataList?service=event)에만 요청한다. [공식 소개](https://its.go.kr/file/opendata/openapi_manual.pdf)의 서비스 구분과 해당 운영 키로 신청한 범위를 사용한다. 재허가나 이용 범위 변경을 가정하지 않는다. 인증값은 [Vault](https://supabase.com/docs/guides/database/vault)로 분리한다.
3. 검증된 속성만 남기고 서울 DB에서 원본과 별도로 보관한다. 수집 시각, 속성, 변경된 공간점과 좌표를 한 트랜잭션에서 다시 확인한다. 실패하면 마지막 성공 자료와 시각이 유지된다. 진행 중이거나 실패한 항목은 다음 성공 시점까지 이전 자료로 구별한다.
4. 서버는 지정된 공개 코드와 지도 전용 확인값으로만 결과를 읽는다. 지도는 보이는 탭에서 1분마다, 또 탭으로 돌아올 때 변경 여부를 확인한다. 정상 연결 중 큰 자료는 같은 수집 시각과 상태에서만 재사용한다. 선택한 예측은 속도를 다시 읽되 브이월드 지점 검색을 반복하지 않는다. 지도 범위·도로 경로·사용자 위치는 수집 작업에 쓰지 않는다.
5. 최신 자료를 직접 읽을 수 없을 때는 이전 게시본을 표시하고, 더 오래된 응답은 열린 탭의 정상 자료를 덮지 않는다. 운영 연결 후 자료가 바뀔 때마다 GitHub 전체 배포를 기다릴 필요가 없다. 지도에 반영되는 데는 보통 다음 확인 주기와 최대 15초의 버전 캐시, 네트워크 시간이 걸린다. 숨긴 탭, 백그라운드 타이머 제한, 장시간 기관 장애는 이보다 늦어질 수 있다.

## 무료 범위와 한계

| 기관 서비스 | 수집 대상 | 정상 재조회 최소 간격 | 31일간 최대 요청 수 |
|---|---|---:|---:|
| 돌발 | 전국 사고·공사·통제 등 | 1시간 | 744 |
| 주의운전 | 전국 | 6시간 | 124 |
| CCTV | 전국 2개 유형 | 6시간 | 248 |
| 소통 | 도심 24개 고정 영역 | 24시간 | 744 |
| 예측 | 140개 공식 구간 | 144시간 | 840 |

- 한 번에 한 항목을 처리하므로 여러 건이 동시에 만료되면 순차 대기한다. CCTV는 2회분이 모두 남아야 요청한다. 기존 월 사용량과 실패 예약을 포함해 서비스별 900회에서 차단한다. 할당량은 계정 승인 내역에 따라 다시 확인한다. 같은 키로 로컬 수집이나 다른 서비스를 병행하면 DB가 그 호출을 알 수 없으므로 운영 전환 후 로컬 수집은 중지한다.
- 소통은 각 권역의 최신 자료 중 최대 8개 표본이다. 예측은 해당 수집 시점에 조회한 다음 시간대의 기록이다. 돌발 항목도 수집 시각을 기준으로 해석한다. 현재 통행 가능 여부나 실시간 경로 안전을 보장하지 않는다. 지도 지연 표시는 기존 교통 레이어 6시간, 소통 24시간, 예측 144시간 기준을 유지한다.
- [Supabase 무료 플랜](https://supabase.com/pricing)의 DB 한도는 500MB이고 기본 전송량은 5GB다. 수집기는 DB가 420,000,000바이트 이상이면 신규 예약을 멈춘다. 다른 테이블과 예약 실행 이력, 조직 전체 전송량을 함께 점검한다. 31일 기준 예약 확인은 월 8,928번으로, 별도 Edge Function을 호출하지 않는다.
- [Cloudflare 무료 한도](https://developers.cloudflare.com/workers/platform/limits/)는 계정에서 동적 요청 하루 10만 건과 호출당 CPU 10ms를 공유한다. 24시간 열린 탭 1개당 하루 최대 약 1,440회의 정기 확인 외에 재진입, 데이터 갱신, 다른 기능의 호출이 있다. 방문자 증가 시 한도 소진과 일시 중지 가능성이 있다. 결제 전환이나 무제한 사용을 전제하지 않는다.
- 예약·기관 조회·저장은 서울 리전에 둔다. 기존 웹과 캐시는 국제 CDN을 이용한다. 모든 네트워크 경유지, 운영 로그, 지원 접근이 국내로 제한된다는 보장은 없다. 브이월드 원본, 개인 위치, 학습 데이터, DB 접속 정보는 지도 응답에 넣지 않는다.

## 활성화 절차와 복구

- [수집과 검증 소스](https://github.com/jsb3182/geo-workbench-infra/tree/24d3a15a3fd70058600eb2fe091953fb50b36ac9/supabase)와 [준비 스크립트](https://github.com/jsb3182/geo-workbench-infra/blob/24d3a15a3fd70058600eb2fe091953fb50b36ac9/scripts/prepare-seoul.mjs)는 한 목록에서 167개 설정을 만든다. 인프라 루트에서 `node scripts/prepare-seoul.mjs`를 실행한다. `build/traffic-main.sql`은 격리 시험용이다. `build/traffic-install.txt`와 `build/traffic-schedule.txt`는 설치와 실행을 구분한 SQL이다. 생성물에는 운영 인증값이 없다.
- 운영 승인을 받은 뒤에만 기존 서울 무료 프로젝트에 설치 SQL을 적용한다. 기존 Data API 스키마에 지도 읽기 함수 `gw_traffic`만 추가하고 테이블은 공개하지 않는다. 임의 주소나 좌표를 넘길 수 없다. 운영 전용 계정은 최초 연결 함수로 기존 키를 한 번 넣을 수 있지만 조회나 교체는 할 수 없다. [등록 작업](https://github.com/jsb3182/geo-workbench-infra/blob/57acd0b5220af158192dfd3a8ee8d957e9391b11/.github/workflows/connect-seoul.yml)은 main에서 수동으로만 실행한다. 입력값을 SQL 편집기나 Git, 클라이언트에 붙여 넣지 않는다.
- HTTP 확장의 HTTPS 연결과 공식 호스트 응답을 먼저 실측한다. 접속이 안 되면 다른 네트워크로 우회하지 않는다. 관리형 HTTP를 포함한 내부 확장용 스키마를 외부에 노출하지 않는다. 설치 시에는 `extensions`에 일반 사용자가 함수를 생성할 수 없는지 확인한다.
- 등록을 확인한 뒤 예약 SQL로 최초 등록 권한을 회수하고 `gw-traffic-seoul` 한 개만 활성화한다. `call traffic_jobs.tick()`은 트랜잭션 밖에서만 실행한다. `traffic_jobs.link`의 `reachable`은 최근 접속 검사 결과다. 원본 시각은 `traffic_private.snapshot`에 있고 `traffic_private.attempt`에서 성공 여부를 확인한다. 예약 시각을 수집 시각으로 대신 쓰지 않는다. 필요하면 `select cron.alter_job(jobid,active:=false) from cron.job where jobname='gw-traffic-seoul'`로 해당 예약만 멈춘다. 원본과 사용량을 보존하고 게시판이나 상태 확인 함수의 권한은 바꾸지 않는다.

## GeoServer와 연결할 때

[GeoServer의 PostGIS 저장소](https://docs.geoserver.org/stable/en/user/data/database/postgis/)와 [WMS](https://docs.geoserver.org/stable/en/user/services/wms/index.html)를 사용해 지도 영상을 제공할 수 있다. 실제 연결 시 공개 허용 필드만 있는 별도 뷰와 읽기 역할, 국내 서버와 TLS, 갱신 시 타일 캐시 무효화가 필요하다. 수집기와 월 예산 관리, 브라우저에서 도형을 세는 기능은 여전히 필요하다. 현재 구조에서는 기존 DB와 지도 API로 처리하고 GeoServer를 별도 설치하지 않는다.

## 검증 근거

- [웹 변경](https://github.com/jsb3182/geo-workbench-web/commit/784b4ee84d6f592519fc1813f8dff9f81052f5ef) · [브랜치 전체 검사](https://github.com/jsb3182/geo-workbench-web/actions/runs/51763422351) · [PostGIS 통합 검사](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51763581336)
- 로컬 공개판에서 890건 통과, 일반 실행의 GPU 제외 2건을 포함한 6건은 별도 재검사했다. 개발 설정에서 예제 필지 화면 1건이 실패했고 공개판 설정에서 동일한 관련 14건 및 전체 시험을 통과했다. GPU 첫 실행의 필지 응답 1건은 동일한 제한으로 재실행해 6건 모두 통과했다. 잠금 파일 기준 npm 감사에서 웹 178개, 인프라 4개에 알려진 취약점이 보고되지 않았다.
- 격리 DB에서 기관 응답을 합성해 5종·예약·사용량·정상 0건·실패 복구·익명 접근 차단을 검사했다. CCTV 14,000개 재조회와 비밀값 최초 연결은 시험용 임시값으로 실행했다. 정상 빈 타일과 전국 목록 누락은 구분한다.
- 390px와 1,360px에서 가상 사고 0건 → 2건 → 변경 없음 → 기관 응답 누락 → 정상 0건을 확인했다. 실제 PostGIS, 공개용 응답 처리기, Chrome을 연결하고 기관과 네트워크 구간은 시험용으로 대체했다. 오류 시 2건을 유지했으며 각 화면에서 변경 확인 4회, 본문 조회 4회, 외부 전송 0회였다. 이 결과만으로 서울에서 ITS로의 접속이나 실제 자동 수집을 확인할 수는 없다.

## 2026년 12월 25일 운영 대조

- 서울 무료 프로젝트가 HTTP 1.6을 관리형 `extensions`에 배치한다. `pg_cron` 1.6.4와 Vault 0.3.2를 확인했다. HTTP 자체에는 기본 DB 역할의 실행 권한이 남아 있다. Data API 노출 스키마에 `extensions`를 추가하지 않는다. 익명 역할의 `traffic_jobs`·원본 스키마 접근과 수집 함수 실행은 거부됐다. 지도 함수는 별도 확인값 없이는 자료를 내보내지 않는다.
- [최초 등록](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51767994234)이 한 번 성공했다. 보관 항목과 지도용 대조값 각 1행을 확인하고 전용 계정의 등록 권한을 회수했다. 웹이나 개발자 PC로 비밀값을 내려받지 않는다.
- 키 없는 공식 접속 확인에서 국내 PC는 0.15초에 HTTP 401, 서울 DB는 1초, 12초, 22초 제한 모두 시간 초과였다. 서울 DB에서 프로젝트 상태 함수는 HTTP 200이었다. 원인을 특정하지 못했으며 방화벽 완화나 타 지역 대리 호출은 적용하지 않았다.
- [원격 지도 검증](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51768711245)에서 서버 코드가 실제 DB의 5종 표본과 변경 시각을 읽었고 잘못된 확인값 거부와 변경 없는 재조회 304를 확인했다. 16시 22분 39초 수집본의 돌발 332건, 주의운전 2,198건, CCTV 11,252건은 PostGIS 지점 수와 각각 일치했다. 기한이 지난 돌발은 이전 자료로 반환됐다. 이 시험은 실제 운영 주소를 거치지 않았다.
- [웹 회귀](https://github.com/jsb3182/geo-workbench-web/actions/runs/51763422351) 890건 통과·GPU 2건 별도, [GitHub Pages](https://github.com/jsb3182/geo-workbench-web/actions/runs/51766818091) 게시 및 버전 대조 성공. [공개 데모](https://jsb3182.github.io/geo-workbench-web/)에서 390px와 1,360px 각각 고정 질문 20건과 일치했다. 위치·쓰기·시설 API 요청과 화면 가로 넘침이 없었다. [수집 실패와 복구](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51767292554)와 [분리된 권한 검사](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51768608260)도 통과했다.
- 한국 시각 19시 10분과 19시 15분에 로컬 시험 DB와 개발 서버를 종료한 상태에서 Cron이 실행됐다. 첫 실행은 기관에 연결되지 않아 12초 뒤 종료됐다. 두 번째는 대기 규칙으로 기관 재접속 없이 종료됐다. DB는 26MB, 수집 목록과 기존 저장본은 각각 167개, 돌발 집계는 3회로 유지됐다. PC 전원은 끄지 않았다. 당시에는 실제 새 자료 수집과 이에 따른 공개 지도 변경을 확인하지 못했다.

## 게시 위치와 초기 검사

현재 여섯 저장소의 관리 파일에는 Firebase·Firestore 설정이 없다. 기존 웹 주소와 브이월드 등록 도메인은 Cloudflare Pages다. 기존 주소나 다른 프로젝트의 서비스를 삭제하지 않는다. GitHub Pages는 합성 데모를 배포한다. 운영 DB 확인 작업은 GitHub에서 서울의 인증된 조회 함수를 사용한다. 외부 호스트 게시에는 별도 수동 선택이 필요하다. 지도 전용 확인값이나 DB 자격을 GitHub Pages 웹 파일에 넣지 않는다.

기존 운영 주소에서 이전 게시본을 확인한 결과 표본 8개가 일치했고, 공사 69건과 사고 2건이 각 화면 범위에서 재집계한 수와 일치했다. 이 결과에는 신규 웹이나 서울 DB 자동 갱신의 배포 증거가 포함되지 않는다. 다른 도메인으로 옮길 때는 브이월드 도메인 등록, 게시판과 지도용 서버 인증, 대용량 지형·도로망·모델 파일 게시를 별도로 검증한다.

[인프라 main 검사](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51768711239)는 전국 지형·건물 검사, Chrome 890건(24.2분), 격리 PostGIS 검사를 통과했다. 이 회차의 외부 호스팅 전송 단계인 `publish`는 실행되지 않았다. 이후 게시 이력은 아래 운영 주소 대조에서 구분한다. [웹 main](https://github.com/jsb3182/geo-workbench-web/commit/59760e821512f0354614e02a11364b652eea8ee1)과 [인프라 main](https://github.com/jsb3182/geo-workbench-infra/commit/24d3a15a3fd70058600eb2fe091953fb50b36ac9)의 적용 범위가 다르다.

[GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)는 정적 사이트를 제공하므로 운영 인증이나 DB 비밀값 처리에는 별도 서버 경로가 필요하다. 기존 도메인 유지와 같은 무료 프로젝트의 서울 전용 함수 시험이 승인되어 아래에 별도로 기록했다. [함수 송신 IP는 고정되지 않는다](https://supabase.com/kb/troubleshooting/why-supabase-edge-functions-cannot-provide-static-egress-ips-for-whitelisting-3d78b0).

## 서울 전용 함수 확인

서울 DB 직접 접속과 별도로 같은 무료 프로젝트의 `seoul-its` 한 개를 [리전 지정](https://supabase.com/docs/guides/functions/regional-invocation) 방식으로 시험했다. [플랫폼 JWT 검사](https://supabase.com/docs/guides/functions/auth-headers)를 유지한다. 이 함수는 기관 키를 저장하거나 사용하지 않으며 실제 자료를 수집하지 않는다.

- [시험 함수](https://github.com/jsb3182/geo-workbench-infra/blob/6a34e08b2e4e6dc22c8d1dcb849ae1794d93e3d6/supabase/functions/seoul-its/index.ts)는 고정된 서울 리전과 경로만 허용한다. 같은 프로젝트의 기존 PostgreSQL 드라이버를 TLS 검증과 함께 사용한다. 임의의 요청 URL, 개인 위치, 인증 키를 ITS로 전달하지 않는다.
- [점검 SQL](https://github.com/jsb3182/geo-workbench-infra/blob/6a34e08b2e4e6dc22c8d1dcb849ae1794d93e3d6/supabase/seoul-edge-trial.sql)은 관리자 승인 시에만 별도로 실행한다. 비공개 테이블의 서명은 4분간 한 번만 유효하다. 함수가 DB에서 유효성을 검사하고 먼저 소모한 뒤 기관에 접속한다. 실패한 요청도 재사용할 수 없다. 키나 서명을 대시보드 요청이나 로그에 입력하지 않는다.
- 19시 58분과 20시 03분의 서울 함수 시험은 두 번 모두 12초 동안 기다린 뒤 `seoul-timeout`을 반환했다. 함수 HTTP 200은 점검 코드 종료를 뜻한다. ITS의 성공 응답으로 취급하지 않는다. 같은 시각대에 PC에서 같은 키 없는 주소에 접속하면 0.072초에 HTTP 401이 반환됐다. 원인은 아직 확정할 수 없다.
- JWT 없는 요청은 401, 운영 서명 없음과 서명 재사용은 403으로 거절됐다. 행 보안 활성화, 익명 조회 불허, 남은 허용 0건을 확인했다. 실제 수집 대상이나 인증키는 이 함수로 넘기지 않았다.
- [격리 DB 시험](https://github.com/jsb3182/geo-workbench-infra/blob/f564eab11217378676786c637918bd0a94bd3f8a/tests/edge-permit-db.mjs)은 로컬 `gw_traffic_fixture`에 `tests/remote-db.test.mjs`의 시험용 역할을 준비한 후 같은 설정으로 `node tests/edge-permit-db.mjs`를 실행한다. 실제 함수의 쿼리로 정상 서명 1회와 재사용, 만료, 허용 범위 초과, 잘못된 서명, 익명 접근 차단을 확인하고 롤백한다.

## 운영 주소의 장애 재현과 재검증

[기존 게시 작업](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51772806819)은 성공했지만 실제 사이트에서 돌발 본문은 200, 변경 시각은 503이었다. 이때 돌발은 서버가 이전 자료로 표시한 정적 보관본이다. 게시판과 별도 실행한 서울 DB 조회는 정상이라 두 경로의 서버 요청 옵션을 비교했다. 이전 런타임에서 지원하지 않는 옵션을 거절하는 시험으로 장애를 재현했다. Cloudflare는 [리디렉션 오류 옵션의 지원 시점](https://developers.cloudflare.com/changelog/post/2026-11-28-fetch-redirect-error/)을 호환 날짜로 구분한다.

- [지도 요청 수정](https://github.com/jsb3182/geo-workbench-infra/commit/e71e668)에서 고정된 서울 RPC에 서버가 구성한 헤더와 본문만 보낸다. 쿠키를 전달하지 않고, 3xx를 따라가지 않으며 200 이외의 응답은 거부한다. 과거 런타임과 3xx 거절을 포함한 지도·저장·게시판 회귀 시험 48건, 서울 함수와 운영 검사 4건 및 워크플로 문법 검사를 통과했다.
- [게시 후 검사](https://github.com/jsb3182/geo-workbench-infra/commit/e1fff46)는 성공한 메인 수동 배포 뒤 별도 작업으로 실행한다. 운영 비밀값에 접근하지 않는다. 3개 레이어의 변경 시각, 돌발 본문과 이전 자료 여부, 캐시 재검증 304와 보호 헤더가 일치해야 한다. 이 검사는 이전 자료인 경우도 그대로 보고하므로 수집 성공 기준은 아래에서 따로 대조한다.
- [격리 PostGIS](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51780322957)와 [메인의 실제 서울 DB 조회 및 오인증 거절](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51780462464)을 확인했다.
- 원격 예약은 한국 시각 20시 50분까지 21회 종료됐다. 이 중 19시 10분과 20시 15분 두 번 기관에 연결을 시도해 모두 12초 만에 시간 초과됐다. 나머지 회차에는 중복 접속하지 않았다. 서울 DB에서는 센터 안내 웹페이지도 10초 내 연결되지 않았다. 국내 PC에서 같은 무인증 API는 0.071초에 HTTP 401로 응답했다.

### 센터 확인이 필요한 사항

[국가교통정보센터의 2026년 12월 10일 답변](https://www.its.go.kr/opendata/reqOpendataQnaAnswer?seqNo=907)에 따르면 서울 리전 클라우드도 해외 주소로 분류될 수 있다. 해당 사례에는 방화벽 요청서 양식이 첨부되어 있다. 이번 프로젝트의 차단 여부는 기관에서 확인해야 한다. Supabase의 [DB 발신 주소](https://supabase.com/docs/guides/platform/ipv4-address)와 [함수 발신 주소](https://supabase.com/kb/troubleshooting/why-supabase-edge-functions-cannot-provide-static-egress-ips-for-whitelisting-3d78b0)는 고정이 보장되지 않는다. 접속용 DB 주소를 발신 주소로 신청하지 않는다. 유료 전환, 신규 키, 임의 중계, 방화벽 변경은 수행하지 않았다.

외부 문의와 방화벽 신청은 진행하지 않았다. 승인된 서울 프로젝트가 연결할 수 있을 때까지 기존 자동 재시도 간격과 이전 자료 안내를 유지한다.

### 자동 수집과 지도 갱신을 따로 재검사하는 방법

1. 국내 수집기와 배포를 실행하지 않은 구간에 서울 관리 화면에서 아래 읽기 쿼리를 두 번 실행한다. `reachable`은 접속 점검 당시 결과다. `in_cron`은 저장 시각이 해당 예약 실행 시간 구간에 들어가는지만 나타낸다. 기록이 만료되거나 다른 갱신과 시간이 겹칠 수 있다. 두 값만으로 성공 판정을 하지 않는다.
2. 직전보다 수집 시각이 증가하고 해당 항목의 `attempt.success=1`, 월별 호출량 증가, 원본 건수와 공간점 수 일치를 확인한다. 데이터가 동일해도 성공 시각은 전진한다. 접속 불가 시에는 DB 예약 성공과 무관하게 최신 수집이 확인되지 않은 것으로 판단한다.
3. 허브에서 `node scripts/test-traffic-refresh.mjs`로 열린 사이트의 표시 시각, 현재 지도 경계 안의 사고·공사 건수, 이전 자료 표시를 대조한다. 웹 저장소에 준비된 Playwright와 기존 Chrome만 사용한다. `--wait-for-update`는 다음 변경 직전에 실행한다. 새 응답을 32분 안에 받지 못하면 실패한다. 새로고침이나 시계 조작 없이 390px와 1,360px에서 같은 화면 경계, 시각 증가, 오류 안내 해소와 건수를 확인한다.
4. 인프라에서 `node scripts/check-live-traffic.mjs`를 실행한다. 응답의 `at`과 DB 저장 시각을 대조한다. 예약 성공 뒤에도 탭에서 변경이 보이지 않으면 15초의 캐시와 다음 1분 확인 주기, 탭 가시성, 서버의 이전 자료 표시를 차례로 확인한다.

```sql
select s.id, l.reachable, to_timestamp(s.at/1000.0) at time zone 'Asia/Seoul' as collected,
  exists (
    select 1 from cron.job_run_details r join cron.job j using(jobid)
    where j.jobname='gw-traffic-seoul' and r.status='succeeded'
      and s.at between floor(extract(epoch from r.start_time)*1000)
                   and floor(extract(epoch from r.end_time)*1000)
  ) as in_cron
from traffic_private.snapshot s cross join traffic_jobs.link l
where s.id in ('event','camera','safe') order by 1;
```

### 실제 자료를 사용한 대조 조건

12월 25일 20시 57분 29초에 기존 국내 수집기를 수동으로 한 번 실행했다. Windows 자동 예약은 만들지 않았다. 직전 원격 DB와 국내 수집본의 월 호출 수와 167개 시각을 비교하고, 만료된 점 레이어 3개만 확인했다. 사용량은 돌발 3 → 4회, 주의운전 3 → 4회, CCTV 6 → 8회로 증가했다. 소통·예측은 각각 72회·420회로 유지했다.

| 구분 | 16시 22분 39초 | 20시 57분 29초 |
|---|---:|---:|
| 돌발 | 332 | 325 |
| 주의운전 | 2,198 | 637 |
| CCTV | 11,252 | 11,272 |
| 합계 | 13,782 | 12,234 |

저장한 점 식별자는 레이어별로 중복이 없었다. 주의운전에서 이전에 1,519건이던 터널역광 분류가 뒤 수집본에는 없었다. 이를 도로 시설 자체가 사라진 것으로 해석하지 않는다. 수집본과 암호화 전송본의 일치 여부를 확인한 뒤 기존 GitHub 운영 환경으로 보냈다. 인증값, 응답 원문, 수집 DB와 전송 파일은 Git에 넣지 않았다.

### 21시 15분 기준 검증 결과

[메인 병합](https://github.com/jsb3182/geo-workbench-infra/commit/c2c4fe4122e83193001c632ba863cd5e4271828e) 후 [웹과 API 배포](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51780479703)와 [게시 후 운영 주소 시험](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51782793629)이 성공했다. 웹 버전은 `59760e8`로 유지했다. 운영과 데모의 버전 파일, 비로그인 접속, HTTPS, 게시판 DB와 쿠키 정책을 확인했다. 일반 Chrome 890건 통과, GPU 대상 2건 제외였다. 이번 서버 수정에서 GPU 시험을 다시 실행하지 않았다. 로컬에서 인프라 관련 16개 파일의 시험 63건을 통과했다.

| 점검 | 직접 확인한 결과 |
|---|---|
| 국내 자료 → GitHub → 서울 DB | 새 자료가 있는 3개 항목 변경, 167개 저장 시각·내용 전체 일치, 12,234개 공간점 일치 |
| 공개 지도 API | 변경 시각 503 → 200, 돌발 200, 동일 ETag 304, 필수 헤더 없는 요청 404. 응답은 `private, no-store`와 동일 출처 정책을 유지 |
| 이미 열어 둔 지도 | [갱신 시험](../scripts/test-traffic-refresh.mjs)에서 각 창의 경계를 유지한 채 모바일 사고 1 → 2건, PC 공사 76 → 74건. 이전 게시본에서 8회 실패 후 아홉 번째 자동 확인에서 두 화면 모두 20시 57분 자료로 바뀌고 오류 표시가 사라짐. 페이지 이동은 최초 1회씩 |
| 새 방문자 | 양쪽 화면 모두 62초 관찰 중 변경 확인 1회, 본문 1회. 중복 본문, 로컬 접속, POST, 화면 오류와 가로 넘침 0건 |
| 국내 자료와 운영 응답 대조 | 돌발, 주의운전·CCTV 표본 타일, 서울·부산·제주 소통, 예측 2개 총 8개 일치. 별도 창에서 현재 화면 공사 71건, 사고 3건을 범위로 재집계해 확인 |
| 실제 지도 표시 | 1,280×720, 서울 도심 경계 `126.81359,37.47981,127.14317,37.65289`에서 CCTV 24개, 사고 1건, 주의운전 1건. 격자·지점 표시와 국내 수집본 재집계가 모두 26건으로 일치 |
| 접근 제한 | DB 26MB. 최초 등록 재실행 권한, 공개 역할의 원본 접근과 내부 작업 접근 없음. 서울 시험 함수의 유효 허용 0건 |

서울 예약에서 세 번째로 시도한 기관 접속은 21시 15분에 12초 후 시간 초과됐다. 5분 단위 작업은 총 26회 종료됐으며 기관 접속을 시도한 3회 모두 연결되지 않았다. 인증 호출수와 마지막 성공 시각은 그대로다. 이때 지도는 20시 57분에 한 번 수집한 자료를 표시했다. 소통과 예측은 갱신 대상이 아니어서 16시 22분 자료가 유지됐다. 연결 실패 후에도 아직 다음 수집 기한이 되지 않은 레이어는 이전 자료 표시가 없을 수 있다. 수집 기준 시각을 함께 확인한다.

원격 예약은 PC에서 실행할 프로세스 없이 동작한다. PC 전원을 끄지 않았고 원격에서 ITS 새 자료 수집에 성공한 이력은 없었다. 실제 지도 갱신 시험에는 한 차례의 국내 수집과 서버 재배포가 포함됐다. **PC가 꺼진 동안 서울에서 새 자료를 수집해 재배포 없이 지도까지 반영하는 전체 과정은 확인되지 않았다.**

### 수집본 전체 대조 재현

국내 전송본의 요약값을 기록한 GitHub 로그에 일부 마스킹이 적용됐다. 서울 관리 화면에서 다음 읽기 쿼리로 `id`, 밀리초 단위 `at`, 화면용 `body`를 정렬해 별도로 대조했다. 허브에서 `node scripts/check-traffic-source.mjs`로 같은 시점의 국내 수집본과 비교한다. [대조 스크립트](../scripts/check-traffic-source.mjs)는 기존 교통 DB만 읽으며 자료를 외부로 보내지 않는다. DB에서 얻은 64자리 대조값을 인자로 주면 같은 경우에만 종료 코드 0이 나온다. 불일치 1, 잘못된 입력 2도 시험했다. 이 대조값은 전달 패킷의 인증이나 월별 예산·시도 테이블 검사를 대체하지 않는다.

```sql
select count(*) as saved,
  encode(sha256(convert_to(string_agg(id||':'||at::text||':'||body::text,
    E'\n' order by id collate "C"),'UTF8')),'hex') as snapshot_checksum
from traffic_private.snapshot;
```
