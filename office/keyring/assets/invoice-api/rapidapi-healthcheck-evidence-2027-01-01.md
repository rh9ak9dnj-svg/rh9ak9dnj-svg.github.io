# T-398 ① — 01-01 11:05 scheduled Health check **2행 모두 Successful**(1차 502 `no-deploy` → 2차 200, 15,389 ms·15,731 ms) · 3일 연속 2행 · Hub Listing Health SUCCESS · 공개 Test **88%** (22/25) — 창은 336시간 슬라이딩으로 확정 (2027-01-01)

2027-01-01 11:45~11:56 KST, 원격 브라우저(Chrome, exit KR, 기존 로그인 세션)로 RapidAPI Studio → Invoice Core API → Tests(Results·Schedule) → Hub Listing → General, 그리고 공개 리스팅·Analytics 를 읽기 전용으로 확인했다. 정기 48시간 회차(`2027-01-01 11:43~`)의 일부다.

## 1. 01-01 11:05 scheduled Health check [확정 — Studio Results·Execution Report]

Results 표의 `Today at 11:05 AM` 행은 **2행**이고 **둘 다 Successful** 다. 두 행 모두 1차 `Http.get` 이 502(`x-render-routing: no-deploy`)였고, 2차 `Http.get` 이 약 13초 콜드 기동 뒤 200을 받아 통과했다.

| 항목 | 실행 #1 (표 첫 행) | 실행 #2 (표 둘째 행) |
|---|---|---|
| 실행 | Today at 11:05 AM · scheduled · complete · (none) · N. Virginia | 〃 |
| 결과 | **Successful · 15,389 ms** | **Successful · 15,731 ms** |
| 실행 ID | `testexecution_45c5f072-e6dd-4f02-ba13-5cbf75f25644` (Timeout 300,000 ms) | `testexecution_d9e8847a-7462-4453-94ca-d7cefbf8624a` (Timeout 300,000 ms) |
| 스텝 1 `Http.get` | **2,043.33 ms — 502 Bad Gateway** · `GET https://invoice-core-api.onrender.com/health` | **2,144.82 ms — 502 Bad Gateway** · 같은 GET |
| 스텝 1 응답 헤더 | `date: Fri, 01 Jan 2027 02:05:13 GMT` · `content-type: text/html; charset=utf-8` · `rndr-id: 5a559c99-a7a3-476d` · **`x-render-routing: no-deploy`** · `cf-cache-status: DYNAMIC` · `server: cloudflare` · `cf-ray: a72df52b0d11f749-IAD` | `date: Fri, 01 Jan 2027 02:05:13 GMT` · `content-type: text/html; charset=utf-8` · `rndr-id: db2d32f1-1f59-42bd` · **`x-render-routing: no-deploy`** · `cf-cache-status: DYNAMIC` · `server: cloudflare` · `cf-ray: a72df5265914824e-IAD` |
| 스텝 2 `Http.get` | **13,307.22 ms — 200 OK** · 본문 `{"ok": true, "engine": "invoice-core/0.1.0", "version": "0.1.0", "time": 1798769128}` | **13,544.07 ms — 200 OK** · 본문 `{"ok": true, "engine": "invoice-core/0.1.0", "version": "0.1.0", "time": 1798769127}` |
| 스텝 2 응답 헤더 | `date: Fri, 01 Jan 2027 02:05:28 GMT` · `content-type: application/json` · `cache-control: no-store` · `rndr-id: 971c8d3e-1fbd-495e` · **`x-render-origin-server: uvicorn`** · `vary: Accept-Encoding` · `cf-ray: a72df538098af749-IAD` | `date: Fri, 01 Jan 2027 02:05:27 GMT` · `content-type: application/json` · `cache-control: no-store` · `rndr-id: 470f5146-d7cb-411a` · **`x-render-origin-server: uvicorn`** · `vary: Accept-Encoding` · `cf-ray: a72df5344e3a824e-IAD` |
| 스텝 3 `Assert.equals` | 0.01 ms — 통과 `apiResponse2.status == "200"` | 0.03 ms — 통과 |

| 항목 | 실측값 |
|---|---|
| Hub Listing → General → Health Check Status | **SUCCESS** · 툴팁 `Last health check test execution: 2027. 1. 1. 오전 11:05:28` · Health Check URL `/health` · Save/Discard **disabled**(미저장 변경 0) |
| Schedule (11:50경 화면) | Test Schedules **1개** — 토글 ON · `Every 1 day` · N. Virginia · `(none)` · `+ Add Schedule` 아래 추가 항목 없음 · 편집·변경 0 |
| 같은 날 11:53 KST 게이트웨이 경유 `POST /v1/parse/invoice {"raw":123}` | **422 INVALID_BODY · 19.52 s(콜드 웨이크)** · 응답 헤더 `x-request-id: req_1a967a6dcc6f4e109fa3a987` = 본문 `request_id` · `x-render-origin-server: uvicorn` · `x-rapidapi-request-id` 있음 → **`1119caa`(12-30) 배포 뒤 새 봉투 헤더가 게이트웨이 경유에서도 유지** |
| 같은 요청 2회(웜, 11:53:31) | **422 INVALID_BODY · 0.257 s** · `x-request-id: req_1d942934ded34a2bb9cbe7c6` = 본문 `request_id` (기록: `gateway-error-envelope-2027-01-01.txt`) |

- **행 수 = 2행(3일 연속)**: 12-30 2행(모두 Failed) → 12-31 2행(모두 Successful) → 01-01 2행(모두 Successful). 최근 11일(12-22~01-01) 2행 6일(12-22·24·25·30·31·01-01) / 1행 5일(12-23·26·27·28·29). 스케줄은 1개 그대로다.
- **오늘의 502 양상**: 두 행 모두 1차 502(`no-deploy`) → 2차 약 13.4~13.5초 대기 후 200. 12-31(1차 502 → 2차 약 14.7초 200)과 같은 패턴.
- 두 행의 스텝 1 `date` 는 같은 초(02:05:13 GMT = 11:05:13 KST), 스텝 2 `date` 도 02:05:27~28 GMT → 같은 시각대에 트리거된 것으로 보인다[추정]. 정확한 트리거 타임스탬프는 Studio 화면에 없어 미확인.
- 이번 확인에서 아무것도 저장하지 않았다(공개 리스팅·Docs·테스트 플로우·스케줄 수정 0).

## 2. 공개 리스팅 지표 [확정 — 11:50 KST 화면] · Analytics 대조

| 지표 | 12-31 11:22 | **01-01 11:50** | 변화 |
|---|---:|---:|---:|
| **Test 배지** | 83% | **88%** | **+5%p** |
| Latency | 562 ms | **562 ms** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Popularity | 8.8 | **8.8** | 그대로 |
| 평점 | 0 (0) | **0 (0)** | 그대로 |

- 플랜 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO ⭐` 그대로(수정 0) · `Subscribed to BASIC` · 구독자 1.
- **Studio Analytics(12-01 ~ 01-01)**: `31 Successful · 17 Failed · 48 Total test runs` — 우리 실행 로그 48행(성공 31·실패 17)과 **정확히 일치**. 로그에 빠진 실행·빠진 실패는 없다.
- **Test 88% = 22/25 — 「2행 모두 성공」이 아니라 '창의 경계'가 달랐다**: 달력 14일 모형은 01-01 에 18/21 = 86% 를 예상했는데 실측은 88% 였다. 88% 가 되는 창은 **지금(11:50)부터 336시간(14일) 거슬러** 올라간 22/25 다 — 12-18 11:05 실패(11:05+14일=01-01 11:05)는 이미 창 밖으로 나갔고, 12-18 11:51·11:54·12:14·12:35 manual 성공 4건은 아직 안에 있다. 즉 창은 달력 날짜([t-13..t])가 아니라 **실행 시각 기준 14×24시간 슬라이딩**이다 [관측 19점 전부 적중].
- 남은 실패(01-01 11:50 창 12-18 11:50~01-01 11:50) 3건: 12-22 11:05 #2 · 12-30 11:05 ×2.

## 3. 검산 스크립트 — 336시간 슬라이딩 모형 · 관측 19점 **19/19 적중** · 100% 도달일 01-13

`t379-rolling14-verify.py` 에 01-01 2행(성공 2)과 관측 01-01 11:50(88%)을 넣고, 창을 **336시간 슬라이딩**으로 바꿔 재실행 → **exit 0**, 48행(성공 31·실패 17), 관측 19점 19/19 적중, 직접 창 합산 = 증분 재귀 일치. (참고로 옛 달력 모형은 18/19 — 01-01 만 86% 로 빗나간다.)

```
19  2027-01-01 11:50    22/25    22/25    88    88  적중  (§18-2 (2행 모두 성공 = 22/25))

적중: 19/19 · 두 방법(직접 창 합산 = 증분 재귀) 전 지점 일치
참고 — 달력 14일 [t-13..t] 모형: 18/19 적중 · 마지막(01-01) 예측 86%(18/21) vs 실측 88%
```

- **가정 하나**: 12-08 manual 2건(#8·#9)은 시각이 기록에 없다. 12-08 11:11~11:16 KST Render 전환 작업 중 실행으로 보고 11:15 로 두었다 [추정]. 슬라이딩 모형에서 12-22 11:58 관측이 35% 로 맞으려면 두 건이 11:58 이전이어야 한다(달력 모형에서는 시각과 무관했다).

### 3-1. 01-02 ~ 01-14 Test 배지 궤적 (01-01 11:50 실측 22/25 기점 · 가정: 매일 scheduled 1행 Successful · 11:20 관측)

| 날짜 | 창 | 분자/분모 | **Test 배지** |
|---|---|---:|---:|
| 01-01 11:50 (실측) | 12-18 11:50 ~ 01-01 11:50 | 22/25 | **88%** |
| **01-02** | 12-19 11:20 ~ 01-02 11:20 | 18/21 | **86%** |
| 01-03 | 12-20 11:20 ~ 01-03 11:20 | 18/21 | 86% |
| 01-04 | 12-21 11:20 ~ 01-04 11:20 | 18/21 | 86% |
| **01-05** | 12-22 11:20 ~ 01-05 11:20 | 18/20 | **90%** |
| 01-06 | 12-23 11:20 ~ 01-06 11:20 | 17/19 | 89% |
| 01-07 | 12-24 11:20 ~ 01-07 11:20 | 16/18 | 89% |
| 01-08 ~ 01-12 | (12-25~12-29 이탈) | 15/17 | 88% |
| **01-13** | 12-30 11:20 ~ 01-13 11:20 | 16/16 | **100% ← 100% 도달일** |
| 01-14 | 12-31 11:20 ~ 01-14 11:20 | 15/15 | 100% |

- 100% 도달일은 **01-13** 그대로(12-30 실패 2건이 마지막 이탈). 슬라이딩 창에서는 01-02 에 12-18/12-19 가 빠르게 빠지며 86% 로 내려간 뒤 다시 오른다. [추정] 매일 scheduled 1행 Successful 가정.

### 3-2. 01-02 당일 시나리오 (01-01 11:50 실측 22/25 · 창 이탈 후 17/20 = 85% 에서 시작)

| 01-02 결과 | 분자/분모 | Test 배지 |
|---|---:|---:|
| 1행 성공 (기본 가정) | 18/21 | **86%** |
| 2행 모두 성공 | 19/22 | 86% |
| 2행 중 1성공 1실패 | 18/22 | 82% |
| 1행 실패 | 17/21 | 81% |
| 2행 모두 실패 | 17/22 | 77% |

## 4. 증거 파일 (A-95·A-98 — 상단 계정 헤더·아바타 잘라 저장)

| 파일 | 내용 | 크기·md5 |
|---|---|---|
| `rapidapi-healthcheck-results-2027-01-01.png` | Results 표 — Today 11:05 2행 모두 Successful(15,389·15,731 ms) + Yesterday 2행 Successful + 12-30 2행 Failed | 146,036B · `304e8cec35b71c72d4fa07179767051e` |
| `rapidapi-healthcheck-exec-report-2027-01-01-row1.png` | 실행 #1 `…45c5f072…` 머리 — Success·15,389 ms·스텝 1 2,043.33 ms 502 헤더(`no-deploy`)·스텝 2 13,307.22 ms 200 | 95,844B · `33d9a5394a6ddeed9b3c90f0231fb1db` |
| `rapidapi-healthcheck-exec-report-2027-01-01-row1-headers.png` | 실행 #1 하단 — 스텝 1·2 응답 헤더 전문(`no-deploy` / `uvicorn`)·Assert 통과 | 74,922B · `7a7bae8626f8bbd3646b9c5feb9e614a` |
| `rapidapi-healthcheck-exec-report-2027-01-01-row2.png` | 실행 #2 `…d9e8847a…` 머리 — Success·15,731 ms·스텝 1 2,144.82 ms 502·스텝 2 13,544.07 ms 200 | 73,740B · `d1fe35ac9e5d2c4a2f27641e98f06b0a` |
| `rapidapi-healthcheck-exec-report-2027-01-01-row2-headers.png` | 실행 #2 하단 — 스텝 1·2 응답 헤더·Assert 통과 | 74,638B · `9e512712dbedbfc8a450d7497773000b` |
| `rapidapi-hublisting-healthcheck-success-2027-01-01.png` | Hub Listing General — Health Check Status **SUCCESS**·툴팁 `2027. 1. 1. 오전 11:05:28`·Save/Discard 비활성 | 63,620B · `b872f5b975075c28e5d4022340b1f34d` |
| `rapidapi-public-listing-metrics-plans-2027-01-01.png` | 공개 리스팅 — `88% Test`·8.8 Popularity·100% Service Level·562ms Latency·평점 0·플랜 3줄 | 29,234B · `441ddbbb75f445533bf1a4615bdb4350` |
| `rapidapi-schedule-single-2027-01-01.png` | Schedule — Test Schedules 1개(ON · `Every 1 day` · N. Virginia · `(none)`)·`+ Add Schedule` | 29,771B · `73e4cedaca7afe0d94dd1fee84678731` |
| `gateway-error-envelope-2027-01-01.txt` | 게이트웨이 경유 422 응답 헤더 발췌(`x-request-id` = 본문) · 본문 (키 원문 없음) | 782B · `ed3d7e2b5ba48c4ca897b1cd6c921ebf` |

## 5. 다음에 이어서 할 일

1. 01-02: 11:05 scheduled 행 수·결과 → 이 표의 「01-02 당일 시나리오」와 대조(기대 86%).
2. `rq-doking3-rapidapi-support`(0원·지원 문의 1통, `Q-08`) — 대표님 결재 대기 · 발송 0 유지. 3일 연속 2행이지만 새 요청·문의 없음.
3. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm`·`rq-doking3-wonback-edge` 승인/권한이 오면 해당 실행.
4. 메일(10:12 KST 이후): Gmail 신규 2통(11:48 ChatGPT·12:02 Frameo — 모두 광고/마케팅) · NAVER INBOX 신규 1통(01-01 11:03 Riot Games 광고성 정보 동의 안내)·Junk 1통(옥션 광고) — RapidAPI·도킹3 심사·반려·정산·보안 변동 0 · AI-POT 합격자 발표 메일 0. `office/decisions/doking3.jsonl` 3행 그대로(마지막 `d-1219-003`).
