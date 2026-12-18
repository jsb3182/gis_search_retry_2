# 48단계 · 한국어 공간분석 대화

[공간분석 챗봇](https://geo-workbench-33r.pages.dev/#chat)에서 한 번에 한 가지 분석을 요청한다. 공개 웹은 브라우저에서 문자 단위 분류와 장소·단위·조건 검증을 거쳐 계산한다. [대화 예시와 선택 기능](https://geo-workbench-33r.pages.dev/guides/chat/#chat-intent)을 참고한다.

## 사용 흐름

|입력|확인할 결과|
|---|---|
|서울역이랑 용산역 얼마나 떨어져 있어?|도로 최단거리와 직선거리 중 하나를 고른다. 두 역의 직선거리는 약 2.82 km다.|
|반대로 차로 가면요?|직전 두 지점을 바꿔 도로 길이의 합이 최소인 경로를 계산한다. 소요 시간과 통제는 반영하지 않는다.|
|거기서 500미터만큼 원 그려줘|직전 도착지를 중심으로 그린다. ‘여기’는 현재 지도 중심이다.|
|그럼 1.5km로 바꿔 줘|같은 위치에서 반경을 변경한다.|
|전체 1천㎡ 이상 필지는 몇 개야?|대상 레이어와 1,000㎡ 이상 조건을 확인한다. 예제 필지 3개가 모두 해당한다.|
|그럼 평균은요?|같은 자료와 제한을 사용한다. 예제 필지 3개의 평균은 약 2,088.49㎡다.|
|서울역 주변 차 좀 막혀?|가까운 도심의 저장된 교통 자료와 한국 시간 기준 수집 시각을 확인한다.|

- 거리 방식을 정하지 않은 비교와 모든 필지 집계는 확인 후 실행한다. 다른 질문도 **실행 전 조건 확인**을 켜면 실행 전에 읽고 **질문 수정**으로 필요한 부분을 바꿀 수 있다. 선택하지 않은 계산을 취소하면 앞선 분석을 그대로 유지한다.
- 두 지점이 확정된 뒤 도로 경로를 계산할 수 없어도 직선거리로 이어서 질문할 수 있다. [연속 질문과 대화 초기화](chat-turns.md)에서 입력 예시를 확인한다. 필지 후속 질문은 직전 레이어를 우선 선택하며 현재 자료와 화면 범위는 다시 확인한다. 범위 계산은 EPSG:5186 기준이며 경계가 겹치는 각 필지의 전체 면적을 집계한다. 반경은 10m부터 50km까지다.
- 자연어 지원 범위는 거리, 위치·좌표, 반경, 면적, 레이어의 필지 집계, 2D 주제도 표시와 저장된 도심 교통이다. 복합 조건, 예상 시간, 소유자 조회나 모호한 장소는 재질문하거나 다른 표현을 안내한다. 알 수 없는 내용을 임의의 GIS 수치로 응답하지 않는다.

## OpenMausBot과 웹 사이의 경계

[AI 저장소의 로컬 도구](https://github.com/jsb3182/geo-workbench-ai/blob/main/OPENMAUSBOT.md)는 선택 사항이다. 질문에서 출발지·도착지 또는 필지의 범위와 집계 조건을 추출한다. **OpenMausBot 결과 대조**에는 도구가 받은 원래 질문과 결과 객체만 입력한다. 서버 설정, 주소 원본, API 키와 대화 기록을 넣지 않는다.

[검증 코드](https://github.com/jsb3182/geo-workbench-web/blob/main/src/features/chat/dialogue.ts)는 도구 종류와 어댑터 버전, 확인 필요 여부, 계산 전 상태와 인자를 브라우저가 독립적으로 얻은 값과 대조한다. 누락·추가·중복 필드가 있거나 위치·반경·필터가 다르면 실행하지 않는다. 문자 위치만으로는 길이가 같은 지명을 구별할 수 없으므로 원문과 방향을 사용자가 직접 확인한다. 취소하거나 질문을 수정하면 붙여 넣은 결과를 지운다.

이 대조 기능은 localhost나 외부 모델에 요청하지 않는다. 별도로 선택하는 PC Qwen 대조는 로컬 전용이며 승인 시 질문만 전송한다. 일반 장소 검색은 브이월드에 장소명을 보내며 공개 도로망과 필지 계산은 방문자 기기에서 처리한다. 공개 서비스에서 모델 가중치, 개인 도로망, 업로드한 원본과 서버 키를 배포하지 않는다.

## 검증 기록

- [한국어 표현](https://github.com/jsb3182/geo-workbench-web/blob/main/tests/spatial-language.spec.ts), [필지 조건](https://github.com/jsb3182/geo-workbench-web/blob/main/tests/parcel-analysis.spec.ts), [변조 거부와 후속 질문](https://github.com/jsb3182/geo-workbench-web/blob/main/tests/chat-dialogue.spec.ts), [브라우저 대화 시험](https://github.com/jsb3182/geo-workbench-web/blob/main/tests/chat-conversation.spec.ts)을 추가하거나 보강했다.
- 로컬 챗봇 시험 30건과 모바일 새 방문자 시험을 통과했다. 실제 GPU에서 [두 MCP 도구](https://github.com/jsb3182/geo-workbench-ai/commit/266ee368f1c7e77d92c36e135cbbbfcf0bd4be9b) 질문 4건과 AI 단위 시험 62건을 통과했다. PyTorch 선택 확장 버전 경고가 있었으며, OpenMausBot 데스크톱 앱 전체나 모델 제공자 계정은 시험 범위에 포함하지 않았다.
- 최종 웹 빌드에서도 이 PC의 Qwen과 경로·필지 어댑터를 연결해 Chrome 통합 시험 2건을 별도 실행했다. 도로망 조회와 필지 개수 대조가 통과했다.
- 의존성 검사에서 알려진 취약점이 보고되지 않았다. 공개 파일 검사와 민감 문자열 검사, 웹 변경분의 추가 전송·영구 저장·HTML 삽입 경로 검토를 수행했다.

## 2026년 12월 17일 배포 확인

- [웹 main](https://github.com/jsb3182/geo-workbench-web/commit/e26f5e32d989fd80e31e45016e2cdd00daac8c79)과 [AI main](https://github.com/jsb3182/geo-workbench-ai/commit/266ee368f1c7e77d92c36e135cbbbfcf0bd4be9b)에 각각 병합했다. 로컬 모델과 개인 설정은 올리지 않았다. 웹은 설치 없이 이용할 수 있다.
- [첫 전체 시험의 실패](https://github.com/jsb3182/geo-workbench-web/actions/runs/49986263403)는 기존 주소 검색 시험이 챗봇의 새 체크박스까지 찾으면서 발생했다. 장소와 주소 입력란의 접근성 이름을 지정했다. 검색 결과·필지 번호 검증은 유지했다. [최종 전체 시험](https://github.com/jsb3182/geo-workbench-web/actions/runs/49988559160)과 [운영 배포](https://github.com/jsb3182/geo-workbench-infra/actions/runs/49990481490)에서 각각 434건 통과, PC GPU 전용 2건은 로컬에서 통과했다.
- [합성 지도 데모](https://github.com/jsb3182/geo-workbench-web/actions/runs/49990451057) 게시 후 12건, [공개 웹](https://geo-workbench-33r.pages.dev/#chat) 게시 후 18건이 통과했다. 양쪽 게시 버전이 웹 main과 일치했다. 서울 PostGIS 연동과 재적재, HTTPS 전환과 헤더, 비로그인 접속, 게시판 DB·권한·쿠키 격리 검사도 통과했다.
- 공개 웹에서 도구의 정상 응답 예시를 붙여 넣고 확인한 뒤 실제 공개 도로망으로 서울역에서 용산역까지 도로 최단거리 4.05 km를 구했다. 이어서 직선거리 2.82 km를 확인했다. 서울역 교통은 서울 도심 코드로 한 번 요청했고 방문자 PC의 로컬 서버 요청은 없었다. 이 수치는 당시 공개 자료를 기준으로 한 분석 결과다.
