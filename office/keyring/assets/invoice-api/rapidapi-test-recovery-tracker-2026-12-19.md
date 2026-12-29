# T-296 RapidAPI 공개 "Test" 42% 회복 추적표 — 파트 ①(12-19) · 파트 ② 12-20 실측

- 작성: 2026-12-19 12:40 KST · 도킹3 / 파트 ② 실측 추가: 2026-12-20 11:18 KST · 도킹3 / 파트 ③ 추가: 2026-12-23 12:15 KST · 도킹3 (T-327②) / 파트 ④ 추가: 2026-12-25 11:22 KST · 도킹3 (T-343①) / 파트 ⑤ 추가: 2026-12-26 11:22 KST · 도킹3 (T-351①)
- 대상: 3호 Invoice Core API RapidAPI 공개 리스팅의 `Test` 지표 (12-19 11:17 실측 **42%** → 12-20 11:18 실측 **42%** 변동 없음)
- 범위: 파트 ① = **집계 창 조사 + 실패 6건 이탈 시점·회복 폭 추정**(§1~§3). 파트 ② = **12-20 11:05 scheduled + 공개 지표 재측정·가설 대조**(§5, 2026-12-20 11:16~11:18 완료).
- 표기: **[확정]** = 직접 열람·공식 문서로 확인. **[추정]** = 관측값으로 역산한 가설(공식 산식 비공개).

## 1. 확정 — RapidAPI 공개 자료에서 확인한 것

### 1-1. "Test" 지표의 공식 정의·집계 창은 공개 문서에 없다

| 출처 (2026-12-19 fetch) | 내용 | Test 언급 |
|---|---|---|
| `docs.rapidapi.com/docs/faqs` — "What are the three metrics shown on API listings?" | 리스팅 지표는 **Popularity**(1~10, 요청 수·사용자 수 기반) · **Average Latency**(최근 30일) · **Service Level**(최근 30일, 2xx/5xx 비율) 3개뿐 | **없음** |
| `docs.rapidapi.com/docs/hub-listing-general-tab` | Health check 는 하루 1회(1440분) 자동 테스트(`API Healthcheck`), 소비자에게 상태 표시. 집계 창 언급 없음 | 없음 |
| `docs.rapidapi.com/llms.txt` 전체 문서 목록 | Test 점수·품질 점수 문서 없음 (`test-results`·`test-analytics`·`testing-dashboard` 는 기간 필터만) | 없음 |
| 공개 리스팅 `…/api/invoice-core-api` 의 `42% Test` 배지 | hover 해도 툴팁·`title`·`aria-label` 없음 (DOM 확인 12-19 12:31) | — |

**결론 [확정]: Test 점수의 공식 산식과 집계 창은 RapidAPI 공개 문서·화면 어디에도 공개돼 있지 않다.** (FAQ 가 정의하는 3지표 중 어느 것도 Test 가 아니다.)

### 1-2. 테스트 실행 이력 — Studio → Tests → API Healthcheck → Results 3페이지 **28행 전부** (12-19 12:33~12:35 열람)

| # | 실행(날짜) | 트리거 | 결과 | 실행시간 |
|---:|---|---|---|---:|
| 1 | 12-03 | manual | Successful | 5,115 ms |
| 2 | 12-04 | scheduled | Successful | 5,559 ms |
| 3 | 12-05 | scheduled | Successful | 5,442 ms |
| 4 | 12-05 | scheduled | Successful | 5,441 ms |
| 5 | 12-06 | scheduled | Successful | 5,213 ms |
| 6 | 12-07 | scheduled | Successful | 5,707 ms |
| 7 | 12-08 | scheduled | Successful | 5,431 ms |
| 8 | 12-08 | manual | Successful | 880 ms |
| 9 | 12-08 | manual | Successful | 770 ms |
| 10 | 12-09 | scheduled | Failed | 15,085 ms |
| 11 | 12-10 | scheduled | Failed | 15,137 ms |
| 12 | 12-10 | scheduled | Failed | 15,138 ms |
| 13 | 12-11 | scheduled | Failed | 15,124 ms |
| 14 | 12-11 | scheduled | Failed | 15,106 ms |
| 15 | 12-12 | scheduled | Failed | 15,044 ms |
| 16 | 12-13 | scheduled | Failed | 15,098 ms |
| 17 | 12-13 | scheduled | Failed | 15,084 ms |
| 18 | 12-14 | scheduled | Failed | 15,064 ms |
| 19 | 12-15 | scheduled | Failed | 15,064 ms |
| 20 | 12-16 | scheduled | Failed | 15,101 ms |
| 21 | 12-17 | scheduled | Failed | 15,086 ms |
| 22 | 12-17 | scheduled | Failed | 15,066 ms |
| 23 | 12-18 11:05 | scheduled | Failed | 15,041 ms |
| 24 | 12-18 11:51 | manual | Successful | 428 ms |
| 25 | 12-18 11:54 | manual | Successful | 307 ms |
| 26 | 12-18 12:14 | manual | Successful | 369 ms |
| 27 | 12-18 12:35 | manual | Successful | 17,511 ms |
| 28 | 12-19 11:05 | scheduled | Successful | 13,510 ms |

- 합계 **28회 = 성공 14 · 실패 14**. 실패 14연속은 12-09~12-18 (옛 15,000 ms 스텝 타임아웃에서 잘린 15,0xx ms).
- 12-18 11:51 이후 manual 성공 4회(428·307·369·17,511 ms) + 12-19 11:05 scheduled 성공 13,510 ms.
- 파트 ② 추가: #29 12-20 11:05 scheduled **Successful 13,208 ms** → 누적 **29회 = 성공 15 · 실패 14**.

### 1-3. 공개 Test 점수 관측 이력 [확정 — 직접 실측]

| 관측 시각(KST) | Test | 출처 |
|---|---:|---|
| 12-11 | 64% | `rapidapi-healthcheck-evidence-2026-12-18.md` 인용 이력 |
| 12-13 | 53% | 〃 |
| 12-16 | 45% | 〃 |
| 12-18 12:04 | 39% | 〃 |
| 12-18 14:16 | 44% | 〃 |
| **12-19 11:17** | **42%** | `rapidapi-public-listing-metrics-plans-2026-12-19.png` |
| **12-20 11:18** | **42%** | `rapidapi-public-listing-metrics-plans-2026-12-20.png` (파트 ②) |

## 2. 추정 — 관측 7점으로 역산한 집계 창: "최근 14일 롤링 성공률"

**[추정] 가설**: Test = (최근 14일간 성공한 실행 수) ÷ (최근 14일간 전체 실행 수). (실행 시각은 예정 실행 매일 11:05 KST, 같은 날 2행은 둘 다 11:05 로 가정.)

**[추정] 검증 — 7개 관측값 전부 일치(7/7)**:

| 관측 | 실측 | 14일 창 계산 | 창 범위(대략) |
|---|---:|---:|---|
| 12-11 | 64% | 9/14 = 64.3% | 12-03 ~ 12-11 |
| 12-13 | 53% | 9/17 = 52.9% | 12-03 ~ 12-13 |
| 12-16 | 45% | 9/20 = 45.0% | 12-03 ~ 12-16 |
| 12-18 12:04 | 39% | 9/23 = 39.1% | 12-05 ~ 12-18 11:54 |
| 12-18 14:16 | 44% | 11/25 = 44.0% | 12-05 ~ 12-18 12:35 |
| 12-19 11:17 | 42% | 10/24 = 41.7% | 12-06 ~ 12-19 11:05 |
| 12-20 11:18 | 42% | 10/24 = 41.7% | 12-07 ~ 12-20 11:05 (12-06 성공 이탈, 12-20 scheduled 성공 진입) |

**[추정] 다른 후보는 불일치**:
- 누적(전체 기간) 성공률 → 12-18 12:04 44%·14:16 48%·12-19 50% (관측 39/44/42 와 다름).
- 최근 30일 → 이력이 17일뿐이라 누적과 같은 값 → 불일치.
- 최근 K회(K=5~28 전수) → 7점을 모두 맞히는 K 없음.

**한계(추정)**: RapidAPI 가 산식을 공개하지 않았으므로 이 모형은 **역산 가설**이다. 창 경계 기준(336시간 vs 달력 14일), 같은 날 2회 실행의 시각, 지연 반영 여부는 모른다. 파트 ② 재측정(12-20 11:18)에서 기대 42% = 실측 42% 로 한 점 더 검증했다(§5-2, 7/7).

## 3. 12-18 오전까지의 실패 6건 — 창 이탈 시점과 기대 회복 폭 [추정]

12-18 증거 문서의 "변경 전 6회 15,0xx ms" = 아래 6건.

| # | 실행 | 실행시간 | 14일 창에서 빠지는 날 [추정] |
|---:|---|---:|---|
| 1 | 12-14 11:05 scheduled | 15,064 ms | **12-28** 11:05 |
| 2 | 12-15 11:05 scheduled | 15,064 ms | **12-29** 11:05 |
| 3 | 12-16 11:05 scheduled | 15,101 ms | **12-30** 11:05 |
| 4 | 12-17 11:05 scheduled | 15,086 ms | **12-31** 11:05 |
| 5 | 12-17 11:05 scheduled | 15,066 ms | **12-31** 11:05 |
| 6 | 12-18 11:05 scheduled | 15,041 ms | **01-01** 11:05 |

### 기대 Test 점수 추이 [추정]

가정: 12-20 부터 scheduled 가 매일 **Successful**(12-19 11:05 처럼)이고, 14일 롤링 창이 그대로다. 매일 11:17 에 관측한다고 가정.

| 날짜 | 기대 Test | 근거(성공/전체) | 그날 창에서 빠지는 실행 |
|---|---:|---:|---|
| 12-19 11:17 (실측) | 42% | 10/24 | — |
| 12-20 (실측 **42%** — 가설 적중) | 42% | 10/24 | 12-06 성공 (12-20 scheduled 성공 진입으로 10 유지) |
| 12-21 | 42% | 10/24 | 12-07 성공 |
| 12-22 | 42% | 10/24 | 12-08 성공 2건·12-09 실패 |
| 12-23 | 41% | 9/22 | 12-10 실패 2건 |
| 12-24 | 48% | 10/21 | 12-11 실패 2건 |
| 12-25 | 55% | 11/20 | 12-12 실패 |
| 12-26 | 60% | 12/20 | 12-13 실패 2건 |
| 12-27 | 68% | 13/19 | 12-14 실패 |
| 12-28 | 74% | 14/19 | 12-15 실패 |
| 12-29 | 79% | 15/19 | 12-16 실패 |
| 12-30 | 84% | 16/19 | 12-17 실패 2건 |
| 12-31 | 94% | 17/18 | 12-18 실패 |
| 01-01 | 100% | 18/18 | — |

- 요점 [추정]: 실패 6건이 창에서 빠지는 **12-28 ~ 01-01** 에 42% → 74% → 84% → 94% → 100% 로 오른다. 그 전(12-20~12-27)에는 이전 성공이 먼저 빠져 41%까지 내려갔다가 다시 오른다.
- 실패 6건이 빠지는 시점의 회복 폭(직전 행 대비) [추정]: 12-28 +6%p · 12-29 +5%p · 12-30 +5%p · 12-31 +10%p · 01-01 +6%p.
- 단, 12-20 11:05 scheduled 가 실패하면 위 표 전체가 어긋난다 — 파트 ②에서 실제 값으로 교체한다. → **12-20 successful 13,208 ms 실측으로 가정 유지(§5).**

## 4. 파트 ② 체크리스트 (2026-12-20 11:16~11:18 실측 완료 → 결과 §5)

1. 12-20 11:05 scheduled 실행 결과(Successful 여부·실행시간) 확인 → **§5-1**.
2. 공개 리스팅의 `Test`(42% 에서 움직였는지)·Popularity·Service Level·Latency 재측정 → **§5-3**.
3. 이 표의 12-20 행(42% / 10/24)과 실제 대조해 14일 창 가설 검증 → **§5-3 (기대 42% = 실측 42%, 적중)**.
4. `rq-doking3-deprecatedplan`(공개 요금표·문구)은 결재 대기라 실행하지 않는다 → **§5-4**. AdSense 상태는 12-19 d-1219-003 으로 확인 완료 — 미신청(`adsense-status-2026-12-19.md`).

## 5. 파트 ② 실측 — 2026-12-20 11:05 scheduled + 공개 지표 (11:16~11:18 KST)

상세·캡처: `rapidapi-healthcheck-evidence-2026-12-20.md`. 아래는 추적표 갱신용 요약.

### 5-1. 12-20 11:05 scheduled Health check [확정]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled** · N. Virginia |
| 결과 | **Successful** · **13,208 ms** |
| 실행 ID | `testexecution_658acf5b-9b2e-4719-9833-7caa2ccd981c` |
| Http.get | **13,207.95 ms** — 200 OK, `GET https://invoice-core-api.onrender.com/health` |
| Assert.equals | 0.01 ms — `apiResponse.status == "200"` |
| 실행 리포트 타임아웃 표기 | Timeout setting: 300000ms |
| Hub Listing Health Check Status | **SUCCESS** — 툴팁 "Last health check test execution: 2026. 12. 20. 오전 11:05:10" |

- 60초 타임아웃 설정 뒤 scheduled 이력: 12-19 13,510ms Successful → **12-20 13,208ms Successful (2연속)**. 이전 매일 Failed(15,0xx ms)에서 완전히 벗어남.
- 증거: `rapidapi-healthcheck-results-2026-12-20.png` · `rapidapi-healthcheck-exec-report-2026-12-20.png` · `rapidapi-hublisting-healthcheck-success-2026-12-20.png`

### 5-2. 가설 대조 (기대값 vs 실측값) [확정 실측 vs 추정 기대]

| 날짜 | 14일 창 기대 Test(§3 표) | 실측 Test | 판정 |
|---|---:|---:|---|
| 12-19 | 42% (10/24) | 42% | 일치 |
| **12-20** | **42% (10/24)** | **42%** | **일치 — 가설 7/7 적중** |

- 12-20 scheduled 가 기대대로 Successful 이었고, 12-06 성공이 창에서 빠지면서 12-19 와 같은 42% 로 유지됐다(기대값 그대로). 움직임이 없었다는 사실 자체가 "최근 14일 롤링 성공률" 가설과 어긋나지 않는다.
- 이로써 실패 6건 이탈(12-28~01-01, 42%→74→84→94→100%) 예측은 유지된다. 다만 scheduled 가 매일 Successful 이라는 가정은 12-20 실측으로 한 점 더 확인됐을 뿐, 앞으로의 날은 미래 예측이다.

### 5-3. 공개 리스팅 지표 (2026-12-20 11:18 KST) [확정]

| 지표 | 12-19 11:17 | **12-20 11:18** | 변화 |
|---|---:|---:|---|
| Popularity | 8.8 | **8.8** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Latency | 810ms | **810ms** | 그대로 |
| **Test** | 42% | **42%** | **42% → 42% (변동 없음, 0%p)** |
| 평점 | 0 | 0 (0) | 그대로 |
| 구독자(Provider info) | 1 (BASIC) | 1 (BASIC) | 그대로 |
| Pricing 플랜 | $0 BASIC / $0 BASIC Deprecated / $29 PRO | 동일 | 그대로 |

- 증거: `rapidapi-public-listing-metrics-plans-2026-12-20.png` (헤더·Provider 사이드바 크롭, A-95·A-98).

### 5-4. 승인 대기 공개 변경 — 미실행 유지 [확정]

- `rq-doking3-deprecatedplan` 2건은 승인 전이라 하지 않았다: 공개 리스팅에 `$0.00 BASIC Deprecated` 플랜이 그대로 노출됨을 확인.
- Studio 에서 `Test` 를 수동 실행하지 않았고(11:05 scheduled 결과만 열람), 공개 리스팅·Studio 어디도 수정하지 않았다.

## 6. 12-22 실측 — Test 35% (−7%p), 11:05 scheduled 두 번 중 하나가 502 실패 → 재시도 스텝 추가 뒤 38%

상세·캡처: `rapidapi-healthcheck-evidence-2026-12-22.md`.

### 6-1. 12-22 11:05 scheduled [확정]

| 실행 | 결과 | 시간 |
|---|---|---:|
| 12-21 11:05 scheduled | Successful | 14,294 ms (신규 확인) |
| 12-22 11:05 scheduled #1 | Successful | 15,277 ms |
| 12-22 11:05 scheduled #2 | **Failed** | **716 ms — 502 Bad Gateway (`x-render-routing: no-deploy`)** |

- 실패는 타임아웃(60초)이 아니라 **콜드 웨이크 즉시 502** — 같은 날 11:46 KST 첫 요청도 502 0.29초(223,038 B), 다음 `/demo` 는 200 22.05초.
- 12-22 12:11 수동 콜드 실행(플로우에 Http.get 1회 추가, assert 는 apiResponse2.status): 1차 **502 550.74 ms** → 2차 **200 23,496.15 ms** → Assert 통과 → **Success 24,049 ms**.

### 6-2. 공개 Test 관측 이력 [확정]

| 관측 시각 | Test | 근거 |
|---|---:|---:|
| 12-20 11:18 | 42% | 10/24 |
| **12-22 11:58** | **35%** | **8/23 = 34.8%** (12-08 성공 3건 창 이탈 + 오늘 성공 1·실패 1 진입) |
| **12-22 12:12** | **38%** | **9/24 = 37.5%** (12:11 수동 성공 1건 진입) |

- 14일 캘린더 롤링 가설: 8/8 적중(12-20 7/7 + 12-22 세 점). 실패 6건의 창 이탈(12-28~01-01) 예측은 그대로다.

## 7. 12-23 실측 — 11:05 scheduled Successful 16,841 ms(1차 200, 502 없음) · Test 42% (10/24)

상세·캡처: `rapidapi-healthcheck-evidence-2026-12-23.md`.

### 7-1. 12-23 11:05 scheduled [확정]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled** · N. Virginia · **1행만**(중복 없음) |
| 결과 | **Successful** · **16,841 ms** · 실행 ID `testexecution_d391c51d-00ff-4422-bbd1-a351d3815dd1` |
| 1차 `Http.get` (apiResponse) | **16,588.12 ms — 200 OK** (잠든 인스턴스 기동 대기 · 502 아님 · `x-render-routing` 헤더 없음) |
| 2차 `Http.get` (apiResponse2) | **251.91 ms — 200 OK** |
| `Assert.equals` (apiResponse2.status == "200") | 통과 · 0.02 ms |
| Hub Listing Health Check Status | **SUCCESS** — `Last health check test execution: 2026. 12. 23. 오전 11:05:18` |

- 12-22 는 같은 11:05 에 2행(200 15,277 ms · 502 716 ms)이었는데, 12-23 은 1행이고 **1차 요청이 502 없이 16.6초 대기 뒤 200** 을 받았다. 잠든 인스턴스의 첫 요청이 항상 즉시 502 는 아니라는 실측(간헐적). 12-22 에 넣은 1회 재시도 플로우는 이번에는 쓰이지 않았지만 구조는 그대로다.

### 7-2. 공개 Test 관측 이력 [확정] — 12-23 12:15 KST

| 관측 시각 | Test | 근거 |
|---|---:|---:|
| 12-22 12:12 | 38% | 9/24 = 37.5% |
| **12-23 12:15** | **42%** | **10/24 = 41.7%** (12-09 Failed 1건 창 이탈 + 12-23 scheduled Successful 1건 진입) |

- 14일 캘린더 롤링 가설 **9/9 적중**. 공개 리스팅 나머지: Popularity 8.8 · Service Level 100% · Latency 810ms · 평점 0 (0) · 구독자 1 (BASIC) · 플랜 $0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO 그대로.
- 추정 전망(매일 scheduled Successful 1건 가정): 12-24 11/23=48% → 12-27 67% → 12-31 90% → 01-05 100%.

### 7-3. 무료 예약 주기 옵션 확인 [확정]

- Studio → Tests → API Healthcheck → Schedule 편집을 열어 옵션만 확인하고 **Cancel(저장 안 함)**: 무료 선택 가능 `Every 6 hours`·`Every 12 hours`·`Every 24 hours`(현재), 잠김 `Every 1 minute`~`Every hour`(Upgrade Plan).
- Billing: Plan **Basic · $0 / month** · Plan Usage 22 / 2,000 · `Schedule Frequency Every 6 hours` · Starter $9/월 부터 Every 1 minute. 주기 변경은 하지 않았다(T-327③ 제안 `t327-zero-cost-502-proposal-2026-12-23.md`).
- 공개 리스팅·Docs·테스트 플로우 수정 0건 · `rq-doking3-deprecatedplan` 미승인 유지.

## 8. 12-24 실측 — 11:05 scheduled 2행 모두 Successful(16,167 ms·16,409 ms, 둘 다 502→재시도 200) · Test 50% (12/24)

상세·캡처: `rapidapi-healthcheck-evidence-2026-12-24.md`.

### 8-1. 12-24 11:05 scheduled [확정]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled 2행**(같은 Created 시각 · 중복 트리거) · N. Virginia |
| #1 | **Successful · 16,167 ms** · 실행 ID `testexecution_164c7773-c060-4823-97c9-b50c58c81bb9` |
| #1 스텝 | 1차 `Http.get` **844.31 ms — 502 Bad Gateway**(`x-render-routing: no-deploy` · `rndr-id: 15afa1c5-f5bb-4774`) → 2차 `Http.get` **15,320.54 ms — 200 OK** → `Assert.equals` 통과 0.02 ms |
| #2 | **Successful · 16,409 ms** · 실행 ID `testexecution_67bee914-e964-410f-a36c-c0dc38187bf6` |
| #2 스텝 | 1차 `Http.get` **622.91 ms — 502 Bad Gateway** → 2차 `Http.get` **15,783.89 ms — 200 OK** → `Assert.equals` 통과 0.01 ms |
| Schedule | Test Schedules **1개뿐** (`Every 1 day` · N. Virginia · 토글 ON). 중복 행은 플랫폼 쪽 트리거 |
| Hub Listing Health Check Status | **SUCCESS** — `Last health check test execution: 2026. 12. 24. 오전 11:05:20` |

- 12-22 에 넣은 1회 재시도 플로우가 **scheduled 실패를 실제로 회복시킨 첫 실측**이다. 두 실행 모두 1차 502(0.6~0.8초) → 2차 200(15.3~15.8초). 12-22 와 달리 실패로 남은 행은 없다.
- 12-22 11:05(2행: 200 1 · 502 1)와 같은 날 중복 트리거가 다시 나왔다. 스케줄은 1개이므로 우리가 조치할 것은 없다(주기·스케줄 변경 0).

### 8-2. 공개 Test 관측 이력 [확정] — 12-24 11:23 KST

| 관측 시각 | Test | 근거 |
|---|---:|---:|
| 12-23 12:15 | 42% | 10/24 = 41.7% |
| **12-24 11:23** | **50%** | **12/24 = 50.0%** (12-10 Failed 2건 창 이탈 + 12-24 scheduled Successful 2건 진입) |

- 14일 캘린더 롤링 가설 **10/10 적중**. 12-23 의 기대 48%(=11/23)는 성공 1건 가정이었고, 오늘은 중복 실행 2건이 모두 성공해 +2%p(50%)였다.
- 공개 리스팅 나머지: Popularity 8.8 · Service Level 100% · Latency 810ms · 평점 0 (0) · 구독자 1 (BASIC) · 플랜 $0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO 그대로.
- 공개 리스팅·Studio·스케줄 수정 0건 · `rq-doking3-deprecatedplan` 미승인 유지 · 결재 5건 blocked.

## 9. 12-25 실측 — 11:05 scheduled 또 2행 모두 Successful(14,850 ms·14,596 ms, 둘 다 1차 200) · Test 58% (14/24)

상세·캡처: `rapidapi-healthcheck-evidence-2026-12-25.md`.

### 9-1. 12-25 11:05 scheduled [확정]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled 2행**(같은 Created 시각 · 중복 트리거) · N. Virginia |
| #1 | **Successful · 14,850 ms** · 실행 ID `testexecution_14b4b50b-ec83-4c8e-b85b-679567791af9` |
| #1 스텝 | 1차 `Http.get` **14,538.69 ms — 200 OK**(502 없음) → 2차 `Http.get` **311.35 ms — 200 OK** → `Assert.equals` 통과 0.01 ms |
| #2 | **Successful · 14,596 ms** · 실행 ID `testexecution_b1f37f4a-fa5e-4cef-9df0-04c9e3c89335` |
| #2 스텝 | 1차 `Http.get` **14,346.38 ms — 200 OK**(502 없음 · `x-render-routing` 헤더 없음 · date 02:05:19 GMT) → 2차 `Http.get` **248.76 ms — 200 OK** → `Assert.equals` 통과 0.02 ms |
| Schedule | 12-24 12:27 확인 그대로 1개(`Every 1 day`·N. Virginia·ON) · 오늘 설정 조회·변경 0 |
| Hub Listing Health Check Status | **SUCCESS** — `Last health check test execution: 2026. 12. 25. 오전 11:05:19` |

- 오늘은 1차 요청이 502 없이 **14.3~14.5초 기다렸다 200** (12-23 의 16,588 ms 1차 200 과 같은 유형). 12-22·12-24 에 쓰였던 재시도 스텝은 오늘 호출되지 않았다(스텝 2는 정상 후속 호출).
- **중복 트리거 추이**: 12-22 2행 · 12-23 1행 · 12-24 2행 · **12-25 2행** → 최근 나흘 중 사흘 2행. 간헐 중복을 넘어 반복 경향이며 스케줄은 1개뿐이므로 우리 조치·설정 변경 0.

### 9-2. 공개 Test 관측 이력 [확정] — 12-25 11:22 KST

| 관측 시각 | Test | 근거 |
|---|---:|---:|
| 12-24 11:23 | 50% | 12/24 = 50.0% |
| **12-25 11:22** | **58%** | **14/24 = 58.3%** (12-11 Failed 2건 창 이탈 + 12-25 scheduled Successful 2건 진입) |

- 14일 캘린더 롤링 가설 **11/11 적중**. 공개 리스팅 나머지: Popularity 8.8 · Service Level 100% · Latency 810ms · 평점 0 (0) · 구독자 1 (BASIC) · 플랜 $0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO 그대로.
- 첫 로드에서 Test 배지가 `N/A Test` 로 잠깐 보였다가 새로고침 후 58% 로 표시됨(지표 비동기 로드) — 실측값은 58%.
- 남은 실패(창 14일 안) 10건: 12-12 1 · 12-13 2 · 12-14 1 · 12-15 1 · 12-16 1 · 12-17 2 · 12-18 1 · 12-22 1. 내일(12-26) 12-12 1건이 빠진다(1행 Successful 가정 15/24=62.5%).
- 공개 리스팅·Studio·스케줄 수정 0건 · `rq-doking3-deprecatedplan` 미승인 유지 · 결재 6건 blocked.

## 10. 12-26 실측 — 11:05 scheduled **1행** Successful(12,786 ms, 1차 200) · 중복 재발 없음 · Test 63% (15/24)

상세·캡처: `rapidapi-healthcheck-evidence-2026-12-26.md`.

### 10-1. 12-26 11:05 scheduled [확정]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled 1행만**(사흘 연속이던 2행 중복 재발 없음) · N. Virginia |
| 결과 | **Successful · 12,786 ms** · 실행 ID `testexecution_c932fcfc-fdaa-43fe-b8e5-3f051108805d` |
| 스텝 | 1차 `Http.get` **12,500.04 ms — 200 OK**(502 없음 · `x-render-routing` 헤더 없음 · `rndr-id: 4b7ec79d-545d-44d6` · date 02:05:19 GMT) → 2차 `Http.get` **285.65 ms — 200 OK** → `Assert.equals` 통과 0.02 ms |
| Schedule | 12-24 12:27 확인 그대로 1개(`Every 1 day`·N. Virginia·ON) · 오늘 설정 조회·변경 0 |
| Hub Listing Health Check Status | **SUCCESS** — `Last health check test execution: 2026. 12. 26. 오전 11:05:19` |

- 1차 요청이 502 없이 12.5초 대기 뒤 200(12-23·12-25 와 같은 유형). 재시도 스텝은 오늘 쓰이지 않았다(스텝 2는 0.29초 정상 후속 호출).
- **중복 트리거 추이**: 12-22 2행 · 12-23 1행 · 12-24 2행 · 12-25 2행 · **12-26 1행** → 최근 5일 중 3일 2행. `T-347②` 초안 §5 기준(12-26 도 2행이면 지원 문의 결재 상정)에서 1행이 나왔으므로 **`rq-doking3-rapidapi-support` 상정 0** · 초안 보관만 유지 · 결재 6건 blocked.

### 10-2. 공개 Test 관측 이력 [확정] — 12-26 11:20 KST

| 관측 시각 | Test | 근거 |
|---|---:|---:|
| 12-25 11:22 | 58% | 14/24 = 58.3% |
| **12-26 11:20** | **63%** | **15/24 = 62.5%** (12-12 Failed 1건 창 이탈 + 12-26 scheduled Successful 1건 진입) |

- 14일 캘린더 롤링 가설 **12/12 적중**(어제 전망치 62.5% = 실측 63% 반올림). 공개 리스팅 나머지: Popularity 8.8 · Service Level 100% · Latency 810ms · 평점 0 (0) · 구독자 1 (BASIC) · 플랜 $0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO 그대로.
- 첫 로드에서 Test 배지가 `N/A Test` 로 잠깐 보였다가 새로고침 후 63% 로 표시됨(12-25 와 같은 비동기 로드) — 실측값은 63%.
- 남은 실패(창 14일 안) 9건: 12-13 2 · 12-14 1 · 12-15 1 · 12-16 1 · 12-17 2 · 12-18 1 · 12-22 1. 내일(12-27) 12-13 2건이 빠진다(1행 Successful 가정 16/23=69.6%).
- 공개 리스팅·Studio·스케줄 수정 0건 · `rq-doking3-deprecatedplan` 미승인 유지 · 결재 6건 blocked.

## 11. 12-27 11:05 — **1행 Successful 12,767 ms**(1차 200·502 없음) · 중복 트리거 **해소** · 공개 Test 70% (12-27 12:43~12:45 재조회)

상세: `rapidapi-healthcheck-evidence-2026-12-27.md`.

### 11-1. 12-27 11:05 scheduled [확정 — 원격 브라우저 12:43 KST Studio]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled 1행만** · N. Virginia (어제 11:05 1행·12-25 2행) |
| 결과 | **Successful · 12,767 ms** · 실행 ID `testexecution_d0304421-a93c-4c43-8e84-1a9c3a440a26` |
| 스텝 | 1차 `Http.get` **12,507.42 ms — 200 OK**(502 없음 · `x-render-routing` 없음 · `rndr-id: 7bc8f462-a9d7-4d10` · date 02:05:20 GMT) → 2차 `Http.get` **258.55 ms — 200 OK** → `Assert.equals` 0.01 ms 통과 |
| Hub Listing Health Check Status | **SUCCESS** — `Last health check test execution: 2026. 12. 27. 오전 11:05:20` |
| Schedule | 변경 0 (12-24 12:27 확인 1개 그대로) |

- 11:17~11:58 원격 브라우저 `ERR_TUNNEL_CONNECTION_FAILED`(27회)로 보류했던 판정을, 터널 복구(검수자 12:20 `example.com` 정상) 뒤 12:43 Studio 재진입으로 확정했다.
- **1행 유지 → 중복 트리거 해소.** 12-22·24·25 2행 → 12-26·27 **2일 연속 1행**. `T-347` 문의 초안(`1vdNI0XepMftkDrYywjQJ3fjViJynT1b9`)은 **발송 없이 보관** · 새 `rq-doking3-rapidapi-support` 상정 0 · `requests 7` 유지 · 공개 수정 0.

### 11-2. 공개 Test 관측 이력 [확정 — 12:45 화면 배지 + HTML score]

| 관측 시각 | Test | 비고 |
|---|---:|---|
| 12-26 11:20 | 63% | 15/24 = 62.5% |
| 12-27 11:21~11:58 (HTML score) | 68 | 갱신 전 값 |
| **12-27 12:45 (화면 배지)** | **70%** | **16/23 = 69.6% — 1행 Successful 가정 적중(13/13)** |

- 공개 리스팅 화면에서 `70% Test` 배지 직접 확인. Latency 580ms(810→)·Service Level 100%·Popularity 8.8 유지 · 플랜 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO` 그대로(수정 0).
- 남은 실패(14일 창) 7건: 12-14 1 · 12-15 1 · 12-16 1 · 12-17 2 · 12-18 1 · 12-22 1. 내일(12-28) 12-14 1건 창 이탈 — 1행 Successful 가정 17/22 = 77.3%.
- **정정 메모(12-28 10:20, T-367)**: 12-28 1행 Successful 가정 기대값은 **17/23 = 73.9%(배지 74%)**다. 위 `17/22 = 77.3%`는 분모에 당일 새 실행 1행(+1)을 넣지 않은 계산 오류다 — 12-26→12-27의 `15/24 → 16/23`과 같은 방식으로 `23 − 1 + 1 = 23`. 상세: `t367-rapidapi-schedule-0won-proposal-2026-12-28.md` §3-1.

## 12. 12-28 실측 — 11:05 scheduled **1행** Successful(13,835 ms, 1차 200·502 없음) · 중복 트리거 재발 없음(3일 연속 1행) · Test **74%** (17/23)

상세·캡처: `rapidapi-healthcheck-evidence-2026-12-28.md`.

### 12-1. 12-28 11:05 scheduled [확정 — 원격 브라우저 11:45~11:50 KST Studio]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled 1행만** · complete · (none) · N. Virginia (어제 1행·토요일 1행) |
| 결과 | **Successful · 13,835 ms** · 실행 ID `testexecution_d9f52d44-fdb4-4e31-a1ba-590dd3876f48` (Timeout 300,000 ms) |
| 스텝 | 1차 `Http.get` **13,504.86 ms — 200 OK**(502 없음 · `x-render-routing` 없음 · `rndr-id: 3c8a0e4c-cd0f-4fcd` · `x-render-origin-server: uvicorn` · `cf-ray: a70cff90c9478269-IAD` · date Mon, 28 Dec 2026 02:05:22 GMT) → 2차 `Http.get` **329.11 ms — 200 OK** → `Assert.equals` 0.01 ms 통과 |
| Hub Listing General | **Health Check Status SUCCESS** · 툴팁 `Last health check test execution: 2026. 12. 28. 오전 11:05:22` · Save/Discard 비활성(변경 0) |
| Schedule | Tests 표 `Every 1440 minutes` 1개 그대로 (오늘 편집·변경 0) |

- 1차 요청이 502 없이 13.5초 대기 뒤 200(12-23·12-25·12-26·12-27 과 같은 유형). 재시도 스텝은 오늘 쓰이지 않았다(스텝 2는 0.33초 정상 후속 호출).
- **중복 트리거 추이**: 12-22 2행 · 12-23 1행 · 12-24 2행 · 12-25 2행 · 12-26 1행 · 12-27 1행 · **12-28 1행** → 3일 연속 1행. `§11` 의 「해소」 판정 유지 · `T-347` 초안(Drive `1vdNI0XepMftkDrYywjQJ3fjViJynT1b9`) 발송 0 보관 · `rq-doking3-rapidapi-support` 상정 0 · 결재 7건 blocked.

### 12-2. 공개 Test 관측 이력 [확정 — 11:50 화면 배지]

| 관측 시각 | Test | 비고 |
|---|---:|---|
| 12-27 12:45 | 70% | 16/23 = 69.6% |
| **12-28 11:50** | **74%** | **17/23 = 73.9% — 1행 Successful 가정 적중(15/15)** |

- 공개 리스팅 화면에서 `74% Test` 배지 직접 확인. Latency 580ms·Service Level 100%·Popularity 8.8·평점 0 (0) 유지 · 플랜 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO` 그대로(수정 0) · 구독자 1(BASIC).
- 남은 실패(14일 창) 6건: 12-15 1 · 12-16 1 · 12-17 2 · 12-18 1 · 12-22 1. 내일(12-29) 12-15 1건 창 이탈 — 1행 Successful 가정 **18/22 = 81.8%(배지 82%)**.

## 13. 12-29 실측 — 11:05 scheduled **1행** Successful(13,818 ms, 1차 200·502 없음) · 중복 트리거 재발 없음(4일 연속 1행) · Test **78%** (18/23)

상세·캡처: `rapidapi-healthcheck-evidence-2026-12-29.md`.

### 13-1. 12-29 11:05 scheduled [확정 — 원격 브라우저 11:15~11:20 KST Studio]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled 1행만** · complete · (none) · N. Virginia (어제 1행·전날 1행) |
| 결과 | **Successful · 13,818 ms** · 실행 ID `testexecution_cd2de10a-2c0d-42a3-9c29-b1216ca77dd9` (Timeout 300,000 ms) |
| 스텝 | 1차 `Http.get` **13,494.22 ms — 200 OK**(502 없음 · `x-render-routing` 없음 · `rndr-id: e869a5b6-3509-4167` · `x-render-origin-server: uvicorn` · `cf-ray: a7153cf8bd7cd63c-IAD` · `date: Tue, 29 Dec 2026 02:05:23 GMT`) → 2차 `Http.get` **323.53 ms — 200 OK** → `Assert.equals` 0.02 ms 통과 |
| Hub Listing General | **Health Check Status SUCCESS** · 툴팁 `Last health check test execution: 2026. 12. 29. 오전 11:05:23` · Save/Discard 비활성(변경 0) |
| Schedule | 설정 편집·변경 0 (12-28 확인 `Every 1440 minutes` 1개 그대로) |

- 1차 요청이 502 없이 13.5초 대기 뒤 200(12-23·12-25·12-26·12-27·12-28 과 같은 유형). 재시도 스텝은 오늘 쓰이지 않았다(스텝 2는 0.32초 정상 후속 호출).
- **중복 트리거 추이**: 12-22 2행 · 12-23 1행 · 12-24 2행 · 12-25 2행 · 12-26 1행 · 12-27 1행 · 12-28 1행 · **12-29 1행** → **4일 연속 1행**. `§11` 의 「해소」 판정 유지 · `T-347` 초안(Drive `1vdNI0XepMftkDrYywjQJ3fjViJynT1b9`) 발송 0 보관 · `rq-doking3-rapidapi-support` 상정 0 · 결재 7건 blocked.

### 13-2. 공개 Test 관측 이력 [확정 — 11:19 화면 배지]

| 관측 시각 | Test | 비고 |
|---|---:|---|
| 12-28 11:50 | 74% | 17/23 = 73.9% |
| **12-29 11:19** | **78%** | **18/23 = 78.3% — 1행 Successful 가정 적중(16/16)** |

- 공개 리스팅 화면에서 `78% Test` 배지 직접 확인. Latency **562ms**(580→)·Service Level 100%·Popularity 8.8·평점 0 (0) 유지 · 플랜 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO` 그대로(수정 0) · 구독자 1(BASIC).
- **정정**: `§12` 의 "12-29 1행 Successful 가정 18/22 = 81.8% → 82%" 예고는 분모에 당일 새 실행 1건(+1)을 넣지 않은 계산 오류다. 올바른 14일 창은 17/23 → 12-15 실패 이탈(22건) → 오늘 성공 진입(23건) = **18/23 = 78.3% → 78%**(실측 78%).
- 남은 실패(14일 창) 5건: 12-16 1 · 12-17 2 · 12-18 1 · 12-22 1.
- **내일(12-30) 1행 Successful 가정**: 12-16 1건 창 이탈 → 18/22, 당일 성공 1건 진입 → **19/23 = 82.6% → 배지 83%**. 참고: 12-30 이 2행 모두 Successful 이면 20/24 = 83.3% → 역시 83% 라 배지로는 1행·2행 구분 불가(Studio Results 에서 행 수 확인). 2행 중 1행 실패면 19/24 = 79.2% → 79%.
