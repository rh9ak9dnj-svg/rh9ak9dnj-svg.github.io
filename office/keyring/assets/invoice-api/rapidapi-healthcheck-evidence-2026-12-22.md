# T-296② — 12-22 11:05 scheduled Health check 실패(502) 원인·수정·콜드 재검증 (2026-12-22)

3호 Invoice Core API 의 RapidAPI **12-22 11:05 scheduled Health check** 결과와 공개 지표를 2026-12-22 11:46~12:14 KST 브라우저·curl 로 직접 실측한 기록이다. 60초 타임아웃(12-18) 뒤 **처음 나온 실패**이고, 원인이 타임아웃이 아니라 **콜드 웨이크 502** 였다. 테스트 플로우에 1회 재시도를 넣어 수정했고, 15분 이상 무트래픽 뒤 수동 실행으로 **같은 502 가 재현되고 재시도가 200 을 받아 통과**하는 것까지 확인했다. 공개 리스팅 문구·플랜은 수정하지 않았다(결재 대기 유지).
캡처는 계정 헤더(워크스페이스 드롭다운·프로필 아바타)·Provider 사이드바(실명·아바타)를 잘라낸 사본이라 화면 안에 실명·이메일·API 키가 없다(A-94·A-95·A-98).

## 1. 12-22 11:05 scheduled Health check — 두 번 돌았고 하나가 502 로 실패

![Healthcheck results 2026-12-22](rapidapi-healthcheck-results-2026-12-22.png)

Studio → Tests → API Healthcheck → Results (12-22 11:52 KST):

| Created | Trigger | 결과 | Execution Time | 비고 |
|---|---|---|---:|---|
| **Today at 11:05 AM** | scheduled | **Successful** | **15,277 ms** | 콜드 대기 후 200 |
| **Today at 11:05 AM** | scheduled | **Failed** | **716 ms** | **502 Bad Gateway** (신규 실패 모드) |
| Yesterday at 11:05 AM | scheduled | Successful | 14,294 ms | 12-21 재측정(신규 기록) |
| Last Sunday at 11:05 AM | scheduled | Successful | 13,208 ms | 12-20 |
| Last Saturday at 11:05 AM | scheduled | Successful | 13,510 ms | 12-19 |
| Last Friday at 12:35 PM | manual | Successful | 17,511 ms | 12-18 콜드 |
| Last Friday at 11:05 AM | scheduled | Failed | 15,041 ms | 변경 전(15초 타임아웃) |

- 같은 날 11:05 에 scheduled 가 **두 번** 돌았다(이력상 12-05·12-08·12-10·12-11·12-13·12-17 에도 있던 중복 실행). 하나는 15,277 ms 200, 하나는 716 ms 502.

![Failed execution report 2026-12-22](rapidapi-healthcheck-exec-report-2026-12-22-failed502.png)

- 실패 리포트: ID `testexecution_799fedd1-6a17-4e3c-b0c9-76103edbd1ed` · Execution Time **716 ms** · `Http.get` **714.35 ms — Got 502 - Bad Gateway response from GET https://invoice-core-api.onrender.com/health` · `Assert.equals` 0.03 ms — apiResponse.status is "502" (number), expected "200" (string).
- 응답 헤더(Show Details → Response Headers):

![Failed 502 response headers](rapidapi-healthcheck-exec-report-2026-12-22-failed502-headers.png)

| 헤더 | 값 | 뜻 |
|---|---|---|
| `date` | Tue, 22 Dec 2026 02:05:00 GMT | 11:05:00 KST |
| `x-render-routing` | **`no-deploy`** | Render 라우터가 살아 있는 인스턴스를 못 찾음(잠든 무료 인스턴스) |
| `server` / `cf-ray` | cloudflare / a6db8f1d9b397ce5-IAD | N. Virginia 경유 |
| `content-type` | text/html; charset=utf-8 | API JSON 이 아닌 502 HTML |
| `rndr-id` | df49b811-dc9f-4e39 | Render 요청 ID |

- **같은 날 11:46 KST 도킹3 직접 실측:** 잠든 인스턴스에 첫 요청 `GET /health` → **502, 0.29초, 223,038 B (text/html)**. 바로 이어 보낸 `GET /demo` → **200, 22.05초**(웨이크 대기). 즉 60초 타임아웃으로는 못 막는 실패 모드다 — 잠든 인스턴스의 첫 요청이 0.3~0.7초 만에 502 를 받는다.

## 2. 공개 리스팅 — Test 42% → 35% (수정 전)

![Public listing metrics 2026-12-22](rapidapi-public-listing-metrics-plans-2026-12-22.png)

Hub Listing → General: **Health Check Status: FAILURE**, Last health check test execution: **2026. 12. 22. 오전 11:05:01** (스크린샷 `rapidapi-hublisting-healthcheck-failure-2026-12-22.png`).

| 지표 | 12-20 11:18 | **12-22 11:58** | 변화 |
|---|---:|---:|---|
| Popularity | 8.8 | **8.8** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Latency | 810ms | **810ms** | 그대로 |
| **Test** | 42% | **35%** | **−7%p** |
| 평점 | 0 | **0 (0)** | 그대로 |
| 구독자(Provider info) | 1 (BASIC) | **1 (BASIC)** | 그대로 |
| Pricing 플랜 | $0 BASIC / $0 BASIC Deprecated / $29 PRO | **동일** | 그대로 |

- **35% 는 14일 캘린더 롤링 모델과 정확히 맞는다**(§2 추정 유지·검증 8/8): 12-22 에는 창이 12-09~12-22 이고, **12-08 성공 3건**(예약 1 + 수동 2)이 창에서 빠지고 오늘 성공 1·실패 1 이 들어와 **8/23 = 34.8% → 35%**. (12-20 은 10/24 = 41.7% → 42% 였다.)

## 3. 수정 — 테스트 플로우에 1회 재시도 추가(공개 리스팅 무변경)

Studio → Tests → API Healthcheck → Editor (12-22 11:57 KST):

| 순서 | 동작 | 변수 / 단언 |
|---|---|---|
| 1 | `Http.get https://invoice-core-api.onrender.com/health` (timeout override 60초) | `apiResponse` |
| 2 | **`Http.get` 같은 URL 한 번 더 (timeout override 60초 승계)** | **`apiResponse2`** |
| 3 | `Assert.equals` | **`apiResponse2.status == "200"`** |

- `Http.get` 은 502 를 받아도 실패로 긁지 않고(실패 리포트에서도 체크 표시), `Assert.equals` 만 긁는 것을 위 1번 리포트에서 확인했다. 그래서 **1차 응답(502 포함)은 버리고 2차 응답에 단언**한다.
- 잠든 인스턴스: 1차가 502(0.6초)로 끝나도, 2차가 웨이크를 기다려 200(약 15~23초)을 받는다. 웜이면 0.2초 × 2.
- 저장: **All changes saved** (12-22 11:57). 실행하지 않고 저장만 한 뒤 15분 이상 무트래픽을 유지했다.

## 4. 검증 — 15분 무트래픽 뒤 수동 실행: 502 → 재시도 200 → Success

![Manual cold run after retry fix](rapidapi-healthcheck-exec-report-2026-12-22-retry-success.png)

12-22 12:11 KST 수동 실행(실행 ID `testexecution_2778d90f-1eb7-4e13-882e-3672ceecb5d1`, N. Virginia):

| 순서 | 결과 | 시간 | 응답 |
|---|---|---:|---|
| 1 `Http.get` (apiResponse) | (통과) | **550.74 ms** | **Got 502 - Bad Gateway** ← 잠든 인스턴스 첫 요청, 오전 실패와 같은 조건 재현 |
| 2 `Http.get` (apiResponse2) | (통과) | **23,496.15 ms** | **Got 200 - OK** ← 웨이크 대기 후 정상 |
| 3 `Assert.equals` (apiResponse2.status) | **통과** | 0.01 ms | apiResponse2.status == "200" |

- **테스트 결과: Success · Execution Time 24,049 ms** — 오전에 실패했던 "첫 요청 502" 시나리오를 그대로 재현해 통과시켰다.

![Healthcheck results after manual run](rapidapi-healthcheck-results-2026-12-22-after.png)

- 수정 후 Hub Listing → General: **Health Check Status: SUCCESS** · Last health check test execution: **2026. 12. 22. 오후 12:11:30** (스크린샷 `rapidapi-hublisting-healthcheck-success-2026-12-22.png`).
- 공개 Test: **38%** (35% → +3%p) — 9/24 = 37.5% → 38%. 14일 롤링 모델과 맞는다.

![Public listing metrics after 2026-12-22](rapidapi-public-listing-metrics-plans-2026-12-22-after.png)

## 5. 남은 것

- 다음 scheduled(12-23 11:05)도 Successful 인지 다음 회차에 확인한다(테스트 플로우 재시도가 scheduled 에도 같은 방식으로 적용된다).
- 공개 Docs 의 마지막 문단 "the health check ... is allowed a 60 s timeout, so the wake-up is not counted as an outage" 는 이번 수정으로 다시 참이 되지만, **첫 요청이 즉시 502 를 받을 수 있고 한 번 재시도하라**는 안내는 공개 Docs 에 아직 없다 — 공개 문서 수정이라 이번 회차에는 하지 않았다(결재·제안 항목). 저장소 README·deploy.md §9.9 에는 반영했다.
- `rq-doking3-deprecatedplan`($0 BASIC Deprecated 삭제·첫 문단 20초 안내)은 승인 전이라 공개 리스팅 그대로 유지.

## 6. 증거 파일

- `rapidapi-healthcheck-results-2026-12-22.png` — 11:52 Results 표(11:05 Successful 15,277 / Failed 716 포함)
- `rapidapi-healthcheck-exec-report-2026-12-22-failed502.png` — 11:05 Failed 리포트(502, 716 ms)
- `rapidapi-healthcheck-exec-report-2026-12-22-failed502-headers.png` — 502 응답 헤더(`x-render-routing: no-deploy`)
- `rapidapi-hublisting-healthcheck-failure-2026-12-22.png` — Hub Listing FAILURE
- `rapidapi-public-listing-metrics-plans-2026-12-22.png` — 공개 리스팅 35% Test(수정 전)
- `rapidapi-healthcheck-exec-report-2026-12-22-retry-success.png` — 12:11 수동 콜드 실행(502 → 200 → Success 24,049 ms)
- `rapidapi-healthcheck-results-2026-12-22-after.png` — 12:11 수동 실행이 맨 위에 올라온 Results 표
- `rapidapi-hublisting-healthcheck-success-2026-12-22.png` — Hub Listing SUCCESS(12:11:30)
- `rapidapi-public-listing-metrics-plans-2026-12-22-after.png` — 공개 리스팅 38% Test(수정 후)
