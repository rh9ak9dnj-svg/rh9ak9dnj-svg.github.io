# T-375 — 12-29 11:05 scheduled Health check **1행 Successful 13,818 ms**(1차 200·502 없음) · 중복 트리거 재발 없음(4일 연속 1행) · Hub Listing Health SUCCESS · 공개 Test **78%** (18/23) (2026-12-29)

2026-12-29 11:15~11:20 KST, 원격 브라우저(Chrome, exit KR, 기존 로그인 세션)로 RapidAPI Studio → Invoice Core API → Tests → Results / Hub Listing → General, 그리고 공개 리스팅을 확인했다. 11:15 회차의 일회성 점검이다(정기 48h 회차는 12-30 11:43).

## 1. 12-29 11:05 scheduled Health check [확정 — Studio Results·Execution Report]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled 1행만** · complete · (none) · N. Virginia (어제 1행·전날 1행) |
| 결과 | **Successful · 13,818 ms** · 실행 ID `testexecution_cd2de10a-2c0d-42a3-9c29-b1216ca77dd9` (Timeout 300,000 ms) |
| 스텝 1 | `Http.get` **13,494.22 ms — 200 OK** · GET `https://invoice-core-api.onrender.com/health` |
| 스텝 1 응답 헤더 | `date: Tue, 29 Dec 2026 02:05:23 GMT` · `content-type: application/json` · `rndr-id: e869a5b6-3509-4167` · `server: cloudflare` · `x-render-origin-server: uvicorn` · `cf-ray: a7153cf8bd7cd63c-IAD` · **`x-render-routing` 없음** · **502 없음** |
| 스텝 2 | `Http.get` **323.53 ms — 200 OK** (같은 GET /health) |
| 스텝 3 | `Assert.equals` **0.02 ms** — `apiResponse2.status == "200"` 통과 |
| Hub Listing → General → Health Check Status | **SUCCESS** · 툴팁 `Last health check test execution: 2026. 12. 29. 오전 11:05:23` · Health Check URL `/health` · Save/Discard 비활성(미저장 변경 0) |
| Schedule | 설정 편집·변경 0 (12-28 확인 `Every 1440 minutes` 1개 그대로) |

- **행 수 = 1행**: Results 표에서 `Today at 11:05 AM` 은 **1행**뿐이고 다음 행은 `Yesterday at 11:05 AM`(Successful 13,835 ms)이다. 12-26·12-27·12-28·12-29 **4일 연속 1행** — 12-22·24·25 사흘 연속이던 2행 중복은 재발하지 않았다.
- 첫 호출은 **502 없이 13.5초 대기 뒤 200**(12-23·12-25·12-26·12-27·12-28 과 같은 유형의 콜드 웨이크). 재시도 스텝은 쓰이지 않았다(스텝 2는 0.32초 정상 후속 호출).
- 이번 확인에서 아무것도 저장하지 않았다(공개 리스팅·Docs·테스트 플로우·스케줄 수정 0).

## 2. 공개 리스팅 지표 [확정 — 11:19 KST 화면]

| 지표 | 12-28 11:50 | **12-29 11:19** | 변화 |
|---|---:|---:|---:|
| **Test 배지** | 74% | **78%** | **+4%p** |
| Latency | 580 ms | **562 ms** | −18 ms |
| Service Level | 100% | **100%** | 그대로 |
| Popularity | 8.8 | **8.8** | 그대로 |
| 평점 | 0 (0) | **0 (0)** | 그대로 |

- 플랜 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO` 그대로(수정 0) · 구독자 1(BASIC) · Provider info 의 Product Website 링크는 `https://invoice-core-api.onrender.com`.
- **14일 캘린더 롤링 가설 적중(16/16)**: 12-28 17/23 에서 12-15 Failed 1건이 창을 떠나고(22건) 오늘 Successful 1건이 들어와(23건) **18/23 = 78.26% → 배지 78%**. 실측 78% 와 일치한다.
- **정정(§12 예고)**: 12-28 문서가 예고한 "12-29 1행 성공 가정 18/22 = 81.8% → 82%"는 분모에 당일 새 실행 1건(+1)을 넣지 않은 계산 오류다(12-28 정정 메모와 같은 유형). 올바른 기대값은 **18/23 = 78.3% → 78%** 이고 실측이 그 값이다. 12-15 실패가 빠진 17/22 에 오늘 성공이 더해진 것이 아니다 — 17/22 가 아니라 (17)/(22) 뒤 +1/+1 → 18/23.
- 남은 실패(14일 창 안) 5건: 12-16 1 · 12-17 2 · 12-18 1 · 12-22 1.
- **내일(12-30) 1행 Successful 가정**: 12-16 Failed 1건 창 이탈 → 18/22, 당일 성공 1건 진입 → **19/23 = 82.6% → 배지 83%**. 참고: 12-30 이 2행 모두 Successful 이면 20/24 = 83.3% → 역시 83% 라 배지 숫자만으로는 1행·2행을 구분할 수 없다(행 수는 Studio Results 로 확인해야 한다). 2행 중 1행이 실패하면 19/24 = 79.2% → 79%.

## 3. 판정 — 중복 트리거 「해소」 유지 · 지원 문의 상정 0

- 12-26·27·28·29 **4일 연속 1행** → tracker `§11` 의 「해소」 판정 유지. `T-347` 문의 초안은 **발송 없이 보관**, 새 `rq-doking3-rapidapi-support` 상정 **0**, `requests 7` 유지.
- 스케줄·공개 리스팅·Docs·테스트 플로우 **수정 0건**. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm`·`rq-doking3-wonback-edge` 미승인 유지(decisions 신규 0, 마지막 `d-1219-003`).
- `T-375` done 마감(작업 커밋 뒤 ack 갱신).

## 4. 증거 파일 (A-95·A-98 — 상단 계정 헤더·아바타·Provider 이름 잘라 저장)

| 파일 | 내용 | 크기·md5 |
|---|---|---|
| `rapidapi-healthcheck-results-2026-12-29.png` | Results 표 — Today at 11:05 AM 1행 Successful 13,818 ms(아래 어제 1행·일요일 1행 등 인접 행 포함) | 331,721B · `e6f34362df0194c6ef0d155f01a40844` |
| `rapidapi-healthcheck-exec-report-2026-12-29-steps.png` | Execution Report — 실행 ID·13,818 ms·스텝 1 Http.get 13,494.22 ms 200 OK·응답 헤더(502 없음·x-render-routing 없음)·스텝 2 323.53 ms·스텝 3 Assert.equals 0.02 ms | 194,211B · `a794c677188004d80d49982fcce85519` |
| `rapidapi-hublisting-healthcheck-success-2026-12-29.png` | Hub Listing General — Health Check Status SUCCESS·툴팁 `2026. 12. 29. 오전 11:05:23`·Health Check URL `/health`·Save/Discard 비활성 | 101,023B · `1591c80135880a45a72c29165f1d5d8d` |
| `rapidapi-public-listing-metrics-plans-2026-12-29.png` | 공개 리스팅 — `78% Test`·8.8 Popularity·100% Service Level·562ms Latency·평점 0·플랜 3줄 | 80,174B · `ad9a12621d3f70ced5de700c932606b6` |

## 5. 다음에 이어서 할 일

1. 12-30 11:43 48h 회차: 12-30 11:05 scheduled(1행 Successful 가정 19/23 = 82.6% → 83%)·1호 SnapCode 12-23~12-30 정리 판정 구간 마지막 수치·미승인 결재 7건 확인.
2. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm`·`rq-doking3-wonback-edge`(12-29 18:30 검수) 승인/권한이 오면 해당 실행.
