# 서울 교통 수집과 지도 갱신 검증

2026년 12월 25일 · [지도](https://geo-workbench-33r.pages.dev/#stats) · [기존 수집본 검증](verified-gis-results.md)

## 적용 범위

서울 DB의 예약과 지도 서버의 읽기 경로를 적용했다. 실제 갱신은 예약 기록, 기관 연결 확인, 자료 수집 시각 증가, 공개 지도 응답을 차례로 검증한다. 예약의 성공 이력만으로는 수집 완료를 판정할 수 없다.

1. [기존 서울 리전](https://supabase.com/docs/guides/platform/regions)의 [Supabase Cron](https://supabase.com/docs/guides/cron)이 5분마다 실행한다. 최초 연결과 장애 복구 시에는 키 없이 돌발정보 공식 주소에 HTTPS로 접속해 인증 필요 응답(401)을 확인한다. 연결되지 않으면 시간당 최대 한 번만 다시 시도한다. 확인 전에는 인증키를 보내지 않고 서비스별 예약량도 차감하지 않는다. 정상 연결 뒤에는 만료된 대상 한 개를 먼저 예약하고 한국 시각의 월 사용량을 기록한다.
2. [HTTP 확장](https://supabase.com/docs/guides/database/extensions/http)으로 서울 DB에서 [국가교통정보센터](https://openapi.its.go.kr/)에만 요청한다. [공식 소개](https://its.go.kr/file/opendata/openapi_manual.pdf)의 서비스 구분과 해당 운영 키로 신청한 범위를 사용한다. 재허가나 이용 범위 변경을 가정하지 않는다. 인증값은 [Vault](https://supabase.com/docs/guides/database/vault)로 분리한다.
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
- 한국 시각 19시 10분과 19시 15분에 로컬 시험 DB와 개발 서버를 종료한 상태에서 Cron이 실행됐다. 첫 실행은 기관에 연결되지 않아 12초 뒤 종료됐다. 두 번째는 대기 규칙으로 기관 재접속 없이 종료됐다. DB는 26MB, 수집 목록과 기존 저장본은 각각 167개, 돌발 집계는 3회로 유지됐다. PC 전원은 끄지 않았다. 실제 새 자료 수집과 이에 따른 공개 지도 변경은 미확인이다.

## 게시 위치와 남은 확인

현재 여섯 저장소의 관리 파일에는 Firebase·Firestore 설정이 없다. 기존 웹 주소와 브이월드 등록 도메인은 Cloudflare Pages다. 기존 주소나 다른 프로젝트의 서비스를 삭제하지 않는다. GitHub Pages는 합성 데모를 배포한다. 운영 DB 확인 작업은 GitHub에서 서울의 인증된 조회 함수를 사용한다. 외부 호스트 게시에는 별도 수동 선택이 필요하다. 지도 전용 확인값이나 DB 자격을 GitHub Pages 웹 파일에 넣지 않는다.

기존 운영 주소에서 이전 게시본을 확인한 결과 표본 8개가 일치했고, 공사 69건과 사고 2건이 각 화면 범위에서 재집계한 수와 일치했다. 이 결과에는 신규 웹이나 서울 DB 자동 갱신의 배포 증거가 포함되지 않는다. 다른 도메인으로 옮길 때는 브이월드 도메인 등록, 게시판과 지도용 서버 인증, 대용량 지형·도로망·모델 파일 게시를 별도로 검증한다.

[인프라 main 검사](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51768711239)는 전국 지형·건물 검사, Chrome 890건(24.2분), 격리 PostGIS 검사를 통과했다. 기존 외부 호스팅으로 전송하는 `publish`는 실행되지 않았다. [웹 main](https://github.com/jsb3182/geo-workbench-web/commit/59760e821512f0354614e02a11364b652eea8ee1)과 [인프라 main](https://github.com/jsb3182/geo-workbench-infra/commit/24d3a15a3fd70058600eb2fe091953fb50b36ac9)의 적용 범위가 다르다.

[GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)는 정적 사이트를 제공하므로 운영 인증이나 DB 비밀값 처리에는 별도 서버 경로가 필요하다. 서울 DB에서 기관에 연결되지 않을 때 검토할 후보는 같은 프로젝트의 [서울 리전 함수](https://supabase.com/docs/guides/functions/regional-invocation)다. [고정 송신 IP 보장이 없어](https://supabase.com/kb/troubleshooting/why-supabase-edge-functions-cannot-provide-static-egress-ips-for-whitelisting-3d78b0) 실제 연결 검증이 필요하다. 별도 승인 전에는 추가 함수를 배포하거나 키를 전달하지 않는다.
