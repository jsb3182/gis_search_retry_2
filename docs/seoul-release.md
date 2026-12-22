# 서울 Java 운영 검토와 한국어 챗봇 검증

2026-12-22 · [공개 챗봇](https://geo-workbench-33r.pages.dev/#chat) · [합성 공개 데모](https://jsb3182.github.io/geo-workbench-web/#chat)

## 지금 켜져 있는 서비스

브라우저 챗봇의 한국어 해석을 개선했다. 공개판은 사용자의 PC에 설치된 GPU 서버가 꺼져 있어도 이 변경을 쓸 수 있다. 브라우저의 선택형 모델과 이번에 학습한 개인 PC용 Qwen 어댑터는 서로 다르다. 주소 조회 시 브이월드로 직접 요청할 수 있고, 기존 게시판과 서울 DB 상태 함수는 따로 동작한다. 서버를 바꾸지 않았고 Oracle 계정·인스턴스·비밀값·방화벽·새 인증 설정을 사용하거나 변경하지 않았다.

## Oracle 서울 보류와 자료별 확인 사항

**실제 이용자의 입력이 들어가는 Java 경로는 보류했다.** Oracle 서울이 국내 리전이라는 사실만으로 모든 데이터의 처리 장소와 이용조건이 증명되지는 않는다. 프로그램 게시, 실제 서비스 처리 위탁, 지도의 복제·배포는 각각 따로 판단한다. 아래는 연결 전 확인 목록이며 사업별 법률 자문이나 적법성 인증을 대신하지 않는다.

| 구분 | 확인한 내용과 남은 판단 |
|---|---|
| 프로그램과 합성 시험 | GitHub에는 웹·서버·시험 코드, 합성 문형, 운영 검토 기록과 빌드한 Java 이미지를 게시했다. 등록 자료 원본, 비밀값, 개인 모델 가중치는 제외했다. [서울 상시 무료 조건·훅 절차](https://github.com/jsb3182/geo-workbench-infra/blob/main/docs/seoul-deployment.md)를 별도로 기록했다. |
| 측량성과 | [공간정보관리법 제16조](https://www.law.go.kr/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=900116712)와 [제21조](https://www.law.go.kr/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=900116687)가 정한 기본·공공측량성과의 국외 반출에는 제한이 있다. 각 원본·산출물의 해당 여부, 반출 여부와 예외·허가를 확인한다. |
| 브이월드 | [이용약관](https://www.vworld.kr/v4po_prcint_a001.do)과 [저작권정책](https://www.vworld.kr/v4po_prcint_a006.do)을 확인했다. API의 무단 저장·제공과 제한 3D 자료의 무단 복제·유출을 피한다. 다운로드 자료는 각각의 표시와 다른 권리를 확인한다. [자료 대장](site-data-70-80.md)의 서울 건물과 90m DEM, 개인 신청 자료와 AI Hub 라벨을 Oracle에 보내지 않았다. |
| 이용자 입력 | 서버 연결판은 [요청 코드](https://github.com/jsb3182/geo-workbench-web/blob/main/src/api/client.ts)와 [호출부](https://github.com/jsb3182/geo-workbench-web/blob/main/src/App.vue)에 따라 주소, 좌표, 지번, 도형, 파일과 개인 API 키를 전송할 수 있다. 위치 권한과 현재 위치의 외부 처리도 따로 검토한다. [위치정보법 제15조](https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1029559495)와 [제9조](https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1032065391) 적용 여부를 확인한다. |
| 운영·지원과 로그 | [Oracle 개인정보 처리 정책](https://www.oracle.com/legal/privacy/services-privacy-policy.html) I.7 및 II.3에는 해외 처리가 가능한 경우가 있다. 계약과 지원 접근·백업·요청 로그·하위 수탁자 범위를 확인한다. 개인정보라면 [처리위탁 문서·공개와 관리](https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1034265383), [국외 조회를 포함한 국외이전 근거·보호조치](https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029334743)를 확인한다. 기존 CDN과 게시판도 별도 검토 대상이다. |

## 시험과 배포 근거

- [웹 36d0d63](https://github.com/jsb3182/geo-workbench-web/commit/36d0d635a142156a73c6ea9254a3ddc5899e6eb1)에서 일조와 그림자의 상대 시각, 조망 요청과 모호한 지시를 구분한다. 대화 중 기준 시각이 없거나 자정을 넘으면 다시 확인한다. 기기 모델을 끈 전체 시험은 817건이 통과했고 GPU 전용 2건은 GPU 통합 10건 안에 포함해 별도로 통과했다. [기능 브랜치 전체 시험](https://github.com/jsb3182/geo-workbench-web/actions/runs/51043556473)과 [데모 게시](https://github.com/jsb3182/geo-workbench-web/actions/runs/51047723894)도 성공했다.
- [개인 모델 bf56e6f](https://github.com/jsb3182/geo-workbench-ai/blob/bf56e6f438b03cb8ca14d857340cf1a02a905e82/site-upgrade.md)는 합성 320문장을 추가해 총 880문장으로 학습했다. 이전·신규 모델을 같은 GPU로 비교했다. 211건은 192→202, 기존 대화 140건은 112→130, 사전 고정 30건은 26→29건 정답이었다. 기존에 맞던 7건의 손실을 포함한 수치다. 가짜 침수 수치 요청을 강우로 오분류했으나 화면은 보류했다. AI 단위 시험 100건, 별도 실제 GPU 제안 2회, 사용자의 비교 선택과 계산까지 검증했다.
- [Java 68925a8](https://github.com/jsb3182/geo-workbench-backend/actions/runs/51045844879)는 임시 PostGIS의 권한과 공간 연산을 포함한 로컬 52건과 [컨테이너 시험](https://github.com/jsb3182/geo-workbench-backend/actions/runs/51045304393)을 통과했다. 공개 이미지 SHA를 상태 응답과 대조한다. DB 연결만으로 운영 Java가 정상이라고 판정하지 않는다.
- [인프라 af5ed5e](https://github.com/jsb3182/geo-workbench-infra/commit/af5ed5e21028b0a351e6ad3a42072e1b9326b1b8)는 임시 DB를 포함한 Node 시험 98건과 Python 수신기 시험 8건, [원격 PostGIS 검증](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51047928913)을 통과했다. 공개 npm 잠금 파일 두 개는 점검 시 알려진 취약점 0건이었다. 모든 구성 요소의 취약점 부재를 보증하지 않는다.
- 루프백에서 실제 훅 수신부, Java 웹 프로필, 임시 PostGIS 전용 계정을 연결해 인증 POST 한 번, 상태 조회, 사전 요청, 합성 변환과 미승인 출처 403을 확인했다. 이때 대상 URL을 루프백으로 매핑하고 컨테이너 교체를 모의 처리했다. 서버 수신기는 GitHub의 실제 메인 및 게시 성공도 읽기 전용으로 대조했다. VM 재기동·실부하, 실서버 이미지 전환과 복구, TLS·인증서·방화벽, 운영 DB 역할 및 실사이트 Java 연결은 미검증이다.
- [기존 운영 웹 배포](https://github.com/jsb3182/geo-workbench-infra/actions/runs/51048096471)가 성공했다. 운영 주소와 합성 데모가 모두 웹 `36d0d63`과 일치했다. 개인 GPU를 끈 공개 웹의 PC·모바일에서 각각 시각 질문 30건과 기존 질문 140건이 기대한 화면 응답과 일치했다. 좌표 변환, 게시판과 서울 DB 상태도 확인했다. 당시 요청한 네 가지 생활 질문에는 이 시험이 충분하지 않았다.
- 이후 요청에 따라 **Oracle 서울도 보류**했다. 새 계정·CLI·운영 Java·배포 훅은 연결하지 않았다. [국내 무료 후보와 주변 시설 질문 시험](nearby-talk.md)에서 후속 내용을 확인한다.
