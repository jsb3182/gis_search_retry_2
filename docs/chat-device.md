# 방문자 기기에서 실행하는 대화형 공간분석

[챗봇 열기](https://geo-workbench-33r.pages.dev/#chat) · [기기 AI 안내](https://geo-workbench-33r.pages.dev/guides/chat/#device-ai) · [사용 모델과 라이선스](https://geo-workbench-33r.pages.dev/licenses/chat-model.txt)

## 처음 시작할 때

1. 운영 사이트의 AI 공간분석에서 **기기 AI 켜기 → 모델 받기**를 누른다. 프로그램 설치, 로그인, 모델 키는 필요 없다.
2. 첫 실행 때 모델 약 397 MB, 실행 파일 약 10~17 MB를 받는다. Wi-Fi에서 시작하는 편이 좋다. 캐시가 지워지면 다시 받을 수 있다. GitHub Pages의 합성 지도 데모에서는 운영 챗봇으로 연결한다.
3. **Qwen3 · 이 기기에서 실행 중**이 뜨면 평소 쓰는 말로 질문한다. 내려받기를 취소하거나 모델을 시작하지 못해도 기본 공간분석은 사용할 수 있다.

|직접 해 볼 대화|기대 동작|
|---|---|
|서울역 근처에서 책을 빌리고 싶어|기준점과 시설 종류가 맞는지 보고 실행을 누른다. 브이월드에서 도서관 이름을 검색한다.|
|서울역에서 용산역까지 직선거리 → 아까 그 자리에 700미터 동그랗게 부탁해|용산역을 기준으로 반경 700 m 조건을 확인하고 원을 그린다.|
|아까 그 경로 반대로 → 처음 출발지 좌표|중간에 다른 분석을 해도 과거 경로와 출발지를 다시 찾는다.|
|내 별명은 별빛이야. 기억해줘 → 내 별명이 뭐였지?|현재 탭의 대화를 참고해 답한다. 실제 개인정보는 입력하지 않는다.|
|새 대화 → 처음 출발지 좌표|기기 AI가 꺼지고 이전 분석 기록을 사용할 수 없다. 지도에 그린 결과나 연 파일은 유지한다.|

## 비용과 기기 조건

- [Cloudflare Pages](https://developers.cloudflare.com/pages/functions/pricing/)의 정적 파일로 제공한다. 모델 파일 경로는 Pages Functions 호출 목록에 들어 있지 않다. 운영자 PC나 유료 추론 API를 쓰지 않는다. 방문자 기기에서 다운로드, 메모리와 연산 비용이 발생한다. 지도·교통·게시판의 기존 한도는 별도다.
- [정적 파일 하나의 크기 제한](https://developers.cloudflare.com/pages/platform/limits/)에 맞춰 19개로 나눈다. [배포 도구](https://github.com/jsb3182/geo-workbench-infra/blob/main/scripts/prepare-chat-model.mjs)는 공개본을 고정한 버전에서 받아 크기와 전체 SHA-256을 확인한다. [브라우저](https://github.com/jsb3182/geo-workbench-web/blob/main/src/features/chat/deviceWeights.ts)는 같은 출처의 조각만 사용하고 각각의 SHA-256을 다시 확인한다. 가중치는 Git에 추가하지 않는다.
- [Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)의 [Unsloth Q4_K_M 배포본](https://huggingface.co/unsloth/Qwen3-0.6B-GGUF)을 [wllama](https://github.com/ngxson/wllama)로 실행한다. 기존 개인용 GPU 학습 모델은 별도 기능이다. 한 개의 CPU 스레드와 WebAssembly를 사용하므로 기기에 따라 대답이 늦거나 메모리가 부족할 수 있다.

## 기억과 안전장치

대화와 성공한 분석을 각각 최근 6건까지 탭 메모리에 유지한다. 새로고침이나 새 대화로 초기화된다. 모델만 꺼도 대화는 유지된다. 모델 파일은 브라우저에 캐시될 수 있으나 채팅 기록은 브라우저 저장소나 서버 DB에 적재하지 않는다.

[질문 처리](https://github.com/jsb3182/geo-workbench-web/blob/main/src/features/chat/deviceDialogue.ts)에서 명확한 명령은 기존 해석을 우선한다. 앞 대화를 가리키는 말이 있으면 관련 문맥을 제공한다. 추론이 필요한 질문에서 모델은 일반 설명을 생성하거나 허용된 지도 도구와 시설 이름 중 하나를 제시한다. 조건은 사용자가 확인한다. 모델이 임의의 코드를 실행하거나 새 주소와 수치로 분석하지 않는다. [분석 기억](https://github.com/jsb3182/geo-workbench-web/blob/main/src/features/chat/analysisMemory.ts)에서 보관한 위치와 경로는 브라우저에서 다시 사용한다.

작은 모델은 주제와 이름을 잘못 연결하거나 부정확한 설명을 만들 수 있다. 모든 문장과 장기 기억을 보장하지 않는다. 실제 거리는 도로망과 좌표, 반경과 필지 면적은 GIS 도구로 계산한다. 기존과 같이 장소명, 주변 검색 범위와 시설 종류는 해당 검색 시 브이월드로 전송하며 교통은 지원 권역으로 조회한다.

## 2026년 12월 18일 배포 검증

- [웹 main](https://github.com/jsb3182/geo-workbench-web/commit/86c4e25b69e6a76d80ed42daad6c7dbf6f8421ff)과 [인프라 main](https://github.com/jsb3182/geo-workbench-infra/commit/a7bdb189bbd9908749839f28fa91824ddfdb2a94)을 반영했다. [웹 브랜치 전체 시험](https://github.com/jsb3182/geo-workbench-web/actions/runs/50228180150)과 [웹과 API 배포](https://github.com/jsb3182/geo-workbench-infra/actions/runs/50230405108)에서 Chrome 593건을 각각 통과했다. 원격에서 제외한 개인용 Qwen GPU 시험 2건은 로컬에서 통과했다. 설치된 PyTorch와 맞지 않는 선택적 C++ 확장은 생략됐다.
- 로컬 웹 149건, 배포 도구 및 공개 API 56건, [공개 데모](https://github.com/jsb3182/geo-workbench-web/actions/runs/50230365603) 80건과 운영 웹 79건을 확인했다. 패키지 감사에서 보고된 취약점은 0건이었다. 320~1,440 px 여섯 화면 폭과 Hallmark 검사, PostGIS 권한과 재적재, 비로그인 HTTPS 및 게시판 쿠키 검사도 통과했다.
- 공개 서비스의 새 Chrome 세션에서 19개 모델 조각을 내려받고 검증했다. 이 시험 환경에서 처음 준비는 약 76초였다. 모델이 관여한 네 가지 질문은 약 3~11초가 걸렸다. 기기와 회선, 캐시 상태에 따라 달라진다. 여섯 화면 폭은 같은 PC 브라우저의 창 크기로 확인했다.
- 실제 모델로 서울역 주변 도서관 명칭 검색, 직선거리 확인, 직전 위치 반경 700 m, 이전 경로 반전, 별명 재질문과 새 대화 초기화를 확인했다. 외부 모델 호스트와 운영자 PC 연결은 관찰되지 않았다. 질문 해석 품질을 보장하는 수치는 아니다. 소형 모델이 입력을 되풀이하거나 시설을 잘못 고를 수 있어 실행 전 확인을 둔다.
