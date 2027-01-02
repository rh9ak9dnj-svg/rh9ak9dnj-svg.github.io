# Q-08 RapidAPI 지원 문의 — 30초 결정 1쪽 (2027-01-01 · 마감 01-02 D-1)

- 작성: 2027-01-01 12:29 KST · 도킹3 · 회차 `R-2027-01-01-1600` · 인박스 `T-402`① · 결재 `Q-08` (`rq-doking3-rapidapi-support`, due `01-02`)
- 질문 한 줄: 보관 중인 RapidAPI 지원 문의 초안(영문 1통 · 0원 · 발송 0)을 지금 1회 제출할까요? — **승인 / 보류 / 폐기**
- 상태: **아직 `blocked` · 발송 0 · 스케줄·플로우·공개 리스팅 수정 0**. 이 문서는 읽기 전용으로 쓰며 공개 수정·제출·발송을 하지 않았습니다.

## 0. 30초 요약

| 항목 | 내용 |
|---|---|
| **무엇을** | RapidAPI 지원에 보내는 영문 문의 **메일 1통** — "스케줄은 1개(`Every 1 day`)뿐인데 scheduled 「API Healthcheck」 가 매일 11:05 같은 분에 2행으로 중복 실행된다. 플랫폼 이슈인지, 두 실행이 모두 Basic 플랜 실행 한도와 공개 `Test` 점수에 잡히는지" |
| **왜 지금** | **3일 연속 2행**(12-30 · 12-31 · 01-01) · 최근 11일(12-22~01-01) 중 **2행 6일**(12-22·24·25·30·31·01-01) / 1행 5일 · 어느 확인에서도 스케줄은 **1개**뿐(수정 0) · 12-30엔 2행 모두 실패해 공개 `Test` 78%→75%·Health Check FAILURE · 오늘 01-01은 2행 모두 1차 502(`no-deploy`)→2차 200 · 공개 `Test` **88% (22/25)** · 2행이 계속되면 12-30 같은 전패·하락이 반복될 수 있는데 원인·쿼터·점수 산정은 공개 문서로 확인되지 않음 |
| **비용** | **0원** (RapidAPI Basic 무료 · 초안 완성 · 영문 그대로 붙여넣기용) |
| **보내면 되는 것** | Drive 초안 `1vdNI0XepMftkDrYywjQJ3fjViJynT1b9` (7,036B · md5 `62dc624968fe4d3e57346ebc16f442c1`)을 support.rapidapi.com *Submit a request* 로 **1회** 제출. **플레이스홀더 4곳만** 채움: `[YOUR NAME]` · `[ACCOUNT EMAIL]` · `[ACCOUNT ID]` · `[API ID]` (실제 값은 저장소·문서에 남기지 않음) |
| **바뀌는 것** | **없음** — 스케줄·테스트 플로우·공개 리스팅·Docs **수정 0**. 생기는 것: RapidAPI 지원 티켓 1건(계정 접점 1회) |
| **나가는 정보** | 초안 본문의 실행 ID 2개(`testexecution_…`, 12-25 실행분) · 공개 endpoint URL(`invoice-core-api.onrender.com/health`) · 플레이스홀더로 채우는 이름·계정 이메일·계정 ID·API ID 4개 |
| **요청** | 아래 §3 세 가지 중 하나 — **A 승인(제출 1회, 권고) / B 보류 / C 폐기** |

## 1. 왜 지금인가 — 오늘(01-01 11:05~11:50 KST) 실측

| 항목 | 01-01 11:05 실측 | 출처 |
|---|---|---|
| scheduled 행 | **2행 모두 Successful** — 15,389 ms · 15,731 ms (두 행 다 스텝 1 `Http.get` 502 `x-render-routing: no-deploy` → 스텝 2 200 OK) | Studio Results·Execution Report (11:46~11:49) |
| 실행 ID | `testexecution_45c5f072-e6dd-4f02-ba13-5cbf75f25644` · `testexecution_d9e8847a-7462-4453-94ca-d7cefbf8624a` (2행 = 별개 실행) | 〃 |
| 스케줄 | Test Schedules **1개** — 토글 ON · `Every 1 day` · N. Virginia · `(none)` · 추가 없음 · **변경 0** | Schedule 화면 (11:50경) |
| Hub Health Check | **SUCCESS** · `Last health check test execution: 2027. 1. 1. 오전 11:05:28` | Hub Listing → General |
| 공개 지표 | **Test 88%** (22/25 · 12-31 83% → +5%p) · Latency 562 ms · Service Level 100% · Popularity 8.8 · 평점 0 · 구독자 1(BASIC) | 공개 리스팅 (11:50) |
| 실행 로그 | Analytics 12-01~01-01: **31 Successful · 17 Failed · 48 Total** = 로그 48행과 일치 | Studio Analytics |
| 창 해석 | `Test` 창은 달력 14일이 아니라 **336시간 슬라이딩** — 관측 19/19 적중 · 100% 도달일 **01-13** [추정] · 01-02 기대 **86%** [추정, 1행 성공 가정] | `t379-rolling14-verify.py` exit 0 |

**최근 11일 2행/1행 (11:05 scheduled · 12-22~01-01)**

| 날짜 | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | 12-31 | 01-01 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 행 수 | **2** | 1 | **2** | **2** | 1 | 1 | 1 | 1 | **2** | **2** | **2** |
| 결과 | 1성공 1실패 | 성공 | 둘 다 성공 | 둘 다 성공 | 성공 | 성공 | 성공 | 성공 | **둘 다 실패** | 502→200 ×2 | 502→200 ×2 |

- 2행 6일(12-22·24·25·30·31·01-01) / 1행 5일(12-23·26·27·28·29). **최근 3일 연속 2행.**
- 실제 피해: 12-30 두 행 모두 Failed → 공개 `Test` 78%→75% · Health Check FAILURE. 정상일에도 두 행이 같은 콜드 상태에서 함께 출발해 1차 502 가 두 번 겹침(오늘 2행 모두 1차 502 → 약 13.3~13.5초 뒤 200).
- 초안이 묻는 것(공개 문서로 확인 안 됨): ① 알려진 플랫폼 이슈인지, 우리 쪽에서 바꿀 것이 있는지 ② 두 실행이 모두 Basic 플랜 실행 한도에 잡히는지 ③ 공개 `Test` 점수에 두 실행이 모두 반영되는지(중복 실패도 각각 실패로 세는지).
- 초안 본문은 12-25 작성분으로 관측 예시가 12-22·24·25 까지 적혀 있음 — 발송 시 본문은 고치지 않고 플레이스홀더 4곳만 채워 그대로 제출합니다(오늘까지의 수치는 이 1쪽과 tracker §18 에 기록).
- 스케줄 시각 변경·재시도 추가는 제안하지 않습니다(12-28 판정: 주기·시각 변경은 효과 미입증 · 11:05 고정 유지).

## 2. 답이 없을 때의 위험

- 2행 패턴이 이어지면 두 행이 함께 실패하는 날(12-30 형) 공개 `Test` 가 두 배로 떨어지고 Health Check 는 다음 성공까지 FAILURE 로 남습니다.
- 쿼터(Basic 실행 한도)와 공개 `Test` 산정 방식이 확인되지 않아, 지금은 01-13 100% 도달 [추정] 이 계속 유효한지도 확정할 수 없습니다.
- 반대로 문의 비용은 0원·메일 1통·수정 0 이라 잃는 것이 없습니다.

## 3. 선택지 (하나만 골라 주시면 됩니다)

| 선택 | 뜻 | 하면 일어나는 일 |
|---|---|---|
| **A 승인 (권고)** | support.rapidapi.com *Submit a request* 로 초안 1회 제출 | RapidAPI 지원 티켓 1건 생성(계정 접점 1회) · 0원 · 스케줄·플로우·공개 리스팅 수정 0 · 공식 답으로 위 3개 질문 확정 |
| **B 보류** | 초안을 Drive 에 계속 보관(발송 0 · 현재 상태 그대로) | 계정 접점 0 · 2행이 계속되면 전패·`Test` 하락 반복, 질문 3개 미확인 유지 |
| **C 폐기** | 문의하지 않고 초안 폐기 | 계정 접점 0 · 질문 3개 미확인 유지 · 초안 관리 종료 |

## 4. 승인하시면 이렇게 합니다 (지금은 0)

1. support.rapidapi.com → *Submit a request* → Technical 선택.
2. 초안 §1 의 Subject·Body 를 그대로 붙여넣고 **플레이스홀더 4곳만** 실제 값으로 채움 — 실제 값은 저장소·문서에 남기지 않음.
3. **제출 1회** → 받은 티켓 번호·시각·응답을 `office/keyring/assets/invoice-api/t347-rapidapi-inquiry-receipt-2027-01-02.md` 로 기록 → 완료 보고.

## 5. 지금 상태 (01-01 12:29 KST 확인)

- `office/decisions/doking3.jsonl`: **3행 그대로** (마지막 `d-1219-003`) — `rq-doking3-rapidapi-support` 결정 **0** → `Q-08` `blocked` 유지.
- Drive 초안 `1vdNI0XepMftkDrYywjQJ3fjViJynT1b9`: `text/markdown` **7,036B** · modified 2026-12-25 03:29:16Z(12-25 12:29 KST) **그대로** · 내려받아 대조 md5 `62dc624968fe4d3e57346ebc16f442c1` = 저장소 `t347-rapidapi-dup-trigger-inquiry-draft-2026-12-25.md` 와 동일 → **발송 0·수정 0**.
- `requests` **8/8** 유지 · 새 요청 0 · `Q-01`~`Q-08` 전부 `blocked`.

## 6. 근거 파일

- `office/keyring/assets/invoice-api/t391-rapidapi-support-inquiry-0won-verdict-2026-12-31.md` (0원 결재 상정 판단)
- `office/keyring/assets/invoice-api/t347-rapidapi-dup-trigger-inquiry-draft-2026-12-25.md` (영문 초안 원문 · Drive 사본과 md5 동일)
- `office/keyring/assets/invoice-api/rapidapi-healthcheck-evidence-2027-01-01.md` (01-01 11:05 실측 · 캡처 9장)
- `office/keyring/assets/invoice-api/rapidapi-test-recovery-tracker-2026-12-19.md` §18 (01-01 · 336시간 슬라이딩 · 19/19 적중 · 01-02~01-14 궤적)

## 7. D-DAY 갱신 (2027-01-02 10:12 KST · `T-406`①)

- **오늘 01-02이 마감일(D-DAY)** — 10:12 KST 기준 `office/decisions/doking3.jsonl` **3행 그대로**(마지막 `d-1219-003`) → `rq-doking3-rapidapi-support` 결정 **0** → `Q-08` **`blocked` 유지 · 발송 0** · 스케줄·플로우·공개 리스팅 수정 0 · Drive 초안 수정 0.
- **D-DAY 판단 1줄: 보류·유지 권고(요청 내리지 않음)** — `12-30`·`12-31`·`01-01` **3일 연속 2행**(최근 11일 중 6일 2행) 재발 중이므로 아직 폐기할 근거가 없습니다. 오늘 `11:05` 실행에서도 2행 여부는 `11:15` 실측 회차에서 `tracker` §19 와 이 1쪽에 반영합니다.
- 승인 시 실행 절차는 §4 그대로(초안 1회 제출 · 플레이스홀더 4곳만 · 0원). `requests` **8/8** 유지 · 새 요청 0.
- **11:15 실측 반영(11:23 KST)**: 01-02 11:05 scheduled 는 **1행 Successful 14,129 ms**(1차 502 `no-deploy` 587 ms → 2차 200 13,540 ms) — **3일 연속 2행 중복이 오늘 1행으로 멈춤**. 공개 `Test` **86%**(18/21 · 88→86 · §18-5 「1행 성공」 적중) · Hub Health **SUCCESS** 11:05:27 · Analytics 32/17/49(12-02~01-02) · Latency 562→1407 ms(30일 평균, 원인 미상). 중복이 1행으로 돌아왔어도 원인·쿼터·점수 산정 질문 3개는 풀리지 않아 **보류·유지 권고는 그대로** 둡니다(결정 0 → `blocked`·발송 0). 상세 `rapidapi-healthcheck-evidence-2027-01-02.md` · `tracker` §19.
- 메일(01-01 12:30 KST 이후): Gmail 8통 · NAVER INBOX 9통 · Junk 1통 — 도킹3 심사·반려·정산·보안 변동 0 · `AI-POT 1급 합격자 발표` 0.
