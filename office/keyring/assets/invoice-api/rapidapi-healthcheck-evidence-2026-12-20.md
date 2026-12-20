# T-296② — 12-20 11:05 scheduled Health check·공개 지표 재측정 (2026-12-20)

3호 Invoice Core API 의 RapidAPI **12-20 11:05 scheduled Health check** 결과와 공개 Test 점수 변화를 2026-12-20 11:16~11:18 KST 브라우저로 직접 실측한 기록이다(60초 타임아웃 수정 뒤 두 번째 scheduled). `Test` 실행을 수동으로 돌리지 않고 예정 실행 결과만 읽었으며, 공개 리스팅·Studio 어디도 수정하지 않았다.
캡처는 계정 헤더(워크스페이스 드롭다운·프로필 아바타)·Provider 정보 사이드바(실명·아바타)·바깥 사이드바를 잘라낸 사본이라 화면 안에 실명·이메일·API 키·URL 슬러그가 없다(A-94·A-95·A-98).

## 1. 12-20 11:05 scheduled Health check — Successful 13,208 ms

![Healthcheck results 2026-12-20](rapidapi-healthcheck-results-2026-12-20.png)

Studio → Tests → API Healthcheck → Results (2026-12-20 11:17 KST):

| Created | Trigger | 결과 | Execution Time | 비고 |
|---|---|---|---:|---|
| **Today at 11:05 AM** | **scheduled** | **Successful** | **13,208 ms** | **60초 설정 뒤 2번째 scheduled — 연속 Successful** |
| Yesterday at 11:05 AM | scheduled | Successful | 13,510 ms | 12-19 재측정 |
| Last Friday at 12:35 PM | manual | Successful | 17,511 ms | 12-18 콜드 실증 |
| Last Friday at 12:14 PM | manual | Successful | 369 ms | 웜 |
| Last Friday at 11:54 AM | manual | Successful | 307 ms | 웜 |
| Last Friday at 11:51 AM | manual | Successful | 428 ms | 60초 저장 직후 첫 실행 |
| Last Friday at 11:05 AM | scheduled | Failed | 15,041 ms | 변경 전 (15,000ms 타임아웃) |
| Last Thursday at 11:05 AM | scheduled | Failed | 15,066 ms | 변경 전 |
| Last Thursday at 11:05 AM | scheduled | Failed | 15,086 ms | 변경 전 |
| Last Wednesday at 11:05 AM | scheduled | Failed | 15,101 ms | 변경 전 |

- 12-18 11:05 이후 scheduled 는 **12-19 13,510ms · 12-20 13,208ms 연속 Successful**(2/2).
- 실행 리포트: CREATED Today at 11:05 AM · ID `testexecution_658acf5b-9b2e-4719-9833-7caa2ccd981c` · TEST API Healthcheck · LOCATION N. Virginia · EXECUTION TIME **13,208ms** (Timeout setting 300000ms)
  - `Http.get` **13,207.95 ms** — Got 200 - OK response from GET https://invoice-core-api.onrender.com/health
  - `Assert.equals` 0.01 ms — apiResponse.status == "200"

![Execution report 2026-12-20](rapidapi-healthcheck-exec-report-2026-12-20.png)

## 2. Hub Listing → General — Health Check Status: SUCCESS

![Hub Listing health check SUCCESS 2026-12-20](rapidapi-hublisting-healthcheck-success-2026-12-20.png)

- Health Check URL: `https://invoice-core-api.onrender.com` + `/health`
- **Health Check Status: SUCCESS** — 상태 배지 툴팁 **"Last health check test execution: 2026. 12. 20. 오전 11:05:10"** (위 11:05 scheduled 실행과 같은 시각).

## 3. 공개 리스팅 지표 (11:18 KST 실측)

![Public listing metrics and plans 2026-12-20](rapidapi-public-listing-metrics-plans-2026-12-20.png)

| 지표 | 12-19 11:17 | **12-20 11:18** | 변화 |
|---|---:|---:|---|
| Popularity | 8.8 | **8.8** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Latency | 810ms | **810ms** | 그대로 |
| Test | 42% | **42%** | **변동 없음 (0%p)** |
| 평점 | 0 | 0 (0) | 그대로 |
| Health Check Status (Studio) | SUCCESS | **SUCCESS** | 유지 |

- Test 점수 이력: 12-11 64% → 12-13 53% → 12-16 45% → 12-18 12:04 39% → 12-18 14:16 44% → 12-19 11:17 42% → **12-20 11:18 42%**.
- 트래커(`rapidapi-test-recovery-tracker-2026-12-19.md`) §2의 "최근 14일 롤링 성공률" 가설 기대값: **12-20 = 42% (10/24)** — 실측 **42%** 와 일치(가설 적중 7/7). 12-06 성공이 창에서 빠지고 12-20 scheduled 성공이 들어와 분자가 그대로 10이다.
- Pricing 플랜: **$0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO ⭐️** — 3줄 그대로(변경 없음, `rq-doking3-deprecatedplan` 승인 전이라 그대로 둠).
- 구독자(Provider info): 1 (BASIC) — 그대로.

## 4. 승인 대기 공개 변경 — 이번에도 실행하지 않음

`rq-doking3-deprecatedplan` 두 건은 승인 전이므로 그대로 두었다(공개 리스팅에서 `$0.00 BASIC Deprecated` 플랜이 여전히 노출됨을 확인).
1. Studio → Monetize 의 `$0 BASIC Deprecated` 플랜 삭제
2. 리스팅 설명 첫 문단에 "무료 인스턴스라 첫 응답이 최대 20초 걸릴 수 있다" 안내 추가

## 5. 증거 파일

- `rapidapi-healthcheck-results-2026-12-20.png` — Results 표 (오늘 11:05 scheduled Successful 13,208ms 부터 10행)
- `rapidapi-healthcheck-exec-report-2026-12-20.png` — 실행 리포트 (Success, 13,208ms, Http.get 13,207.95ms 200 OK, Assert 통과, 실행 ID)
- `rapidapi-hublisting-healthcheck-success-2026-12-20.png` — Hub Listing Health Check Status SUCCESS + 툴팁 11:05:10
- `rapidapi-public-listing-metrics-plans-2026-12-20.png` — 공개 리스팅 8.8·100%·810ms·42% Test + 3개 플랜
- 추적표 갱신: `rapidapi-test-recovery-tracker-2026-12-19.md` §5
