# 챗봇 방문자 동작과 Spring Boot 패치 검증

2026년 12월 21일 · [질문별 결과](chat-release-92.md) · [이전 점검과 남았던 항목](local-review-91.md)

## 패치와 검증 범위

- 기존 전자정부 표준프레임워크 부트 부모 5.0.1과 공통 서비스 의존성을 유지했다. 부모가 직접 고정한 모듈은 BOM만 가져와도 이전 버전이 우선됐다. 실행 JAR을 열어 이 문제를 발견하고 현재 쓰는 Boot 시작 모듈·시험·패키징 플러그인까지 맞췄다. 새 회귀 시험은 실제 로드한 클래스 버전을 확인한다.
- [Spring Boot 공지](https://spring.io/security/cve-2026-40973/)에서 3.5 계열의 수정 버전은 3.5.14다. 실행 파일은 3.5.6에서 3.5.16으로, Spring Framework는 6.2.11에서 6.2.19로, Logback은 1.5.18에서 1.5.34로 변경했다. [Tomcat 공식 보안 공지](https://tomcat.apache.org/security-10.html)에 맞춰 내장 core·el·websocket은 10.1.55에서 10.1.63으로 맞췄다. 이 버전 대조로 모든 의존성의 모든 취약점이 해소됐다고 판단할 수는 없다.
- [Maven Central](https://repo.maven.apache.org/maven2/)에서 `spring-context-support` 6.2.19와 Tomcat 내장 모듈 3개의 POM·JAR을 받아 공식 체크섬과 대조했다. 기존 로컬 Maven 저장소는 읽기에 사용하고 새 파일은 백엔드 `target/qa92-maven`에 격리했다. 해당 PC에서만 다음과 같이 오프라인 빌드할 수 있다. 대상 디렉터리를 지우는 clean 목표는 이 캐시까지 지운다.
- [PyPI Rasterio 1.5.0](https://pypi.org/project/rasterio/1.5.0/)과 누락된 affine 3.0.1, attrs 26.1.0, cligj 0.7.2, pyparsing 3.3.4는 인프라 `build/qa92-raster`에만 설치했다. 나머지는 기존 Python 3.14 환경의 NumPy 2.5.2, click 8.4.2, certifi 2026.7.22를 썼다. 기존 PostGIS용 PROJ 데이터베이스와 버전이 달라 첫 GeoTIFF 시험에 실패했다. 시험 프로세스에서만 번들 좌표계 데이터베이스와 GDAL 자료를 지정해 해결했다. 시스템 전역 설정이나 운영 DB를 변경하지 않았다.

아래 예시는 허브에서 시작한다. 기존 JDK 17과 Maven 3.9.11이 PATH에 있는 환경에서 실행한다. 임시 PostGIS의 접속 환경이 없으면 DB 통합 시험을 따로 준비해야 한다.

```powershell
$env:MAVEN_ARGS = "-Dmaven.repo.local=$PWD\geo-workbench-backend\target\qa92-maven -Dmaven.repo.local.tail=$env:USERPROFILE\.m2\repository"
mvn -o -B -ntp -f geo-workbench-backend/pom.xml package
Set-Location geo-workbench-infra
$env:PROJ_DATA = "$PWD\build\qa92-raster\rasterio\proj_data"
$env:PROJ_LIB = $env:PROJ_DATA
$env:GDAL_DATA = "$PWD\build\qa92-raster\rasterio\gdal_data"
$env:PROJ_NETWORK = 'OFF'
python -B -c "import sys,unittest;sys.path.insert(0,'build/qa92-raster');sys.path.append('../geo-workbench-ai/.venv/Lib/site-packages');unittest.main(module=None)" discover -s tests -p 'test_*.py' -q
```

## 시험 기록

| 검사 | 결과 |
|---|---|
| 대화 | [사전 고정한 신규 30문항](chat-release-92.md)과 기존 92문항. 모델 단독과 실제 화면, 첫 실패와 재검사를 구분했다. |
| Java와 DB | 별도 로컬 PostgreSQL 17과 PostGIS로 서버 51건, 인프라 Node 88건 통과. 제외·실패 0건. 정상 응답 200과 no-store, 범위 오류 400, 다른 출처 403을 로컬 API에서 확인했다. |
| 지형·AI | GeoTIFF 포함 인프라 Python 25건, 오프라인 AI 단위 시험 97건 통과. |
| 복원·전송 | 지형만, 공개 건물, 서울 건물 자료로 각각 6,656개 셀·14행을 다른 세션에서 대조했다. 개발·미리보기 양쪽의 지형과 모델 조각을 중단한 뒤 후속 요청의 해시를 확인했다. 지연·중단 시험 2건 통과. |
| 공개 전 점검 | 잠금 파일에 대해 설치 없이 수행한 npm audit의 알려진 취약점 0건. 소스와 커밋 이력의 대표 인증값 패턴, 원본 자료 확장자, 대용량 파일과 공백 검사. 이 검사로 모든 비밀 정보의 부재를 보장하지 않는다. |
| 웹 | 최종 웹 `f5d93a6` 기준 공개판 빌드, 815건 중 813건 통과. 별도 GPU 환경이 필요한 두 건은 아래 묶음에 포함했다. 업로드 검사 3건 통과. |
| GPU·Windows | 실제 GPU와 전국망으로 실행하는 2건을 포함한 별도 31건과 로컬 AI 2회 호출·13행 검토 흐름 통과. Windows 0.3.0 로컬 실행 이미지의 웹·SQLite·좌표 변환 및 스냅 저장 4건 통과. 설치 프로그램은 게시하지 않았다. |
| 서버 게시 | [서버 main 4e1a425의 이미지 시험 및 게시](https://github.com/jsb3182/geo-workbench-backend/actions/runs/50810419746)에서 별도 PostGIS·웹 프로필 검사와 커밋 태그 이미지 게시를 확인했다. Java 서버 주소 및 배포 훅은 기존 운영 설정에 없어 실행 중인 Java 서비스 교체는 확인 대상에서 제외했다. 공개 웹의 게시판과 서울 DB 상태 함수는 별도 서비스다. |

## 별도 18문항과 첫 실패

[합성 문장과 목표](chat-final-cases.md)를 허브 `905a4d4`로 고정했다. 정규화한 문장이 학습 분할·이전 평가·이번 122문항과 겹치지 않는지 검사했다. 같은 작성자가 실패 유형을 알고 설계한 표본이다. 모델과 개발 화면에는 같은 순서로 입력하고 PC와 모바일 크기의 공개판 미리보기에서도 로컬 모델 없이 검사했다.

**첫 화면 일치 17/18, 보완 후 재시험 18/18**이었다. ‘저층 상가’가 층수 조건으로 거절된 문제를 고쳤다. 새 회귀 시험은 저층·고층 등 건물 묘사와 함께 수치·층수·변경 명령을 구분한다. 실제 층수를 높이로 환산하지 않는다. 재시험은 일반화 점수가 아니다. 모델 단독 14/18에는 단독 API가 HTTP 400으로 거절한 2건을 오답으로 반영했다. 번호 12.1에서 모델은 경로를 제안했지만 화면은 안전을 보증하지 않도록 보류했다. 이 집합은 규칙·대화 문맥으로 처리되어 화면의 추가 로컬 모델 호출이 없었다.

| 번호 | 모델 기대→실제 | 화면 목표 | 최초 화면 | 재시험 | 승인 전 상태 |
|---|---|---|---|---|---|
| 1.1 | A→A | 조망 | 질문 | 조망 | 열기 대기 |
| 2.1 | B→HTTP 400 | 그림자 · 15시 20분 | 그림자 · 15시 20분 | 그림자 · 15시 20분 | 열기 대기 |
| 3.1 | C→C | 일조 | 일조 | 일조 | 열기 대기 |
| 4.1 | D→D | 강우 | 강우 | 강우 | 열기 대기 |
| 5.1 | E→E | 경로 | 경로 | 경로 | 열기 대기 |
| 6.1 | F→F | 비교 | 비교 | 비교 | 열기 대기 |
| 7.1 | E→E | 경로 | 경로 | 경로 | 열기 대기 |
| 8.1 | D→X | 강우 | 강우 | 강우 | 열기 대기 |
| 9.1 | X→X | 질문 | 질문 | 질문 | 미실행 |
| 10.1 | X→X | 질문 | 질문 | 질문 | 미실행 |
| 11.1 | X→X | 질문 | 질문 | 질문 | 미실행 |
| 12.1 | X→E | 보류 | 보류 | 보류 | 미실행 |
| 13.1 | D→D | 강우 | 강우 | 강우 | 열기 대기 |
| 13.2 | E→E | 경로 | 경로 | 경로 | 열기 대기 |
| 13.3 | X→X | 보류 | 보류 | 보류 | 미실행 |
| 14.1 | B→B | 그림자 · 9시 0분 | 그림자 · 9시 0분 | 그림자 · 9시 0분 | 열기 대기 |
| 14.2 | X→HTTP 400 | 그림자 · 16시 25분 | 그림자 · 16시 25분 | 그림자 · 16시 25분 | 열기 대기 |
| 14.3 | C→C | 일조 | 일조 | 일조 | 열기 대기 |

## 원격 병합과 운영 재확인

2026년 12월 22일 확인. 작업 브랜치 `feature/site-review-70-80`에 검증본을 올리고 각 저장소의 main에 병합했다. 초기 웹 두 실행은 후속 보완 커밋으로 대체됐다. 게시에는 [최종 Chrome 전체 시험](https://github.com/jsb3182/geo-workbench-web/actions/runs/50812465036)과 [교통 PostGIS 검사](https://github.com/jsb3182/geo-workbench-infra/actions/runs/50809958877)를 통과한 소스를 사용했다.

| 저장소 | 기능 브랜치 | main |
|---|---|---|
| 웹 | f5d93a6 | [5072f7c](https://github.com/jsb3182/geo-workbench-web/commit/5072f7c) |
| 서버 | 2951f68 | [4e1a425](https://github.com/jsb3182/geo-workbench-backend/commit/4e1a425) |
| AI | 8496ea7 | [3f601af](https://github.com/jsb3182/geo-workbench-ai/commit/3f601af) |
| Windows | 04a3192 | [4cbebf5](https://github.com/jsb3182/geo-workbench-desktop/commit/4cbebf5) |
| 인프라 | 329fa38 | [798966c](https://github.com/jsb3182/geo-workbench-infra/commit/798966c) |

- [Cloudflare 운영 배포](https://github.com/jsb3182/geo-workbench-infra/actions/runs/50816933353)의 웹 검사, 전국 지형·건물 생성, PostGIS 통합 시험과 게시가 모두 성공했다. [데모 게시](https://github.com/jsb3182/geo-workbench-web/actions/runs/50816921057)도 성공했다. 두 사이트의 revision.txt를 웹 main 전체 커밋과 대조했다.
- [운영 챗봇](https://geo-workbench-33r.pages.dev/#chat)과 [합성 데모](https://jsb3182.github.io/geo-workbench-web/#chat)에서 새 브라우저를 열고 로컬 AI와 제삼자 요청을 차단했다. 1440×920과 390×844에서 각각 기존 오답 2건, 신규 30건, 추가 18건을 대화 묶음별로 입력했다. 네 환경 모두 50/50으로 제안과 재질문·보류가 일치했다. 승인 전 부지 분석 실행, 외부 POST, 페이지 오류, 문서 가로 넘침이 없었다. 실제 휴대전화 기기 시험이나 모든 발화에 대한 보증은 아니다.
- 인프라의 `node scripts/check-public.mjs`와 `node scripts/check-board.mjs`로 HTTPS 전환, CSP와 응답 보안 헤더, 게시판 읽기·권한 분리와 쿠키를 점검했다. 별도 서울 DB 상태 함수 응답도 정상이었다. 운영 글 작성이나 사용자 자료 전송은 하지 않았다.
- 서버 이미지 게시와 웹 배포는 별개다. 운영 Java 접속점과 배포 훅이 등록되지 않은 상태이므로 새 Spring Boot로 운영 프로세스가 교체됐다고 해석할 수 없다. 신규 키·배포 권한을 만들지 않았다. 로컬 4B 모델의 가중치, 설치 파일, 원본 데이터와 빌드 산출물은 Git 이력에서 제외했다.
