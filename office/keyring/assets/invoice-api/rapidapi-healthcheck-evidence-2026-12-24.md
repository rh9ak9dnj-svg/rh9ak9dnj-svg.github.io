# T-335⑤ — 12-24 11:05 scheduled Health check 결과·Test 50% 실측 (2026-12-24)

3호 Invoice Core API 의 RapidAPI **12-24 11:05 scheduled Health check**(1회 재시도 플로우 포함)와 공개 리스팅 지표를 2026-12-24 11:19~11:25 KST 에 브라우저로 직접 실측한 기록이다.
오늘 11:05 scheduled 는 **두 번 실행**됐고(12-22 와 같은 플랫폼 중복 트리거, 스케줄은 1개뿐), **두 실행 모두 1차 `Http.get` 이 502(`x-render-routing: no-deploy`) → 2차 `Http.get` 이 200 OK → Assert 통과** 로 **Successful** 이다. 12-22 에 넣은 1회 재시도 플로우가 양쪽에서 실제로 동작했다. 공개 리스팅·Studio 는 **조회만 했고 수정 0건**이다.
캡처는 상단 계정 헤더/아바타·Provider 사이드바·계정 이름을 잘라낸 사본이라 화면 안에 실명·이메일·API 키가 없다(A-94·A-95·A-98).

## 1. 12-24 11:05 scheduled Health check — 2행 모두 Successful (16,167 ms · 16,409 ms)

![Healthcheck results 2026-12-24](rapidapi-healthcheck-results-2026-12-24.png)

Studio → Tests → API Healthcheck → Results (12-24 11:19 KST, 1페이지 상단):

| Created | Trigger | 결과 | Execution Time | 비고 |
|---|---|---|---:|---|
| **Today at 11:05 AM** | scheduled | **Successful** | **16,167 ms** | 12-24 #1 · 1차 502 → 재시도 200 |
| **Today at 11:05 AM** | scheduled | **Successful** | **16,409 ms** | 12-24 #2 · 1차 502 → 재시도 200 |
| Yesterday at 11:05 AM | scheduled | Successful | 16,841 ms | 12-23 (1행) |
| Last Tuesday at 12:11 PM | manual | Successful | 24,049 ms | 12-22 12:11 콜드 재검증 |
| Last Tuesday at 11:05 AM | scheduled | Successful | 15,277 ms | 12-22 #1 |
| Last Tuesday at 11:05 AM | scheduled | **Failed** | 716 ms | 12-22 #2 — 502 (`no-deploy`) |
| Last Monday at 11:05 AM | scheduled | Successful | 14,294 ms | 12-21 |
| Last Sunday at 11:05 AM | scheduled | Successful | 13,208 ms | 12-20 |
| Last Saturday at 11:05 AM | scheduled | Successful | 13,510 ms | 12-19 |

- **12-24 11:05 는 같은 Created 시각에 scheduled 행이 2개**다(12-22 와 같은 중복). 아래 §2 스케줄 페이지에서 스케줄은 **1개(`Every 1 day`)** 뿐임을 확인했으므로, 두 번째 행은 우리가 만든 것이 아니라 **RapidAPI 쪽 중복 트리거**다.
- 두 행 모두 Successful 이라 공개 Test 점수에는 성공 2건이 함께 들어간다(§4).

### 1-1. 실행 #1 — `testexecution_164c7773-c060-4823-97c9-b50c58c81bb9` (16,167 ms)

![Execution report 2026-12-24 #1](rapidapi-healthcheck-exec-report-2026-12-24-success.png)

Execution Report (Today at 11:05 AM · N. Virginia · ENVIRONMENT (none) · **EXECUTION TIME 16,167 ms** · Timeout setting 300000 ms):

| 순서 | 스텝 | 결과 | 시간 | 응답 |
|---|---|---|---:|---|
| 1 | `Http.get` (apiResponse) | 통과 | **844.31 ms** | **Got 502 - Bad Gateway** `GET https://invoice-core-api.onrender.com/health` |
| 2 | `Http.get` (apiResponse2) | 통과 | **15,320.54 ms** | **Got 200 - OK** 같은 URL |
| 3 | `Assert.equals` (apiResponse2.status == "200") | **통과** | 0.02 ms | — |

1차 `Http.get`(502) 응답 헤더 — `x-render-routing: no-deploy` 로 잠든 인스턴스 기동 중 즉시 502:

![First Http.get 502 headers 2026-12-24 #1](rapidapi-healthcheck-exec-report-2026-12-24-success-headers.png)

| 헤더 | 값 | 뜻 |
|---|---|---|
| `date` | Thu, 24 Dec 2026 02:05:04 GMT | 11:05:04 KST |
| `content-type` | `text/html; charset=utf-8` | 502 HTML 페이지(Render/Cloudflare) |
| `rndr-id` | `15afa1c5-f5bb-4774` | Render 요청 ID |
| `x-render-routing` | **`no-deploy`** | 12-22 실패 때와 같은 콜드 웨이크 502 |
| `server` / `cf-ray` | `cloudflare` / `a6ec09f4fad4ad64-IAD` | Cloudflare N. Virginia 경유 |

2차 `Http.get` 는 `date: Thu, 24 Dec 2026 02:05:20 GMT`(11:05:20 KST) · `content-type: application/json` · `x-render-origin-server: uvicorn` · `rndr-id: 03f4ef99-877e-4122` · `x-render-routing` 없음, 본문 `{"ok": true, "engine": "invoice-core/0.1.0", "version": "0.1.0", "time": 1798077920}` 를 200 OK 로 받았다(리포트에서 확인; 2차 헤더 캡처는 로그에만 있음).

### 1-2. 실행 #2 — `testexecution_67bee914-e964-410f-a36c-c0dc38187bf6` (16,409 ms)

![Execution report 2026-12-24 #2](rapidapi-healthcheck-exec-report-2026-12-24-second.png)

| 순서 | 스텝 | 결과 | 시간 | 응답 |
|---|---|---|---:|---|
| 1 | `Http.get` (apiResponse) | 통과 | **622.91 ms** | **Got 502 - Bad Gateway** `GET https://invoice-core-api.onrender.com/health` |
| 2 | `Http.get` (apiResponse2) | 통과 | **15,783.89 ms** | **Got 200 - OK** 같은 URL |
| 3 | `Assert.equals` (apiResponse2.status == "200") | **통과** | 0.01 ms | — |

- 두 실행 모두 **1차 502(0.6~0.8초) → 2차 200(15.3~15.8초)** 으로, 재시도 스텝이 없던 12-22 11:05 #2 처럼 실패로 남지 않았다. 합계 시간은 재시도 스텝 포함 값이다.
- 12-22 에 새로 넣은 재시도 플로우가 **실패를 실제로 회복시킨 첫 scheduled 실측**이다(12-22 12:11 manual 은 콜드 검증, 12-23 은 1차가 바로 200 이라 재시도 미사용).

## 2. Studio Schedule — 스케줄은 1개뿐 (`Every 1 day` · N. Virginia · ON)

![Schedule 2026-12-24](rapidapi-schedule-single-every24h-2026-12-24.png)

- Tests → API Healthcheck → Schedule: Test Schedules 카드 **1개**(토글 켜짐 · `Every 1 day` · N. Virginia · Environment (none)), 아래 `+ Add Schedule` 버튼. 편집·추가·저장 없음.
- Hub Listing → General 의 `Save` / `Discard` 는 둘 다 비활성(= 미저장 변경 없음).

## 3. 공개 리스팅 지표 — Test 42% → 50% (+8%p)

![Public listing metrics 2026-12-24](rapidapi-public-listing-metrics-plans-2026-12-24.png)

공개 리스팅(12-24 11:23 KST 실측):

| 지표 | 12-23 12:15 | **12-24 11:23** | 변화 |
|---|---:|---:|---|
| Popularity | 8.8 | **8.8** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Latency | 810ms | **810ms** | 그대로 |
| **Test** | 42% | **50%** | **+8%p** |
| 평점 | 0 (0) | **0 (0)** | 그대로 |
| 구독자(Provider info) | 1 (BASIC) | **1 (BASIC)** | 그대로 |
| Pricing 플랜 | $0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO | **같음**(미승인) | 그대로 |

- **50% 는 14일 캘린더 롤링 모델과 맞는다(10/10 적중)**: 12-23 42% = 10/24. 하루 지나면서 창에서 12-10 Failed 2건이 빠지고, 오늘은 scheduled Successful **2건**이(기대 1건이 아니라) 들어와 **12/24 = 50%**.
- 12-23 기록의 "12-24 기대 48% = 11/23" 은 scheduled 성공 1건을 가정한 값이었다. 실측은 중복 scheduled 2건 모두 성공이라 **그 1건 차이(+2%p)** 만큼 높다. 즉 모델과 어긋난 것이 아니라 **입력 1건이 더 들어간 결과**다.
- Test 관측 이력: 12-11 64% → 12-13 53% → 12-16 45% → 12-18 39/44% → 12-19 42% → 12-20 42% → 12-22 35%→38% → 12-23 42% → **12-24 50%**.
- 14일 창에는 아직 12-11~12-18 의 실패 12건과 12-22 #2 실패 1건이 남아 있고 날짜가 지나며 차례로 빠진다. 날짜별 전망은 중복 실행 여부에 따라 달라지므로 다음 관측에서 실제 값으로 확정한다.

## 4. Hub Listing — Health Check Status SUCCESS

![Hub Listing health check success 2026-12-24](rapidapi-hublisting-healthcheck-success-2026-12-24.png)

Hub Listing → General (11:23 KST):

- Health Check URL `https://invoice-core-api.onrender.com/health` (그대로)
- **Health Check Status: SUCCESS** · 툴팁 `Last health check test execution: 2026. 12. 24. 오전 11:05:20`
- Base URL `https://invoice-core-api.onrender.com`, Visibility Public, Save/Discard 비활성(변경 없음).

## 5. 메일·결재 상태 (A-99·A-100)

- Gmail 최근 24시간(12-23 11:15~12-24 11:15 KST) 10개 스레드: Spotify·AliExpress·Agoda·ChatGPT·Nintendo·Instagram·크티·Phantom 등 프로모션/개인 메일뿐. RapidAPI·Polar·GitHub·VS Code Marketplace·Framer·Figma·정산 관련 메일 **0건**(최근 2일 검색에도 12-23 06:53 Fly.io 뉴스레터와 12-22 18:42 Notion/Stripe 안내뿐 — 도킹3 제품 변동 없음).
- NAVER 메일 INBOX 12-23~12-24 13건: 네이버 웹툰·배달의민족·쿠팡·NHN KCP·대한항공·네이버페이·기프티쇼·신한투자증권·현대자동차 안내뿐. 도킹3 제품 심사·반려·정산·보안 변동 **0건**.
- `office/decisions/doking3.jsonl` 변동 없음(마지막 d-1219-003, 12-19). 결재 요청 5건 `blocked` 유지, **미승인 공개 수정 0건**.

## 6. 증거 파일 (전부 이 폴더 · 계정 헤더/아바타·Provider 사이드바 제거 크롭)

- `rapidapi-healthcheck-results-2026-12-24.png` — Results 표(Today 11:05 scheduled Successful 16,167 ms · 16,409 ms)
- `rapidapi-healthcheck-exec-report-2026-12-24-success.png` — 11:05 실행 #1 (1차 844.31 ms 502 · 2차 15,320.54 ms 200 · Assert 0.02 ms · 16,167 ms · ID `testexecution_164c7773-c060-4823-97c9-b50c58c81bb9`)
- `rapidapi-healthcheck-exec-report-2026-12-24-success-headers.png` — 실행 #1 1차 Http.get 502 응답 헤더(`x-render-routing: no-deploy` · `rndr-id: 15afa1c5-f5bb-4774`)
- `rapidapi-healthcheck-exec-report-2026-12-24-second.png` — 11:05 실행 #2 (1차 622.91 ms 502 · 2차 15,783.89 ms 200 · Assert 0.01 ms · 16,409 ms · ID `testexecution_67bee914-e964-410f-a36c-c0dc38187bf6`)
- `rapidapi-schedule-single-every24h-2026-12-24.png` — 스케줄 1개(토글 ON · Every 1 day · N. Virginia)
- `rapidapi-public-listing-metrics-plans-2026-12-24.png` — 공개 리스팅 8.8 / 100% / 810ms / **50% Test** / 플랜 3줄
- `rapidapi-hublisting-healthcheck-success-2026-12-24.png` — Hub Listing Health Check Status SUCCESS(툴팁 11:05:20)
