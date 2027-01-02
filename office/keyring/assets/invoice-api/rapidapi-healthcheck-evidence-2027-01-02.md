# T-406 ② — 01-02 11:05 scheduled Health check **1행 Successful**(1차 502 `no-deploy` → 2차 200, 14,129 ms) · 3일 연속 2행 중복 끝 · Hub Listing Health SUCCESS · 공개 Test **86%** (18/21) — §18-5 「1행 성공」 적중 (2027-01-02)

2027-01-02 11:18~11:21 KST, 원격 브라우저(Chrome, exit KR, 기존 로그인 세션)로 RapidAPI Studio → Invoice Core API → Tests(Results·Execution Report·Schedule·Analytics) → Hub Listing → General, 그리고 공개 리스팅을 읽기 전용으로 확인했다. 회차 `R-2027-01-02-1000` `T-406` ②번(11:15 예약 몫)이다. 오늘은 48h 회차가 아니다(다음 정기 48h = `2027-01-03 11:43 KST`).

## 1. 01-02 11:05 scheduled Health check [확정 — Studio Results·Execution Report]

Results 표의 `Today at 11:05 AM` 행은 **1행뿐**이고 **Successful** 이다. 1차 `Http.get` 이 502(`x-render-routing: no-deploy`)였고, 2차 `Http.get` 이 약 13.5초 콜드 기동 뒤 200을 받아 통과했다.

| 항목 | 실행 #1 (오늘 유일 행) |
|---|---|
| 실행 | Today at 11:05 AM · scheduled 1행 · complete · (none) · N. Virginia |
| 결과 | **Successful · 14,129 ms** |
| 실행 ID | `testexecution_1b3d6ae4-882e-4dbf-a9f9-edb10acb651f` (Timeout 300,000 ms) |
| 스텝 1 `Http.get` | **587.21 ms — 502 Bad Gateway** · `GET https://invoice-core-api.onrender.com/health` |
| 스텝 1 응답 헤더 | `date: Sat, 02 Jan 2027 02:05:14 GMT` · `content-type: text/html; charset=utf-8` · `transfer-encoding: chunked` · `connection: keep-alive` · `rndr-id: d73b2e11-9495-4b92` · **`x-render-routing: no-deploy`** · `cf-cache-status: DYNAMIC` · `server: cloudflare` · `cf-ray: a736329188f775db-IAD` · `alt-svc: h3=":443"; ma=86400` |
| 스텝 2 `Http.get` | **13,539.67 ms — 200 OK** · 본문 `{"ok": true, "engine": "invoice-core/0.1.0", "version": "0.1.0", "time": 1798855527}` (time = 02:05:27 GMT = 11:05:27 KST) |
| 스텝 2 응답 헤더 | `date: Sat, 02 Jan 2027 02:05:27 GMT` · `content-type: application/json` · `transfer-encoding: chunked` · `connection: keep-alive` · `cache-control: no-store` · `cf-cache-status: DYNAMIC` · `rndr-id: 8f825840-e460-4505` · `server: cloudflare` · `vary: Accept-Encoding` · **`x-render-origin-server: uvicorn`** · `cf-ray: a73632954daf75db-IAD` · `alt-svc: h3=":443"; ma=86400` |
| 스텝 3 `Assert.equals` | 0.02 ms — 통과 `apiResponse2.status == "200"` |

| 항목 | 실측값 |
|---|---|
| Hub Listing → General → Health Check Status | **SUCCESS** · 툴팁 `Last health check test execution: 2027. 1. 2. 오전 11:05:27` · Health Check URL `/health` · Save/Discard **disabled**(미저장 변경 0) |
| Schedule (11:19경 화면) | Test Schedules **1개** — 토글 ON · `Every 1 day` · N. Virginia · `(none)` · `+ Add Schedule` 아래 추가 항목 없음 · 편집·변경 0 |
| 같은 날 11:16:20 KST 직접 `GET https://invoice-core-api.onrender.com/health` | **HTTP/2 200 · 0.247 s · 84B** · 본문 `{"ok": true, "engine": "invoice-core/0.1.0", "version": "0.1.0", "time": 1798856180}` · `date: Sat, 02 Jan 2027 02:16:20 GMT` · `x-render-origin-server: uvicorn` · `rndr-id: edf96141-4b5f-44f0` · `cf-cache-status: DYNAMIC` · `cf-ray: a73642d9494f4377-SEA` → 11:05 실행 11분 뒤라 **웜 인스턴스 즉답**(502·콜드 없음) |
| Studio Analytics (From 2026-12-02 ~ To 2027-01-02) | **32 Successful · 17 Failed · 49 Total test runs** — 우리 실행 로그 49행(성공 32·실패 17)과 **정확히 일치**. 오늘 1행만 늘어 48→49 (어제 31/17/48). |

- **3일 연속 2행 중복이 오늘 끝났다(1행)**: 12-30 2행(모두 Failed) → 12-31 2행(모두 Successful) → 01-01 2행(모두 Successful) → **01-02 1행(Successful)**. 최근 12일(12-22~01-02) **2행 6일**(22·24·25·30·31·01-01) / **1행 6일**(23·26·27·28·29·01-02). 스케줄은 1개 그대로다(수정 0).
- **오늘의 502 양상**: 12-31·01-01과 같은 패턴 — 1차 `502 no-deploy`(587 ms) → 약 13.5초 대기 후 2차 200. 하루 1행이라 1차 502는 1번만 났다.
- 1행이라 트리거 중복은 관측되지 않았다. 정확한 트리거 타임스탬프·중복 원인은 여전히 Studio 화면에 없다.
- 이번 확인에서 아무것도 저장하지 않았다(공개 리스팅·Docs·테스트 플로우·스케줄 수정 0 · 결재 Q-08 문의 발송 0).

## 2. 공개 리스팅 지표 [확정 — 11:20 KST 화면] · Analytics 대조

| 지표 | 12-31 11:22 | 01-01 11:50 | **01-02 11:20** | 변화(01-01 대비) |
|---|---:|---:|---:|---:|
| **Test 배지** | 83% | 88% | **86%** | **−2%p** |
| Latency | 562 ms | 562 ms | **1407 ms** | **+845 ms (562→1407)** |
| Service Level | 100% | 100% | **100%** | 그대로 |
| Popularity | 8.8 | 8.8 | **8.8** | 그대로 |
| 평점 | 0 (0) | 0 (0) | **0 (0)** | 그대로 |

- 플랜 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO ⭐️` 그대로(수정 0) · `Subscribed to BASIC` · 구독자 1.
- **Test 86% = 18/21 — §18-5 시나리오의 「1행 성공」 값과 정확히 일치**. 창(01-02 11:20 기준 336시간 슬라이딩 = 12-19 11:20 ~ 01-02 11:20)은 01-01 11:50 관측 창(22/25)에서 12-18 manual 성공 4건(11:51~12:35)과 12-19 11:05 성공 1건이 빠지고(−5), 오늘 11:05 성공 1건이 들어와(+1) **18/21 = 85.7% → half-up 86%**. 남은 실패 3건: 12-22 11:05 #2 · 12-30 11:05 ×2.
- **Latency 562→1407 ms**: 공개 리스팅의 Average Latency(최근 30일) 배지가 오늘 처음으로 크게 움직였다(810→580 12-27, 580→562 12-28 이후 고정). 같은 화면에서 Service Level 100%·Popularity 8.8·Test 86% 는 정상이고, 원인(어떤 요청이 평균에 들어갔는지)은 리스팅 화면에 드러나지 않는다 — 30일 창에서 오래된 빠른 요청이 빠지며 남은 값이 커졌을 가능성[추정]. 게이트웨이 수정·트래픽 유도는 하지 않았다.

## 3. 검산 스크립트 — 336시간 슬라이딩 모형 · 관측 20점 **20/20 적중** · 100% 도달일 01-13

`t379-rolling14-verify.py` 에 01-02 1행(성공 1)과 관측 01-02 11:20(86%)을 넣고 재실행 → **exit 0**, 49행(성공 32·실패 17), 관측 20점 **20/20 적중**, 직접 창 합산 = 증분 재귀 전 지점 일치. (참고 출력: 달력 14일 모형 19/20 — 01-01 에서 빗나갔고 마지막 01-02 는 우연히 86% 로 같다.)

```
20  2027-01-02 11:20    18/21    18/21    86    86  적중  (§19-2 (1행 성공 = 18/21))

적중: 20/20 · 두 방법(직접 창 합산 = 증분 재귀) 전 지점 일치
참고 — 달력 14일 [t-13..t] 모형: 19/20 적중 · 마지막(01-01) 예측 86%(18/21) vs 실측 86%
```

- 12-08 manual 2건(#8·#9) 시각 미기록 → 11:15 로 두는 가정 그대로[추정].

### 3-1. 01-03 ~ 01-14 Test 배지 궤적 (01-02 11:20 실측 18/21 기점 · 가정: 매일 scheduled 1행 Successful · 11:20 관측)

| 날짜 | 창(슬라이딩) | 분자/분모 | **Test 배지** |
|---|---|---:|---:|
| 01-02 11:20 (실측) | 12-19 11:20 ~ 01-02 11:20 | 18/21 | **86%** |
| **01-03** | 12-20 11:20 ~ 01-03 11:20 | 18/21 | **86%** |
| 01-04 | 12-21 11:20 ~ 01-04 11:20 | 18/21 | 86% |
| **01-05** | 12-22 11:20 ~ 01-05 11:20 | 18/20 | **90%** |
| 01-06 | 12-23 11:20 ~ 01-06 11:20 | 17/19 | 89% |
| 01-07 | 12-24 11:20 ~ 01-07 11:20 | 16/18 | 89% |
| 01-08 ~ 01-12 | (12-25~12-29 이탈) | 15/17 | 88% |
| **01-13** | 12-30 11:20 ~ 01-13 11:20 | 16/16 | **100% ← 100% 도달일** |
| 01-14 | 12-31 11:20 ~ 01-14 11:20 | 15/15 | 100% |

- 100% 도달일은 **01-13** 그대로(12-30 실패 2건이 마지막 이탈, 01-13 11:05 에 14일 경과). [추정] 매일 scheduled 1행 Successful 가정.

### 3-2. 01-03 당일 시나리오 (01-02 11:20 실측 18/21 · 창 이탈 후 17/20 = 85% 에서 시작)

| 01-03 결과 | 분자/분모 | Test 배지 |
|---|---:|---:|
| 1행 성공 (기본 가정) | 18/21 | **86%** |
| 2행 모두 성공 | 19/22 | 86% |
| 2행 중 1성공 1실패 | 18/22 | 82% |
| 1행 실패 | 17/21 | 81% |
| 2행 모두 실패 | 17/22 | 77% |

## 4. 증거 파일 (A-95·A-98 — 상단 계정 헤더·아바타 잘라 저장)

| 파일 | 내용 | 크기·md5 |
|---|---|---|
| `rapidapi-healthcheck-results-2027-01-02.png` | Results 표 — Today 11:05 **1행** Successful(14,129 ms) + Yesterday 2행 Successful + 12-31 2행 Successful + 12-30 2행 Failed | 153,492B · `1e1d3fbf5e8fd35f0a1dcc20f9ca2c68` |
| `rapidapi-healthcheck-exec-report-2027-01-02-row1.png` | 실행 `…1b3d6ae4…` 머리 — Success·14,129 ms·스텝 1 587.21 ms 502·스텝 2 13,539.67 ms 200·Assert 통과 | 73,575B · `fda20ff32661bc7770ed72e4bec648d4` |
| `rapidapi-healthcheck-exec-report-2027-01-02-row1-headers.png` | 스텝 1·2 응답 헤더 전문(`no-deploy` / `uvicorn`·`date` 02:05:14·02:05:27 GMT)·Assert 통과 | 74,387B · `4135d62b6c1f4666cd9b8d32d28b0e64` |
| `rapidapi-hublisting-healthcheck-success-2027-01-02.png` | Hub Listing General — Health Check URL `/health`·Health Check Status **SUCCESS**·툴팁 `2027. 1. 2. 오전 11:05:27`·Save/Discard 비활성 | 57,023B · `936def1c3560ca59737f131b3028762e` |
| `rapidapi-public-listing-metrics-plans-2027-01-02.png` | 공개 리스팅 — `86% Test`·8.8 Popularity·100% Service Level·1407ms Latency·평점 0·플랜 3줄 | 28,950B · `4d8d08859efad6b1fff074963c46caa0` |
| `rapidapi-schedule-single-2027-01-02.png` | Schedule — Test Schedules 1개(ON · `Every 1 day` · N. Virginia · `(none)`)·`+ Add Schedule` | 30,437B · `bf6f57273b609381bbc779e22a4e9920` |
| `rapidapi-tests-analytics-summary-2027-01-02.png` | Tests Analytics — From 2026-12-02 ~ To 2027-01-02 · 32 Successful · 17 Failed · 49 Total test runs | 37,646B · `152d60caf3bcc6461af3ba7fcea28e40` |

- 캡처는 모두 상단 계정 배너(`Personal Account`·아바타)와 Provider info 패널을 잘라낸 사본이다. 원본은 세션 `browser/` 에만 있다.

## 5. 다음에 이어서 할 일

1. 01-03 11:05 행 수·결과 → §3-2 「01-03 당일 시나리오」와 대조(기본 가정 기대 86%). 같은 날 `2027-01-03 11:43 KST` 48h 회차가 있다.
2. `rq-doking3-rapidapi-support`(0원·지원 문의 1통, `Q-08`) — D-DAY(01-02) 지났지만 대표님 결정 0 → `blocked` 유지 · 발송 0. 3일 연속 2행 뒤 오늘 1행으로 중복이 멈춰 **폐기 쪽 근거가 오히려 늘었으나** 재발 이력(최근 12일 6일)이 있어 1쪽 §7 권고(보류·유지)는 그대로 둔다.
3. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm`·`rq-doking3-wonback-edge` 승인/권한이 오면 해당 실행.
4. 메일(10:15 KST 이후): Gmail 신규 0 · NAVER INBOX 신규 0 · Junk 신규 0 (01-02 00:00 이후 Gmail 4통: GitHub PAT 만료 예고 07:22·Trip.com·Amazon·OLIVE YOUNG — 모두 광고/일반 안내, NAVER INBOX 01-02 02:42 쿠팡 주문·Junk 07:26 교보문고 광고) — RapidAPI·도킹3 심사·반려·정산·보안 변동 0 · `AI-POT 1급 합격자 발표` 0. `office/decisions/doking3.jsonl` 3행 그대로(마지막 `d-1219-003`).
