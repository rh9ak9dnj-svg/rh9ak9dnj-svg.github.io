# T-343① — 12-25 11:05 scheduled Health check 결과·Test 58% 실측 (2026-12-25)

3호 Invoice Core API 의 RapidAPI **12-25 11:05 scheduled Health check**(1회 재시도 플로우 포함)와 공개 리스팅 지표를 2026-12-25 11:16~11:22 KST 에 브라우저로 직접 실측한 기록이다.
오늘 11:05 scheduled 는 **또 두 번 실행**됐다(12-22·12-24 에 이어 3일째 중복, 스케줄은 1개뿐). **두 실행 모두 1차 `Http.get` 이 502 없이 바로 200 OK**(14.5초·14.3초 대기) → 2차 `Http.get` 200 OK → Assert 통과 로 **Successful** 이다. 즉 오늘은 재시도 스텝이 쓰이지 않았다. 공개 리스팅·Studio 는 **조회만 했고 수정 0건**이다.
캡처는 상단 계정 헤더/아바타·Provider 사이드바(제공자 이름)를 잘라낸 사본이라 화면 안에 실명·이메일·API 키가 없다(A-94·A-95·A-98).

## 1. 12-25 11:05 scheduled Health check — 2행 모두 Successful (14,850 ms · 14,596 ms)

![Healthcheck results 2026-12-25](rapidapi-healthcheck-results-2026-12-25.png)

Studio → Tests → API Healthcheck → Results (12-25 11:17 KST, 1페이지 상단):

| Created | Trigger | 결과 | Execution Time | 비고 |
|---|---|---|---:|---|
| **Today at 11:05 AM** | scheduled | **Successful** | **14,850 ms** | 12-25 #1 · 1차 200(502 없음) |
| **Today at 11:05 AM** | scheduled | **Successful** | **14,596 ms** | 12-25 #2 · 1차 200(502 없음) |
| Yesterday at 11:05 AM | scheduled | Successful | 16,167 ms | 12-24 #1 |
| Yesterday at 11:05 AM | scheduled | Successful | 16,409 ms | 12-24 #2 |
| Last Wednesday at 11:05 AM | scheduled | Successful | 16,841 ms | 12-23 (1행) |
| Last Tuesday at 12:11 PM | manual | Successful | 24,049 ms | 12-22 12:11 콜드 재검증 |
| Last Tuesday at 11:05 AM | scheduled | Successful | 15,277 ms | 12-22 #1 |
| Last Tuesday at 11:05 AM | scheduled | **Failed** | 716 ms | 12-22 #2 — 502 (`no-deploy`) |
| Last Monday at 11:05 AM | scheduled | Successful | 14,294 ms | 12-21 |
| Last Sunday at 11:05 AM | scheduled | Successful | 13,208 ms | 12-20 |

### 1-1. 실행 #1 — `testexecution_14b4b50b-ec83-4c8e-b85b-679567791af9` (14,850 ms)

![Execution report 2026-12-25 #1](rapidapi-healthcheck-exec-report-2026-12-25-row1.png)

Execution Report (Today at 11:05 AM · N. Virginia · ENVIRONMENT (none) · **EXECUTION TIME 14,850 ms** · Timeout setting 300000 ms):

| 순서 | 스텝 | 결과 | 시간 | 응답 |
|---|---|---|---:|---|
| 1 | `Http.get` (apiResponse) | 통과 | **14,538.69 ms** | **Got 200 - OK** `GET https://invoice-core-api.onrender.com/health` |
| 2 | `Http.get` (apiResponse2) | 통과 | **311.35 ms** | **Got 200 - OK** 같은 URL |
| 3 | `Assert.equals` (apiResponse2.status == "200") | **통과** | 0.01 ms | — |

### 1-2. 실행 #2 — `testexecution_b1f37f4a-fa5e-4cef-9df0-04c9e3c89335` (14,596 ms)

![Execution report 2026-12-25 #2](rapidapi-healthcheck-exec-report-2026-12-25-row2.png)

| 순서 | 스텝 | 결과 | 시간 | 응답 |
|---|---|---|---:|---|
| 1 | `Http.get` (apiResponse) | 통과 | **14,346.38 ms** | **Got 200 - OK** `GET https://invoice-core-api.onrender.com/health` |
| 2 | `Http.get` (apiResponse2) | 통과 | **248.76 ms** | **Got 200 - OK** 같은 URL |
| 3 | `Assert.equals` (apiResponse2.status == "200") | **통과** | 0.02 ms | — |

실행 #2 1차 `Http.get` 응답 헤더(2차 확인용 캡처) — `x-render-routing` 없음 = 502 아님:

![Row 2 first Http.get headers 2026-12-25](rapidapi-healthcheck-exec-report-2026-12-25-row2-headers.png)

| 헤더 | 값 | 뜻 |
|---|---|---|
| `date` | Fri, 25 Dec 2026 02:05:19 GMT | 11:05:19 KST (요청 ~11:05:04 → 기동 대기 14.3초) |
| `content-type` | `application/json` | JSON 200 |
| `rndr-id` | `387da096-5fe5-4852` | Render 요청 ID |
| `x-render-origin-server` | `uvicorn` | Render 원본 서버 |
| `x-render-routing` | (없음) | 12-22·12-24 의 `no-deploy` 502 아님 |
| `cf-ray` | `a6f4475b9af55a57-IAD` | Cloudflare N. Virginia 경유 |

- 12-22·12-24 는 1차가 502(`x-render-routing: no-deploy`, 0.6~0.8초)여서 재시도 스텝이 필요했지만, 오늘은 **잠든 인스턴스가 1차 요청을 14.3~14.5초 기다렸다 200 으로 응답**했다(12-23 의 16,588 ms 1차 200 과 같은 유형). 502 는 매번 나는 것이 아니라 간헐적이다.
- 1회 재시도 플로우 자체는 그대로 남아 있다(스텝 2 `Http.get`·Assert 가 `apiResponse2` 기준). 오늘은 스텝 2가 0.25~0.31초의 정상 후속 호출로 쓰였다.

## 2. 중복 트리거 — 오늘도 2행 (12-22 이후 4일 중 3일)

| 날짜 | 11:05 scheduled 행 수 | 결과 |
|---|---:|---|
| 12-19 | 1 | Successful 13,510 ms |
| 12-20 | 1 | Successful 13,208 ms |
| 12-21 | 1 | Successful 14,294 ms |
| 12-22 | **2** | 1 Successful 15,277 ms · 1 Failed 716 ms (502) |
| 12-23 | 1 | Successful 16,841 ms (1차 200) |
| 12-24 | **2** | 둘 다 Successful (16,167·16,409 ms, 둘 다 1차 502→2차 200) |
| **12-25** | **2** | **둘 다 Successful (14,850·14,596 ms, 둘 다 1차 200)** |

- 12-24 12:27 에 Schedule 화면에서 **스케줄은 1개(`Every 1 day`·N. Virginia·ON)** 임을 확인했고(변경 0), 오늘도 설정을 만지지 않았다. 따라서 두 번째 행은 플랫폼 쪽 중복 트리거다.
- 12-23 하루만 1행이었고 **12-22·12-24·12-25 가 2행** → "간헐 중복"으로 보기 어렵고 **최근 나흘 중 사흘 2행**인 반복 경향이다. 피할 수 있는 우리 설정이 없고 2행 모두 Successful 이라 Test 점수에는 성공 2건이 함께 들어간다(§4). 설정 변경 0건 유지.

## 3. Hub Listing — Health Check Status SUCCESS

![Hub Listing health check success 2026-12-25](rapidapi-hublisting-healthcheck-success-2026-12-25.png)

Studio → Hub Listing → General (11:20 KST, 하단 Health check 절):

- Health Check URL `https://invoice-core-api.onrender.com/health` (그대로)
- **Health Check Status: SUCCESS** · 툴팁 `Last health check test execution: 2026. 12. 25. 오전 11:05:19`
- Base URL `https://invoice-core-api.onrender.com` · Visibility Public 그대로 · Save/Discard 비활성(변경 없음).

## 4. 공개 리스팅 지표 — Test 50% → 58% (+8%p)

![Public listing metrics 2026-12-25](rapidapi-public-listing-metrics-plans-2026-12-25.png)

공개 리스팅(12-25 11:22 KST, 새로고침 후):

| 지표 | 12-24 11:23 | **12-25 11:22** | 변화 |
|---|---:|---:|---|
| Popularity | 8.8 | **8.8** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Latency | 810ms | **810ms** | 그대로 |
| **Test** | 50% | **58%** | **+8%p** |
| 평점 | 0 (0) | **0 (0)** | 그대로 |
| 구독자(Provider info) | 1 (BASIC) | **1 (BASIC)** | 그대로 |
| Pricing 플랜 | $0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO | **같음**(미승인) | 그대로 |

- **58% 는 14일 캘린더 롤링 모델과 맞는다(11/11 적중)**: 12-24 50% = 12/24. 하루 지나 창에서 12-11 Failed 2건이 빠지고 오늘 scheduled Successful 2건이 들어와 **14/24 = 58.3% → 58%**.
- Test 관측 이력: 12-11 64% → 12-13 53% → 12-16 45% → 12-18 39/44% → 12-19 42% → 12-20 42% → 12-22 35%→38% → 12-23 42% → 12-24 50% → **12-25 58%**.
- **[관찰] 첫 로드는 `N/A Test` 로 보였다.** 11:21 첫 로드(공개 리스팅)에서 Test 배지가 `N/A Test` 로 잡혔고, 같은 URL 을 다시 열자(11:22) `58% Test` 로 표시됐다. 지표가 비동기로 불러와지는 동안의 일시 표시로 보이며, 새로고침 후 값(58%)이 14일 모델과 일치한다. 공개 페이지에는 변경이 없다.
- 남은 실패(창 14일 안): 12-12 1 · 12-13 2 · 12-14 1 · 12-15 1 · 12-16 1 · 12-17 2 · 12-18 1 · 12-22 1 = **10건**. 12-12 1건은 내일(12-26) 빠진다.
- 전망(매일 scheduled 1건 Successful 가정): 12-26 15/24=62.5% → 12-27 16/23=69.6% → 12-30 82.6% → 01-01 95.5% → 01-02 100%. 2행이면 성공이 더해져 조금 더 높다. (14일 캘린더 롤링 역산 가설 — 공식 산식은 비공개.)

## 5. 메일·결재 상태 (A-99·A-100)

- Gmail 12-24~12-25 09:49 KST 9통: AliExpress 광고·주문후기 요청, Meta 프로필 이동 알림, Spotify — 도킹3 관련 심사·반려·정산·보안 변동 **0건**. 12-25 10:14 이후 신규 메일 **0통**(최신 09:49).
- NAVER INBOX 12-25: 금융결제원 인증서 개인정보 이용내역(00:52) · 라이엇게임즈 개인정보 이용 내역 통지(03:07 KST) 2통. 둘 다 도킹3 제품 변동 아님, 10:14 이후 신규 0통.
- `office/decisions/doking3.jsonl` 변동 없음(마지막 d-1219-003, 12-19). 결재 요청 6건 `blocked` 유지, **미승인 공개 수정 0건**.

## 6. 증거 파일 (전부 이 폴더 · 계정 헤더/아바타·Provider 사이드바 제거 크롭)

- `rapidapi-healthcheck-results-2026-12-25.png` — Results 표(Today 11:05 scheduled Successful 14,850 ms · 14,596 ms)
- `rapidapi-healthcheck-exec-report-2026-12-25-row1.png` — 11:05 실행 #1 (1차 14,538.69 ms 200 · 2차 311.35 ms 200 · Assert 0.01 ms · 14,850 ms · ID `testexecution_14b4b50b-ec83-4c8e-b85b-679567791af9`)
- `rapidapi-healthcheck-exec-report-2026-12-25-row2.png` — 11:05 실행 #2 (1차 14,346.38 ms 200 · 2차 248.76 ms 200 · Assert 0.02 ms · 14,596 ms · ID `testexecution_b1f37f4a-fa5e-4cef-9df0-04c9e3c89335`)
- `rapidapi-healthcheck-exec-report-2026-12-25-row2-headers.png` — 실행 #2 1차 Http.get 200 응답 헤더(`x-render-routing` 없음 · `rndr-id: 387da096-5fe5-4852` · date 02:05:19 GMT)
- `rapidapi-hublisting-healthcheck-success-2026-12-25.png` — Hub Listing Health Check Status SUCCESS(툴팁 2026. 12. 25. 오전 11:05:19)
- `rapidapi-public-listing-metrics-plans-2026-12-25.png` — 공개 리스팅 8.8 / 100% / 810ms / **58% Test** / 플랜 3줄
