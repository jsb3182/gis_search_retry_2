# 챗봇 파인튜닝 확인과 OpenMausBot 연계 검토

2026년 12월 17일 · [공간분석 챗봇](https://geo-workbench-33r.pages.dev/#chat) · [로드맵](roadmap.md)

## 어느 모델이 동작하는가

**이 PC의 Qwen3-4B-Instruct-2507은 실제로 파인튜닝했다.** 공개 사이트 방문자가 기본으로 사용하는 것은 브라우저에서 동작하는 한국어 분류기와 GIS 계산 함수다. 모델 파일을 공개 웹에 게시하거나 이번 확인 과정에서 추가 학습을 실행하지 않았다.

|사용 경로|동작과 근거|
|---|---|
|공개 웹 기본 기능|[한국어 문자 분류기](https://github.com/jsb3182/geo-workbench-web/blob/main/src/features/chat/spatial.ts)가 질문의 의도를 구분하고 위치·반경·대상 조건을 해석한다. 계산은 브라우저에서 처리하므로 운영자 PC에 접속할 필요가 없다.|
|이 PC의 경로 해석|[경로 질문 화면](https://github.com/jsb3182/geo-workbench-web/blob/main/src/features/roads/RouteChat.vue)에서 로컬 Qwen을 선택하면 v0.4.1 어댑터가 출발지와 도착지를 추출한다. 도로망의 연결과 링크 길이로 최단거리를 계산한다.|
|이 PC의 필지 해석|[필지 조건 대조](https://github.com/jsb3182/geo-workbench-web/blob/main/src/features/chat/ParcelReview.vue)에서 로컬 Qwen을 선택하면 v0.5.0 어댑터가 범위와 집계 조건을 해석한다. 브라우저에서 조건을 대조하고 실제 도형을 집계한다.|

## 파인튜닝 근거와 확인 범위

- [훈련 코드](https://github.com/jsb3182/geo-workbench-ai/blob/8efc9b7cb602fbcca72eccb6f20b12114597d60e/train_lora.py)와 [기존 평가표](https://github.com/jsb3182/geo-workbench-ai/blob/8efc9b7cb602fbcca72eccb6f20b12114597d60e/TRAINING.md#L216-L238)를 대조했다. 4비트 기반 모델에 QLoRA를 적용했다. 외장하드에서 학습 기록이 있는 일곱 버전의 최종 어댑터와 마지막 체크포인트 가중치의 SHA-256이 일치했다. 경로용은 257단계, 필지용은 407단계를 마쳤다.
- 기존 필지용 모델의 전체 훈련 자료는 3,254건, 평가 자료는 572건이다. 필지 조건·거절 문제에서 도구와 인자가 전부 일치한 경우는 195/200이다. 일반 경로는 v0.5.0에서 52/60, v0.4.1에서 60/60이어서 두 모델을 용도별로 유지한다. 이 점수는 합성 질문 평가이며 실제 거리 정확도나 자유 대화의 품질을 뜻하지 않는다.
- 이번에 로컬 GPU에서 두 어댑터를 번갈아 불렀다. 서울역에서 용산역, 부산역에서 해운대역, 현재 화면 필지 수, 지도 중심 반경 500m에 걸치는 필지 면적 합계의 도구 인자가 모두 예상과 일치했다. 전체 학습 평가를 반복한 결과와 구분한다.
- 최신 웹 빌드와 [추론기](https://github.com/jsb3182/geo-workbench-ai/blob/main/route_chat.py)를 이 PC에서만 연결해 [필지 집계](https://github.com/jsb3182/geo-workbench-web/blob/main/tests/parcel-dialog.spec.ts)와 [전국 표준노드링크 경로 분석](https://github.com/jsb3182/geo-workbench-web/blob/main/tests/route-llm.spec.ts) 통합 시험 두 개가 통과했다. 전국망은 기존 DBF 두 개를 메모리에서 읽었다. 시험 후 서버를 종료했다.

## aichactbot 브랜치에서 구현한 연결과 웹 적용

[48단계 공간분석 대화](chat-intent.md)에서 원문과 두 도구의 결과 객체를 직접 대조할 수 있다. 브라우저가 다시 해석한 조건을 확인한 뒤 분석을 실행한다.

[AI 브랜치](https://github.com/jsb3182/geo-workbench-ai/tree/aichactbot)에서 [표준 입출력 MCP 서버](https://github.com/jsb3182/geo-workbench-ai/blob/d74e00ba9aa8e8318a719d2710f080d2b0c6cfe8/workbench_mcp.py)와 [조건 검증](https://github.com/jsb3182/geo-workbench-ai/blob/d74e00ba9aa8e8318a719d2710f080d2b0c6cfe8/gis_conditions.py)을 추가했다. [설정 생성과 등록 안내](https://github.com/jsb3182/geo-workbench-ai/blob/main/OPENMAUSBOT.md)에 따라 실행한다. PC별 절대 경로를 포함한 가져오기 JSON은 Git에서 제외했다.

- `gis_route_conditions`는 경로용 v0.4.1, `gis_parcel_conditions`는 필지용 v0.5.0을 사용한다. 지명은 질문에서 차지하는 문자 범위로 돌려주고 면적과 반경은 원문에 근거가 있는지 확인한다.
- 실제 거리·면적을 구하거나 공개 웹의 현재 지도를 직접 조작하는 도구는 포함하지 않았다. 도구 결과는 실행 전 사용자가 확인할 조건이다.
- AI 단위 시험 62개를 통과했다. OpenMausBot의 ChatMcpClient 통신 클래스를 분리한 시험과 별도 PowerShell 시험에서 같은 네 질문의 어댑터와 인자가 모두 일치했다. Windows에서 첫 추론이 멈춘 원인을 확인해 표준 입력 대기 전에 NumPy를 먼저 초기화했다. 수정 후 도구 확인에 53ms, 모델을 불러온 첫 응답까지 약 77초, 이후 같은 프로세스의 응답은 건당 약 2~3초가 걸렸다.
- 시험 중 선택적 PyTorch C++ 확장의 버전 경고가 있었으며 패키지는 변경하지 않았다. 데스크톱 앱에 로그인하거나 실제 봇 권한을 부여하는 작업은 이 검증에서 제외했다. 공개 웹과 기존 HTTP 추론 서버의 설정도 변경하지 않았다.

## 최초 연계 검토

[OpenMausBot](https://github.com/milind-soni/OpenMausBot)은 여러 AI 에이전트와 도구를 연결하는 Electron 앱이다. 개인 PC에서 기존 GIS 기능을 호출하는 보조 화면으로 활용할 수 있다. 다음은 구현 전에 검토한 적용 범위다.

1. **현재 연결 방식** — 기존 GIS 추론기는 질문 한 개를 받고 검증된 조건을 반환한다. OpenMausBot의 [모델 공급자 규격](https://github.com/milind-soni/OpenMausBot/blob/main/apps/docs/content/docs/providers/model-providers.mdx)과 [도구 서버 규격](https://github.com/milind-soni/OpenMausBot/blob/main/docs/custom-mcp-servers.md)에 맞추려면 별도 연결 프로그램이 필요하다.
2. **개인 PC 실험** — 표준 입출력으로 통신하는 로컬 MCP 서버에서 경로 조건과 필지 조건을 읽는 도구 두 개를 검증했다. 전용 봇과 로컬 모델만 허용하고 임의 명령 실행·파일 쓰기·외부 전송을 차단한다. 기존 웹의 출처 제한은 그대로 둔다. [사용 분석 설정](https://github.com/milind-soni/OpenMausBot/blob/main/docs/analytics.md)과 모델 제공자에게 보내는 요청은 각각 확인한다.
3. **공개 웹** — 설치 없이 쓸 수 있는 현재 화면에서 실행할 공간분석 도구와 입력 조건을 먼저 보여 주고 사용자가 수정·확인하게 한다. 외부 AI 서비스에는 지번·좌표·인증키와 업로드 원본을 전달하지 않는다.
4. **사용 범위** — [프로젝트 라이선스 안내](https://github.com/milind-soni/OpenMausBot/blob/main/LICENSING.md)에서 공개 부분은 Apache 2.0, `enterprise/`는 별도 조건으로 구분한다. 도입 실험은 공개 부분으로 한정하고 배포 전에 사용한 파일과 고지 사항을 확인한다.
