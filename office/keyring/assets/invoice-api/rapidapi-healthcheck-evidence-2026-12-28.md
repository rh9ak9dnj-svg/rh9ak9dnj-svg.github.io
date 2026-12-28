# T-367 — 12-28 11:05 scheduled Health check **1행 Successful 13,835 ms**(1차 200·502 없음) · 중복 트리거 재발 없음(3일 연속 1행) · Hub Listing Health SUCCESS · 공개 Test **74%** (17/23) (2026-12-28)

2026-12-28 11:45~11:52 KST, 원격 브라우저(Chrome, exit KR, 기존 로그인 세션)로 RapidAPI Studio → Invoice Core API → Tests → Results / Hub Listing → General, 그리고 공개 리스팅을 확인했다. 오전 10:00 회차(T-367)에서 11:43 48h 회차로 넘긴 항목이다.

## 1. 12-28 11:05 scheduled Health check [확정 — Studio Results·Execution Report]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled 1행만** · complete · (none) · N. Virginia (어제 1행·토요일 1행) |
| 결과 | **Successful · 13,835 ms** · 실행 ID `testexecution_d9f52d44-fdb4-4e31-a1ba-590dd3876f48` (Timeout 300,000 ms) |
| 스텝 1 | `Http.get` **13,504.86 ms — 200 OK** · GET `https://invoice-core-api.onrender.com/health` |
| 스텝 1 응답 헤더 | `date: Mon, 28 Dec 2026 02:05:22 GMT` · `rndr-id: 3c8a0e4c-cd0f-4fcd` · `x-render-origin-server: uvicorn` · `cf-ray: a70cff90c9478269-IAD` · **`x-render-routing` 없음** · **502 없음** |
| 스텝 2 | `Http.get` **329.11 ms — 200 OK** (같은 GET /health) |
| 스텝 3 | `Assert.equals` **0.01 ms** — `apiResponse2.status == "200"` 통과 |
| Hub Listing → General → Health Check Status | **SUCCESS** · `Last health check test execution: 2026. 12. 28. 오전 11:05:22` (툴팁) |
| Tests 표의 Schedule | `Every 1440 minutes` (1개 그대로 — 오늘 설정 편집·변경 0) |

- **행 수 = 1행**: Results 표에서 `Today at 11:05 AM` 은 **1행**뿐이고 다음 행은 `Yesterday at 11:05 AM`(Successful 12,767 ms)이다. 12-26·12-27·12-28 **3일 연속 1행** — 12-22·24·25 사흘 연속이던 2행 중복은 재발하지 않았다.
- 첫 호출은 **502 없이 13.5초 대기 뒤 200**(12-23·12-25·12-26·12-27 과 같은 유형의 콜드 웨이크). 재시도 스텝은 쓰이지 않았다(스텝 2는 0.33초 정상 후속 호출).
- Hub Listing General 의 Save/Discard 는 비활성(미저장 변경 0) — 이번 확인에서 아무것도 저장하지 않았다.

## 2. 공개 리스팅 지표 [확정 — 11:50 KST 화면]

| 지표 | 12-27 12:45 | **12-28 11:50** | 변화 |
|---|---:|---:|---:|
| **Test 배지** | 70% | **74%** | **+4%p** |
| Latency | 580 ms | **580 ms** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Popularity | 8.8 | **8.8** | 그대로 |
| 평점 | 0 (0) | **0 (0)** | 그대로 |

- 플랜 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO` 그대로(수정 0) · 구독자 1(BASIC — 대표님 계정) · Provider info 의 Product Website 링크는 `https://invoice-core-api.onrender.com`.
- **14일 캘린더 롤링 가설 15/15 적중**: 12-27 문서의 정정 전망(12-28 1행 Successful 가정 **17/23 = 73.9% → 74%**)과 실측 74% 가 일치한다. 12-14 Failed 1건이 창을 떠나고 오늘 Successful 1건이 들어와 분모가 `23 − 1 + 1 = 23`.
- 남은 실패(14일 창 안) 6건: 12-15 1 · 12-16 1 · 12-17 2 · 12-18 1 · 12-22 1. 내일(12-29) 12-15 1건이 창을 떠난다(1행 Successful 가정 **18/22 = 81.8% → 82%**).

## 3. 판정 — 중복 트리거 「해소」 유지 · 지원 문의 상정 0

- 12-26·27·28 **3일 연속 1행** → tracker `§11` 의 「해소」 판정 유지. `T-347` 문의 초안은 **발송 없이 보관**, 새 `rq-doking3-rapidapi-support` 상정 **0**, `requests 7` 유지.
- 스케줄·공개 리스팅·Docs·테스트 플로우 **수정 0건**. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm` 미승인 유지.
- `T-367` done 마감(작업 커밋 뒤 ack 갱신).

## 4. 증거 파일 (A-95·A-98 — 상단 계정 헤더·아바타·Provider 이름 잘라 저장)

| 파일 | 내용 | 크기·md5 |
|---|---|---|
| `rapidapi-healthcheck-results-2026-12-28.png` | Results 표 — Today at 11:05 AM 1행 Successful 13,835 ms(아래 어제 1행·토요일 1행 등 인접 행 포함) | 148,636B · `f7e802984e3812f02d448ef5e34a8902` |
| `rapidapi-healthcheck-exec-report-2026-12-28-steps.png` | Execution Report — 실행 ID·13,835 ms·스텝 1 Http.get 13,504.86 ms 200 OK·응답 헤더·스텝 2 329.11 ms·스텝 3 Assert.equals 0.01 ms | 186,854B · `7f92f85326ced2c6a158d00de3481f26` |
| `rapidapi-hublisting-healthcheck-success-2026-12-28.png` | Hub Listing General — Health Check Status SUCCESS·툴팁 `2026. 12. 28. 오전 11:05:22`·Health Check URL `/health` | 95,890B · `6ed38c30f54591007dc423b19b63e720` |
| `rapidapi-public-listing-metrics-plans-2026-12-28.png` | 공개 리스팅 — `74% Test`·8.8 Popularity·100% Service Level·580ms Latency·평점 0·플랜 3줄 | 59,143B · `0e4e62d520f5bb990fce63adf6558bd4` |

## 5. 다음에 이어서 할 일

1. 12-29 11:05 scheduled: 1행 Successful 이면 Test 82%(18/22), 2행이면 재점검.
2. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm` 승인/권한이 오면 공개 요금표·첫 문단 수정과 keepalive workflow 커밋 실행.
3. 12-30 48h 회차: 1호 SnapCode 12-23~12-30 정리 판정 구간 마지막 수치(내려받기·설치·평점·결제 0)와 미승인 결재 7건 확인.
