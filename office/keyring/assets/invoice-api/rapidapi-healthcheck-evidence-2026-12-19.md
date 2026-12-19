# T-287 — 12-19 11:05 scheduled Health check·공개 지표 재측정 (2026-12-19)

3호 Invoice Core API 의 RapidAPI 공개 리스팅에서 **12-18 60초 타임아웃 수정(전 편 `rapidapi-healthcheck-evidence-2026-12-18.md`) 뒤 첫 scheduled 실행**인 12-19 11:05 Health check 결과와 공개 Test 점수 변화를 2026-12-19 11:16~11:17 KST 브라우저로 직접 실측한 기록이다.
캡처는 계정 헤더(워크스페이스 드롭다운·프로필 아바타)·Provider 정보 사이드바를 잘라낸 사본이라 화면 안에 실명·이메일·API 키·URL 슬러그가 없다(A-94·A-95). 공개 리스팅은 읽기만 했고 아무것도 수정하지 않았다.

## 1. 12-19 11:05 scheduled Health check — Successful 13,510 ms

![Healthcheck results 2026-12-19](rapidapi-healthcheck-results-2026-12-19.png)

Studio → Tests → API Healthcheck → Results (2026-12-19 11:16 KST):

| Created | Trigger | 결과 | Execution Time | 비고 |
|---|---|---|---:|---|
| **Today at 11:05 AM** | **scheduled** | **Successful** | **13,510 ms** | **60초 설정 뒤 첫 scheduled — 이전 매일 Failed** |
| Yesterday at 12:35 PM | manual | Successful | 17,511 ms | 12-18 콜드 실증(20분 무트래픽) |
| Yesterday at 12:14 PM | manual | Successful | 369 ms | 웜 |
| Yesterday at 11:54 AM | manual | Successful | 307 ms | 웜 |
| Yesterday at 11:51 AM | manual | Successful | 428 ms | 60초 저장 직후 첫 실행 |
| Yesterday at 11:05 AM | scheduled | Failed | 15,041 ms | 변경 전 (15,000ms 타임아웃) |
| Last Thursday at 11:05 AM | scheduled | Failed | 15,086 ms | 변경 전 |
| Last Thursday at 11:05 AM | scheduled | Failed | 15,066 ms | 변경 전 |
| Last Wednesday at 11:05 AM | scheduled | Failed | 15,101 ms | 변경 전 |
| Last Tuesday at 11:05 AM | scheduled | Failed | 15,064 ms | 변경 전 |

- 변경 전 6회 연속 scheduled 전부 **Failed 15,0xx ms** → 오늘 11:05 scheduled **Successful 13,510 ms**.
- 13,510 ms 는 옛 15,000ms 상한 안에 들지만, 60초 설정으로 스텝 타임아웃이 늘어난 뒤 scheduled 가 처음 통과한 실행이다(60초 설정이 실제로 걸린 직접 증거는 12-18 17,511ms 콜드 manual 실행).
- 실행 리포트: CREATED Today at 11:05 AM · ID `testexecution_530c272d-4a7d-4481-8c16-711bc3586f41` · TEST API Healthcheck · LOCATION N. Virginia · EXECUTION TIME **13,510ms** (Timeout setting 300000ms)
  - `Http.get` **13,509.70 ms** — Got 200 - OK response from GET https://invoice-core-api.onrender.com/health
  - `Assert.equals` 0.07 ms — apiResponse.status == "200"

![Execution report 2026-12-19](rapidapi-healthcheck-exec-report-2026-12-19.png)

## 2. Hub Listing → General — Health Check Status: SUCCESS

![Hub Listing health check SUCCESS 2026-12-19](rapidapi-hublisting-healthcheck-success-2026-12-19.png)

- Health Check URL: `https://invoice-core-api.onrender.com` + `/health`
- **Health Check Status: SUCCESS** — 상태 배지에 마우스를 올린 툴팁 **"Last health check test execution: 2026. 12. 19. 오전 11:05:06"** (위 11:05 scheduled 실행과 같은 시각).

## 3. 공개 리스팅 지표 (11:17 KST 실측)

![Public listing metrics and plans 2026-12-19](rapidapi-public-listing-metrics-plans-2026-12-19.png)

| 지표 | 12-18 14:16 | **12-19 11:17** | 변화 |
|---|---:|---:|---|
| Popularity | 8.8 | **8.8** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Latency | 810ms | **810ms** | 그대로 |
| Test | 44% | **42%** | **-2%p** |
| 평점 | 0 | 0 | 그대로 |
| Health Check Status (Studio) | SUCCESS | **SUCCESS** | 유지 |

- Test 점수 이력: 12-11 64% → 12-13 53% → 12-16 45% → 12-18 12:04 39% → 12-18 14:16 44% → **12-19 11:17 42%**.
  - 12-18 오전 Test 실패 응답(타임아웃 15초 시절)이 점수 창에 남아 소폭 하락한 것으로 보이며, 원인 귀속은 추정이다(점수 산식은 RapidAPI 비공개).
- Pricing 플랜: **$0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO ⭐️** — 3줄 그대로(변경 없음).
- 구독자(Provider info): 1 (BASIC) — 그대로.
- 공개 Docs 콜드스타트 문단은 12-18 저장본 그대로("about 12–17 s … health check … 60 s timeout").

## 4. 승인 대기 공개 변경 — 이번에도 실행하지 않음

`rq-doking3-deprecatedplan` 두 건은 승인 전이므로 그대로 두었다(공개 리스팅에서 `$0.00 BASIC Deprecated` 플랜이 여전히 노출됨을 확인).
1. Studio → Monetize 의 `$0 BASIC Deprecated` 플랜 삭제
2. 리스팅 설명 첫 문단에 "무료 인스턴스라 첫 응답이 최대 20초 걸릴 수 있다" 안내 추가

## 5. 증거 파일

- `rapidapi-healthcheck-results-2026-12-19.png` — Results 표 (오늘 11:05 scheduled Successful 13,510ms 부터 10행)
- `rapidapi-healthcheck-exec-report-2026-12-19.png` — 실행 리포트 (Success, 13,510ms, Http.get 13,509.70ms 200 OK, Assert 통과)
- `rapidapi-hublisting-healthcheck-success-2026-12-19.png` — Hub Listing Health Check Status SUCCESS + 툴팁 11:05:06
- `rapidapi-public-listing-metrics-plans-2026-12-19.png` — 공개 리스팅 8.8·100%·810ms·42% Test + 3개 플랜
