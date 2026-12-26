# T-351① — 12-26 11:05 scheduled Health check 결과·Test 63% 실측 (2026-12-26)

3호 Invoice Core API 의 RapidAPI **12-26 11:05 scheduled Health check** 와 공개 리스팅 지표를 2026-12-26 11:17~11:20 KST 에 브라우저로 직접 실측한 기록이다.
오늘 11:05 scheduled 는 **1행만 실행**됐다(Successful 12,786 ms). 12-22·12-24·12-25 사흘 연속이던 2행 중복이 오늘은 재발하지 않았다. 1차 `Http.get` 이 502 없이 바로 200 OK(12.5초 대기) → 2차 `Http.get` 200 OK → Assert 통과 로 **Successful** 이다. 즉 오늘은 재시도 스텝이 쓰이지 않았다. 공개 리스팅·Studio 는 **조회만 했고 수정 0건**이다.
캡처는 상단 계정 헤더/아바타·Provider 사이드바(제공자 이름)를 잘라낸 사본이라 화면 안에 실명·이메일·API 키가 없다(A-94·A-95·A-98).

## 1. 12-26 11:05 scheduled Health check — 1행 Successful (12,786 ms)

![Healthcheck results 2026-12-26](rapidapi-healthcheck-results-2026-12-26.png)

Studio → Tests → API Healthcheck → Results (12-26 11:17 KST, 1페이지 상단):

| Created | Trigger | 결과 | Execution Time | 비고 |
|---|---|---|---:|---|
| **Today at 11:05 AM** | scheduled | **Successful** | **12,786 ms** | **12-26 1행** · 1차 200(502 없음) |
| Yesterday at 11:05 AM | scheduled | Successful | 14,850 ms | 12-25 #1 |
| Yesterday at 11:05 AM | scheduled | Successful | 14,596 ms | 12-25 #2 |
| Last Thursday at 11:05 AM | scheduled | Successful | 16,409 ms | 12-24 #1 |
| Last Thursday at 11:05 AM | scheduled | Successful | 16,167 ms | 12-24 #2 |
| Last Wednesday at 11:05 AM | scheduled | Successful | 16,841 ms | 12-23 (1행) |
| Last Tuesday at 12:11 PM | manual | Successful | 24,049 ms | 12-22 12:11 콜드 재검증 |
| Last Tuesday at 11:05 AM | scheduled | Successful | 15,277 ms | 12-22 #1 |
| Last Tuesday at 11:05 AM | scheduled | **Failed** | 716 ms | 12-22 #2 — 502 (`no-deploy`) |
| Last Monday at 11:05 AM | scheduled | Successful | 14,294 ms | 12-21 |

- Results 목록·RECENT RESULTS 사이드바 모두 "Today at 11:05 AM" 행이 **1개**뿐이다(1페이지 10행 + 사이드바 최신 3건, 11:17 KST 시점).
- 12-22 2행, 12-23 1행, 12-24 2행, 12-25 2행에 이어 **12-26 1행** → 4일 연속 중복은 깨졌다(최근 5일 중 3일 2행).

### 1-1. 실행 — `testexecution_c932fcfc-fdaa-43fe-b8e5-3f051108805d` (12,786 ms)

![Execution report 2026-12-26](rapidapi-healthcheck-exec-report-2026-12-26-row1.png)

Execution Report (Today at 11:05 AM · N. Virginia · ENVIRONMENT (none) · **EXECUTION TIME 12,786 ms** · Timeout setting 300000 ms):

| 순서 | 스텝 | 결과 | 시간 | 응답 |
|---|---|---|---:|---|
| 1 | `Http.get` (apiResponse) | 통과 | **12,500.04 ms** | **Got 200 - OK** `GET https://invoice-core-api.onrender.com/health` |
| 2 | `Http.get` (apiResponse2) | 통과 | **285.65 ms** | **Got 200 - OK** 같은 URL |
| 3 | `Assert.equals` (apiResponse2.status == "200") | **통과** | 0.02 ms | — |

1차 `Http.get` 응답 헤더 — `x-render-routing` 없음 = 502 아님:

![Row 1 first Http.get headers 2026-12-26](rapidapi-healthcheck-exec-report-2026-12-26-row1-headers.png)

| 헤더 | 값 | 뜻 |
|---|---|---|
| `date` | Sat, 26 Dec 2026 02:05:19 GMT | 11:05:19 KST (요청 ~11:05:06 → 기동 대기 12.5초) |
| `content-type` | `application/json` | JSON 200 |
| `rndr-id` | `4b7ec79d-545d-44d6` | Render 요청 ID |
| `x-render-origin-server` | `uvicorn` | Render 원본 서버 |
| `x-render-routing` | (없음) | 12-22·12-24 의 `no-deploy` 502 아님 |
| `cf-ray` | `a6fc84c4be59e3e3-IAD` | Cloudflare N. Virginia 경유 |

- 1차 요청이 502 없이 **12.5초 기다렸다 200** 을 받았다(12-23·12-25 와 같은 유형). 1회 재시도 플로우 자체는 그대로 남아 있고 오늘은 스텝 2가 0.29초의 정상 후속 호출로 쓰였다.

## 2. 중복 트리거 추이 — 오늘 1행으로 중단

| 날짜 | 11:05 scheduled 행 수 | 결과 |
|---|---:|---|
| 12-19 | 1 | Successful 13,510 ms |
| 12-20 | 1 | Successful 13,208 ms |
| 12-21 | 1 | Successful 14,294 ms |
| 12-22 | **2** | 1 Successful 15,277 ms · 1 Failed 716 ms (502) |
| 12-23 | 1 | Successful 16,841 ms (1차 200) |
| 12-24 | **2** | 둘 다 Successful (16,167·16,409 ms, 둘 다 1차 502→재시도 200) |
| 12-25 | **2** | 둘 다 Successful (14,850·14,596 ms, 둘 다 1차 200) |
| **12-26** | **1** | **Successful 12,786 ms (1차 200)** |

- 12-24 12:27 Schedule 화면에서 스케줄은 **1개(`Every 1 day`·N. Virginia·ON)** 임을 확인했고, 오늘도 설정을 만지지 않았다(변경 0).
- 12-25 16시 `T-347②` 초안 §5 의 권고 기준은 "12-26 11:05 이 또 2행이면(4일 중 4일) 새 0원 결재 `rq-doking3-rapidapi-support` 상정, 1행이면 초안 보관만"이었다. 오늘 **1행**이므로 **새 결재 상정 0** · 초안(`t347-rapidapi-dup-trigger-inquiry-draft-2026-12-25.md`) 보관만 유지 · 결재 요청 **6건 `blocked` 유지**.

## 3. Hub Listing — Health Check Status SUCCESS

![Hub Listing health check success 2026-12-26](rapidapi-hublisting-healthcheck-success-2026-12-26.png)

Studio → Hub Listing → General (11:19 KST, Health check 절):

- Health Check URL `https://invoice-core-api.onrender.com/health` (그대로)
- **Health Check Status: SUCCESS** · 툴팁 `Last health check test execution: 2026. 12. 26. 오전 11:05:19`
- Base URL `https://invoice-core-api.onrender.com` · Visibility Public 그대로 · Save/Discard 비활성(변경 없음).

## 4. 공개 리스팅 지표 — Test 58% → 63% (+5%p)

![Public listing metrics 2026-12-26](rapidapi-public-listing-metrics-plans-2026-12-26.png)

공개 리스팅(12-26 11:20 KST, 새로고침 후):

| 지표 | 12-25 11:22 | **12-26 11:20** | 변화 |
|---|---:|---:|---|
| Popularity | 8.8 | **8.8** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Latency | 810ms | **810ms** | 그대로 |
| **Test** | 58% | **63%** | **+5%p** |
| 평점 | 0 (0) | **0 (0)** | 그대로 |
| 구독자(Provider info) | 1 (BASIC) | **1 (BASIC)** | 그대로 |
| Pricing 플랜 | $0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO | **같음**(미승인) | 그대로 |

- **63% 는 14일 캘린더 롤링 모델과 맞는다(12/12 적중)**: 12-25 58% = 14/24. 하루 지나 창에서 12-12 Failed 1건이 빠지고 오늘 scheduled Successful 1건이 들어와 **15/24 = 62.5% → 63% 반올림**. 어제 전망치(1행 Successful 가정 62.5%)와 일치.
- Test 관측 이력: 12-11 64% → 12-13 53% → 12-16 45% → 12-18 39/44% → 12-19 42% → 12-20 42% → 12-22 35%→38% → 12-23 42% → 12-24 50% → 12-25 58% → **12-26 63%**.
- 첫 로드에서 Test 배지가 `N/A Test` 로 보였다가 새로고침 후 `63% Test` 로 표시됨(12-25 와 같은 비동기 로드 동작). 실측값은 63%.
- 남은 실패(창 14일 안): 12-13 2 · 12-14 1 · 12-15 1 · 12-16 1 · 12-17 2 · 12-18 1 · 12-22 1 = **9건**. 12-13 2건은 내일(12-27) 빠진다.
- 전망(매일 scheduled 1건 Successful 가정): 12-27 16/23=69.6% → 12-28 17/23=73.9% → 12-30 84% → 01-01 95.5% → 01-02 100%. 2행이면 성공이 더해져 조금 더 높다. (14일 캘린더 롤링 역산 가설 — 공식 산식은 비공개.)

## 5. 메일·결재 상태 (A-99·A-100)

- Gmail 12-26 오늘 4통: 09:53 Google 보안 알림·퀘이사존 데이터 공유, 09:54 Google 설정 완료(`SM-F966N`), 10:12 Amazon Fashion 광고. **10:21 이후 신규 0통**(최신 10:12). 도킹3 관련 심사·반려·정산·보안 변동 **0건**(09:53 Google 새 기기 로그인 알림은 12-26 10시 회차에서 별도 의견으로 이미 보고).
- NAVER INBOX 12-25 이후 5통: 12-25 00:52 금융결제원 · 16:18 토스뱅크 · 12-25 03:07 KST 라이엇게임즈 · 12-24 Microsoft 새 로그인 · 12-26 00:53 Google 보안 경고(같은 09:53 알림). **10:21 이후 신규 0통**. 도킹3 제품 변동 아님.
- `office/decisions/doking3.jsonl` 변동 없음(마지막 `d-1219-003`, 12-19). 결재 요청 **6건 `blocked` 유지**, **미승인 공개 수정 0건**.

## 6. 증거 파일 (전부 이 폴더 · 계정 헤더/아바타·Provider 사이드바 제거 크롭)

- `rapidapi-healthcheck-results-2026-12-26.png` — Results 표(Today 11:05 scheduled **1행** Successful 12,786 ms · 12-25 2행·12-24 2행·12-23 1행 이력)
- `rapidapi-healthcheck-exec-report-2026-12-26-row1.png` — 11:05 유일 실행 (1차 12,500.04 ms 200 · 2차 285.65 ms 200 · Assert 0.02 ms · 12,786 ms · ID `testexecution_c932fcfc-fdaa-43fe-b8e5-3f051108805d`)
- `rapidapi-healthcheck-exec-report-2026-12-26-row1-headers.png` — 1차 Http.get 200 응답 헤더(`x-render-routing` 없음 · `rndr-id: 4b7ec79d-545d-44d6` · date 02:05:19 GMT)
- `rapidapi-hublisting-healthcheck-success-2026-12-26.png` — Hub Listing Health Check Status SUCCESS(툴팁 2026. 12. 26. 오전 11:05:19)
- `rapidapi-public-listing-metrics-plans-2026-12-26.png` — 공개 리스팅 8.8 / 100% / 810ms / **63% Test** / 플랜 3줄
