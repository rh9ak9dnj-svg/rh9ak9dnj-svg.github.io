# T-355·T-359·T-363 — 12-27 11:05 scheduled Health check **1행 Successful 12,767 ms**(1차 200·502 없음) · 중복 트리거 **해소** · Hub Listing Health SUCCESS · 공개 Test 70% (2026-12-27)

2026-12-27 11:15~11:58 KST 에는 원격 브라우저 프록시 `ERR_TUNNEL_CONNECTION_FAILED`(27회)로 RapidAPI Studio 확인이 막혀 판정을 보류했었다(아래 §4, `T-359` in_progress). 같은 날 **12:41:09 beat** 뒤 **12:43~12:45 KST** 원격 브라우저(검수자 12:20 `example.com` 정상 로드로 터널 복구 확인)로 RapidAPI Studio → Tests → API Healthcheck → Results 를 다시 열어 확정했다.

## 1. 12-27 11:05 scheduled Health check [확정 — Studio Results·Execution Report]

| 항목 | 실측값 |
|---|---|
| 실행 | Today at 11:05 AM · **scheduled 1행만** · complete · (none) · N. Virginia |
| 결과 | **Successful · 12,767 ms** · 실행 ID `testexecution_d0304421-a93c-4c43-8e84-1a9c3a440a26` (Timeout 300,000 ms) |
| 스텝 1 | `Http.get` **12,507.42 ms — 200 OK** · GET `https://invoice-core-api.onrender.com/health` |
| 스텝 1 응답 헤더 | `date: Sun, 27 Dec 2026 02:05:20 GMT` · `rndr-id: 7bc8f462-a9d7-4d10` · `x-render-origin-server: uvicorn` · `cf-ray: a704c22cdc078e06-IAD` · **`x-render-routing` 없음** · **502 없음** |
| 스텝 2 | `Http.get` **258.55 ms — 200 OK** (같은 GET /health) |
| 스텝 3 | `Assert.equals` **0.01 ms** — `apiResponse2.status == "200"` 통과 |
| Hub Listing → General → Health Check Status | **SUCCESS** · `Last health check test execution: 2026. 12. 27. 오전 11:05:20` |
| Schedule | 변경 0 (12-24 12:27 확인 그대로 1개 · 오늘 설정 조회·변경 0) |

- **행 수 = 1행**: Results 표에서 `Today at 11:05 AM` 행은 **1행**뿐이고 다음 행은 `Yesterday at 11:05 AM`(1행·12,786 ms)이다. 12-22·24·25 사흘 연속이던 2행 중복이 12-26·12-27 **2일 연속 1행**이다.
- 첫 호출은 **502 없이 12.5초 대기 뒤 200** — 12-23·12-25·12-26 과 같은 유형(콜드 웨이크). `x-render-routing` 리다이렉트 헤더 없이 `x-render-origin-server: uvicorn`·`rndr-id` 로 직접 응답. 재시도 스텝은 쓰이지 않았다(스텝 2는 0.26초 정상 후속 호출).

## 2. 공개 리스팅 지표 [확정 — 원격 브라우저 12:45 KST 화면 + 리스팅 HTML score]

| 지표 | 12-26 11:20 | **12-27 12:45** | 변화 |
|---|---:|---:|---:|
| **Test 배지** | 63% | **70%** | **+7%p** |
| Latency | 810 ms | **580 ms** | −230 ms |
| Service Level | 100% | **100%** | 그대로 |
| Popularity | 8.8 | **8.8** | 그대로 |

- **`70% Test` 배지를 공개 리스팅 화면에서 직접 확인**했다(클라이언트 렌더 배지). 플랜은 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO` 그대로 — 수정 0.
- 14일 캘린더 롤링 가설 **13/13 적중**: 12-26 문서의 전망 "내일(12-27) 12-13 2건이 창을 떠나고 1행 Successful 이면 16/23 = 69.6% → 70%" 와 실측 70% 가 일치한다. 이는 오늘 실행이 **1행**이고 성공했음을 공개 점수로도 뒷받침한다(2행이면 17/23·18/23 → 74~78%대).
- 11:21~11:58 HTML `score.avgSuccessRate` 가 68 이었던 것은 갱신 전 값으로 보인다 — 12:45 배지 **70%** 가 최종 표시값이다.
- 남은 실패(14일 창 안) 7건: 12-14 1 · 12-15 1 · 12-16 1 · 12-17 2 · 12-18 1 · 12-22 1. 내일(12-28) 12-14 1건이 창을 떠난다(1행 Successful 가정 17/22 = 77.3%).

## 3. 판정 — 중복 트리거 **해소** (1행 유지 · 재발 없음)

- **1행 유지 → `rapidapi-test-recovery-tracker-2026-12-19.md` `§11` 을 「해소」로 닫았다.**
- **T-347 문의 초안은 발송 없이 보관**: `t347-rapidapi-dup-trigger-inquiry-draft-2026-12-25.md` · Drive `1vdNI0XepMftkDrYywjQJ3fjViJynT1b9` 그대로. **새 `rq-doking3-rapidapi-support` 상정 0 · `requests 7` 유지.**
- 스케줄·공개 리스팅·Docs·테스트 플로우 **수정 0건**. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm` 미승인 유지.
- **`T-355`·`T-359`·`T-363` done 마감**(작업 커밋 뒤 ack 갱신).

## 4. 11:15~11:58 원격 브라우저 장애 기록 (해소 전 · 이력)

- 11:17~11:58 KST 사이 `https://rapidapi.com/studio` 등 27회 시도(새 탭 1회·`browser_close` 후 새 세션 2회 포함) → 전부 `ERR_TUNNEL_CONNECTION_FAILED`. `example.com` 도 같은 터널 오류, 셸 직접 HTTPS 는 정상(`rapidapi.com` 200·`invoice-core-api.onrender.com/health` 200).
- 그때는 Studio·Hub Listing·배지 캡처 0장, 공개 리스팅 HTML `score` 직접 조회 4회(11:21·11:23·11:49·11:58)로 Test 68·Latency 580·SL 100·Pop 8.8 만 확인 → 행 수를 가릴 수 없어 **판정 보류·`T-355`·`T-359` in_progress**(근거 없는 완료 금지, `b36d90e`·`fbbd8ef`).
- 12:20 검수자가 원격 브라우저 `example.com` 정상 로드 확인 → 12:43 재시도에서 Studio 정상 진입(§1~§2).

## 5. 12-28 48시간 업데이트 사전 점검 1줄 (오늘 투자 0·공개 수정 0)

준비 메모: `office/keyring/assets/t363-48h-prep-2026-12-27.md` · 다음 48h 자동 회차 `next_run_at 2026-12-28 11:43 KST`.

| 제품 | 잔여 항목 (1줄) |
| --- | --- |
| **3호** Invoice Core API | `rq-doking3-deprecatedplan`($0 BASIC Deprecated 플랜 삭제 + 첫 문단 20초 안내)·`rq-doking3-wfperm`(keepalive 5분 workflow — App `workflows` 권한 1회) 승인·권한 대기. 11:05 1행 Successful·Test 70% 로 회복 확인, 오늘 수정 0 |
| **5호** WonBack | `rq-doking3-guide-boost`·`rq-doking3-serp-ctr`·`rq-doking3-wonback-edge`(12-28 마감) 미승인. GSC 12-27 3개월 2·97·2.1%·11.7 / 7일 1·14·7.1%·7.9 / 색인 10/1·guide 미색인, 오늘 공개 수정 0 |
| **1호** SnapCode Studio | 12-23~12-30 정리 판정 구간 — 12-26 내려받기 143·설치 12·v0.3.3·평점 0·순위 2/50·1/50·3/50·40/50, 추가 투자 0·`rq-doking3-wfperm` blocker |
| **2호** LocaleProof Pro | verify 162/162·claims 41·oneclick zip↔dist md5 3/3·Polar $19 200 — 잔여는 대표님 데스크톱 30분 실기·20초 GIF·Community 게시(2FA) (`rq-doking3-pa06` blocked), 오늘 투자 0 |

## 6. 메일·결재 상태 (A-99·A-100, 12:41~12:46 KST)

- Gmail `in:anywhere after:2026/12/27` **0통**. `after:2026/12/26` 10통(12-26 09:54 Google 설정·10:12 Amazon Fashion·AliExpress 4·Agoda 1·윙잇 1 포함) — 전부 광고·안내이고 도킹3 제품 심사·반려·정산·보안 변동 **0건**.
- NAVER INBOX 12-26 이후 2통(Brawl Stars 프로모션 12-27 09:46 KST·Google 보안 경고 12-26 09:53 KST — 직전 회차 확인분). Junk 2통(교보문고 광고 12-26 07:25 KST·**옥션 광고 12-27 12:05 KST 신규 1통**) — 도킹3 제품 변동 아님.
- `office/decisions/doking3.jsonl` 변동 없음(마지막 `d-1219-003`, 12-19). `rq-doking3-serp-ctr`·`rq-doking3-guide-boost`·`rq-doking3-wonback-edge` 포함 결재 7건 **미승인 유지** → 공개 수정·색인 요청·초안 발송 **0**.

## 7. 증거 파일 (A-95·A-98 — 상단 계정 헤더·Provider 정보 잘라 저장)

| 파일 | 내용 | 크기·md5 |
|---|---|---|
| `rapidapi-healthcheck-results-2026-12-27.png` | Results 표 — Today at 11:05 AM 1행 Successful 12,767 ms(어제 1행·12-25 2행 등 인접 행 포함) | 155,236B · `ccdc8d439bccde573f67e4ca637ba1c3` |
| `rapidapi-healthcheck-exec-report-2026-12-27-row1-headers.png` | Execution Report — 실행 ID·12,767 ms·스텝 1 Http.get 12,507.42 ms 200 OK·응답 헤더 | 93,780B · `ca0d6b45ac18735dccae070c16aeb4cf` |
| `rapidapi-healthcheck-exec-report-2026-12-27-row1-steps.png` | Execution Report 하단 — 스텝 2 Http.get 258.55 ms·스텝 3 Assert.equals 0.01 ms | 52,669B · `89febc5d996dab04ad2d927178455804` |
| `rapidapi-hublisting-healthcheck-success-2026-12-27.png` | Hub Listing General — Health Check Status SUCCESS·`Last health check test execution: 2026. 12. 27. 오전 11:05:20` | 36,865B · `1e46b3e1d586dbf22189c9a9d9031d64` |
| `rapidapi-public-listing-metrics-plans-2026-12-27.png` | 공개 리스팅 — `70% Test` 배지·8.8 Popularity·100% Service Level·580ms Latency·플랜 3줄 | 24,452B · `7375b68b98418a2efbbf2147facb8801` |

## 8. 다음에 이어서 할 일

1. **12-28 11:05 scheduled**: 1행·Successful 인지 확인해 tracker §12 에 잇는다(1행 가정 Test 77%, 12-14 1건 창 이탈). 2행이면 §11 해소 판정을 재점검하고 `rq-doking3-rapidapi-support` 상정 여부를 다시 판단.
2. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm` 승인/권한이 오면 각각 공개 요금표·첫 문단 수정, keepalive workflow 커밋을 실행하고 라이브로 확인.
3. 12-28 11:43 48h 회차: `rq-doking3-wonback-edge`(마감 12-28) 등 미승인 7건의 결정이 붙었는지 먼저 확인.
