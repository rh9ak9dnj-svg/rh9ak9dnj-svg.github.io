# T-327② — 12-23 11:05 scheduled Health check 결과·Test 42% 실측 (2026-12-23)

3호 Invoice Core API 의 RapidAPI **12-23 11:05 scheduled Health check**(12-22 에 추가한 Http.get 1회 재시도 플로우 포함)와 공개 리스팅 지표를 2026-12-23 12:13~12:21 KST 에 브라우저로 직접 실측한 기록이다.
전날(12-22 11:05)에는 같은 시각 scheduled 실행 두 번 중 하나가 502(`x-render-routing: no-deploy`)로 실패했고, 이번 12-23 11:05 는 **1회만 실행되어 1차 요청이 502 없이 16,588 ms 만에 200 을 받아 Successful** 이다. 공개 리스팅·Studio 테스트 플로우는 수정하지 않았다(조회만 — 0건 변경).
캡처는 계정 헤더(워크스페이스 드롭다운·프로필 아바타)·Provider 사이드바를 잘라낸 사본이라 화면 안에 실명·이메일·API 키가 없다(A-94·A-95·A-98).

## 1. 12-23 11:05 scheduled Health check — Successful 16,841 ms

![Healthcheck results 2026-12-23](rapidapi-healthcheck-results-2026-12-23.png)

Studio → Tests → API Healthcheck → Results (12-23 12:14 KST, 1페이지 상단):

| Created | Trigger | 결과 | Execution Time | 비고 |
|---|---|---|---:|---|
| **Today at 11:05 AM** | scheduled | **Successful** | **16,841 ms** | 12-23 · 이번에는 **1행만**(중복 실행 없음) |
| Yesterday at 12:11 PM | manual | Successful | 24,049 ms | 12-22 12:11 콜드 재검증(502 → 재시도 200) |
| Yesterday at 11:05 AM | scheduled | Successful | 15,277 ms | 12-22 #1 |
| Yesterday at 11:05 AM | scheduled | **Failed** | 716 ms | 12-22 #2 — 502 (`x-render-routing: no-deploy`) |
| Last Monday at 11:05 AM | scheduled | Successful | 14,294 ms | 12-21 |
| Last Sunday at 11:05 AM | scheduled | Successful | 13,208 ms | 12-20 |
| Last Saturday at 11:05 AM | scheduled | Successful | 13,510 ms | 12-19 |

![Execution report 2026-12-23](rapidapi-healthcheck-exec-report-2026-12-23-success.png)

Execution Report (Today at 11:05 AM · N. Virginia · ENVIRONMENT (none) · 실행 ID `testexecution_d391c51d-00ff-4422-bbd1-a351d3815dd1` · EXECUTION TIME **16,841 ms** · Timeout setting: 300000 ms):

| 순서 | 스텝 | 결과 | 시간 | 응답 |
|---|---|---|---:|---|
| 1 | `Http.get` (apiResponse) | 통과 | **16,588.12 ms** | **Got 200 - OK** `GET https://invoice-core-api.onrender.com/health` |
| 2 | `Http.get` (apiResponse2) | 통과 | **251.91 ms** | **Got 200 - OK** 같은 URL |
| 3 | `Assert.equals` (apiResponse2.status == "200") | **통과** | 0.02 ms | — |

- **이번 11:05 는 1차 요청이 502 를 받지 않았다.** 16,588 ms 는 잠든 인스턴스가 깨어나기까지의 대기다. 1차 응답 헤더(Show Details → Response Headers):

![First Http.get response headers 2026-12-23](rapidapi-healthcheck-exec-report-2026-12-23-success-headers.png)

| 헤더 | 값 | 뜻 |
|---|---|---|
| `date` | Wed, 23 Dec 2026 02:05:18 GMT | 11:05:18 KST |
| `content-type` | `application/json` | 앱이 JSON 으로 응답(502 HTML 아님) |
| `x-render-origin-server` | `uvicorn` | 앱 인스턴스가 직접 응답 |
| `rndr-id` | `584d0b31-e454-4d12` | Render 요청 ID |
| `cf-ray` | `a6e3cc87b8a3ae23-IAD` | Cloudflare N. Virginia 경유 |
| `x-render-routing` | **(없음)** | 12-22 실패 때의 `no-deploy` 헤더 없음 |

- **해석**: 12-22 와 같은 조건(전날 12:11 수동 실행 뒤 약 24시간 무트래픽 → 잠든 인스턴스)의 첫 요청이 이번에는 502 없이 16.6초 기다려 200 을 받았다. 즉 **잠든 인스턴스의 첫 요청이 항상 즉시 502 를 받는 것은 아니고**, 502 는 정지/기동 경계에서 간헐적으로 나온다(12-22 11:05 716 ms 502 · 11:46 직접 실측 502 0.29초 → 다음 요청 200 22.05초 · 12-22 12:11 수동 1차 502 550.74 ms → 2차 200 23,496.15 ms). 12-22 에 넣은 재시도 스텝은 이번에는 쓸 일이 없었고, 502 가 오면 2차 `Http.get`(apiResponse2)으로 넘어가는 구조는 그대로다(1차 502 도 통과 처리 — 12-22 리포트에서 확인).
- 12-22 는 같은 11:05 에 scheduled 가 **두 번** 돌았는데(하나는 200, 하나는 502), 12-23 은 **한 번**만 돌았다.

## 2. 공개 리스팅 지표 — Test 38% → 42% (+4%p)

![Public listing metrics 2026-12-23](rapidapi-public-listing-metrics-plans-2026-12-23.png)

공개 리스팅(12-23 12:15 KST 실측):

| 지표 | 12-22 12:12 | **12-23 12:15** | 변화 |
|---|---:|---:|---|
| Popularity | 8.8 | **8.8** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Latency | 810ms | **810ms** | 그대로 |
| **Test** | 38% | **42%** | **+4%p** |
| 평점 | 0 (0) | **0 (0)** | 그대로 |
| 구독자(Provider info) | 1 (BASIC) | **1 (BASIC)** | 그대로 |
| Pricing 플랜 | $0 BASIC / $0 BASIC Deprecated / $29 PRO | **$0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO** | 그대로(미승인) |

- **42% 는 14일 캘린더 롤링 모델과 정확히 맞는다(9/9 적중)**: 12-23 창(12-10~12-23)에서 12-09 Failed 1건이 빠지고 오늘 scheduled Successful 1건이 들어와 **10/24 = 41.7% → 42%**. (12-22 38% = 9/24 = 37.5% 였다.)
- Test 관측 이력: 12-11 64% → 12-13 53% → 12-16 45% → 12-18 39/44% → 12-19 42% → 12-20 42% → 12-22 35%→38% → **12-23 42%**.
- 14일 캘린더 롤링 창 기준 추정: 오늘 10/24 에서 매일 scheduled Successful 1건씩만 보태면 12-24 11/23=48% → 12-27 14/21=67% → 12-31 18/20=90% → 01-05 14/14=100% 로 올라간다(옛 실패분이 창에서 차례로 빠진다 · scheduled 매일 성공 가정).

## 3. Hub Listing — Health Check Status SUCCESS

![Hub Listing health check success 2026-12-23](rapidapi-hublisting-healthcheck-success-2026-12-23.png)

Hub Listing → General (12-14 KST):

- Health Check URL `https://invoice-core-api.onrender.com/health` (그대로)
- **Health Check Status: SUCCESS** · 툴팁 `Last health check test execution: 2026. 12. 23. 오전 11:05:18`

## 4. 함께 확인한 무료 스케줄 옵션(변경 안 함 — T-327③ 제안 근거)

Studio → Tests → API Healthcheck → Schedule (12-17 KST). 편집(연필)을 열어 Frequency 목록만 확인하고 **Cancel 로 닫았다 — 저장·Submit 하지 않음**(예약은 `Every 1 day` N. Virginia 그대로).

![Schedule frequency options 2026-12-23](rapidapi-schedule-frequency-options-2026-12-23.png)

- 현재: Test Schedules `Every 1 day` · N. Virginia · Environment (none).
- Frequency 목록: **선택 가능(검정)** `Every 6 hours` · `Every 12 hours` · `Every 24 hours`(현재 ✓) / **잠김(회색)** `Every 1 minute` · `Every 5 minutes` · `Every 15 minutes` · `Every 30 minutes` · `Every hour` — "Upgrade for more frequent schedules" + `Upgrade Plan` 버튼.
- Billing 탭(12:21 KST): **Plan: Basic · $0 / month** · Plan Usage `22 / 2,000` · Plan Period Dec 3 2026 – Jan 3 2027 · Basic 플랜 표 `Number of Tests 2` · `API Calls 2,000 / month` · **`Schedule Frequency Every 6 hours`** · Starter $9/월 부터 `Every 1 minute`.

![Testing billing basic plan 2026-12-23](rapidapi-testing-billing-basic-plan-2026-12-23.png)

![Testing billing usage 2026-12-23](rapidapi-testing-billing-usage-2026-12-23.png)

→ 무료 Basic 플랜의 최대 주기는 **Every 6 hours** 이고, 시간당 이하 주기는 유료($9/월 Starter)다. 이 옵션을 제안으로 정리한 문서는 `t327-zero-cost-502-proposal-2026-12-23.md`.

## 5. 공개 변경·결재 상태

- 공개 리스팅·Docs·Studio 테스트 플로우·스케줄: **수정 0건**(전부 조회만).
- `rq-doking3-deprecatedplan`($0 BASIC Deprecated 삭제·리스팅 첫 문단 20초 안내)은 `office/decisions/doking3.jsonl` 에 결정이 없어 미승인 → 공개 요금표에 `$0.00 BASIC Deprecated` 가 그대로 보인다.
- AdSense·`ads.txt` 무변경.

## 6. 증거 파일 (전부 이 폴더 · 계정 표시 이름·아바타 제거 크롭)

- `rapidapi-healthcheck-results-2026-12-23.png` — Results 표(Today 11:05 scheduled Successful 16,841 ms)
- `rapidapi-healthcheck-exec-report-2026-12-23-success.png` — 11:05 실행 리포트(1차 16,588.12 ms 200 · 2차 251.91 ms 200 · Assert 통과 · 16,841 ms)
- `rapidapi-healthcheck-exec-report-2026-12-23-success-headers.png` — 1차 Http.get 응답 헤더(`application/json` · `x-render-origin-server: uvicorn` · `x-render-routing` 없음)
- `rapidapi-hublisting-healthcheck-success-2026-12-23.png` — Hub Listing Health Check Status SUCCESS(11:05:18)
- `rapidapi-public-listing-metrics-plans-2026-12-23.png` — 공개 리스팅 8.8 / 100% / 810ms / **42% Test** / 플랜 3줄
- `rapidapi-schedule-frequency-options-2026-12-23.png` — Schedule Frequency 목록(무료 선택지 6/12/24시간 · 잠김 1m~1h)
- `rapidapi-schedule-every24h-before-2026-12-23.png` — 편집 전 `Every 24 hours` 폼(변경 없이 Cancel)
- `rapidapi-testing-billing-basic-plan-2026-12-23.png` — Basic 플랜 표(Schedule Frequency Every 6 hours·$0/월)
- `rapidapi-testing-billing-usage-2026-12-23.png` — Current Subscription Plan: Basic · $0 / month · 22 / 2,000
