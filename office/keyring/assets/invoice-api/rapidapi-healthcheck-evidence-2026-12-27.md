# T-355②·T-359② — 12-27 11:05 scheduled Health check **미확인**(원격 브라우저 프록시 장애) · 공개 리스팅 직접 조회 Test 68% (2026-12-27)

2026-12-27 11:15~11:58 KST, 3호 Invoice Core API 의 RapidAPI **12-27 11:05 scheduled Health check 실행 이력(행 수·각 행 결과·소요 ms·1차 502 여부)** 을 확인하려 했으나 **원격 브라우저가 전 사이트에 대해 `ERR_TUNNEL_CONNECTION_FAILED`** 로 막혀 Studio 에 들어가지 못했다. RapidAPI Studio 는 로그인 세션이 원격 브라우저 프로필에만 있어 셸·직접 HTTPS 로는 대체 경로가 없다(로그인 방식 google, vault 에 비밀번호 없음).

그래서 **중복 트리거 해소/재발 판정은 보류**한다. 근거 없는 완료 금지(A-92)에 따라 `T-355`·`T-359` 는 `done` 으로 닫지 않았고, 새 결재 상정 0(`requests 7` 유지)·T-347 문의 초안 발송 0·공개 수정 0·스케줄 변경 0이다.

## 1. 원격 브라우저 장애 기록

- 11:17~11:58 KST 사이 `https://rapidapi.com/studio` 를 포함해 27회 열람 시도(새 탭 1회·`browser_close` 후 새 세션 2회 포함) → 전부 `ERR_TUNNEL_CONNECTION_FAILED` (크롬 오류 화면 "사이트에 연결할 수 없음").
- 사이트 특정 장애가 아님을 확인: `https://rapidapi.com/`·`https://example.com/` 도 같은 터널 오류, `http://example.com/` 은 프록시가 `HTTP ERROR 502`, `https://www.google.com/` 은 `ERR_CONNECTION_CLOSED`.
- 셸에서의 직접 HTTPS 는 정상이었다: `https://rapidapi.com/<provider>/api/invoice-core-api` 200(287KB), `https://invoice-core-api.onrender.com/health` 200(0.19초). → 막힌 것은 원격 브라우저의 네트워크 경로뿐.
- 원격 브라우저가 막혀 **캡처(A-95·A-98 마스킹/크롭)는 한 장도 얻지 못했다.** Studio Results·Execution Report·Hub Listing General·공개 리스팅 화면 캡처 전부 없음.

## 2. 확인한 것 — 공개 리스팅 HTML 내 score 객체 (직접 HTTPS 조회, 로그인 없음)

공개 리스팅 HTML(Next.js 응답)의 `score` 객체를 11:21:34·11:23:48·11:49:02·11:58:03 KST 네 번 조회해 동일함을 확인했다(셸 curl, HTTP 200).

```
"score":{"avgServiceLevel":100,"avgLatency":580,"avgSuccessRate":68,"popularityScore":8.8}
```

| 지표 | 12-26 11:20 (전일 문서) | **12-27 11:21~11:58 (직접 조회 4회)** | 변화 |
|---|---:|---:|---:|
| Popularity (`popularityScore`) | 8.8 | **8.8** | 그대로 |
| Service Level (`avgServiceLevel`) | 100% | **100%** | 그대로 |
| Latency (`avgLatency`) | 810ms | **580ms** | **−230ms** |
| Test (`avgSuccessRate`) | 63% | **68** | **+5%p** |

- 리스팅 화면의 `Test %` 배지는 클라이언트 렌더라 **화면으로는 보지 못했다.** 위 값은 같은 페이지 응답에 실린 점수 필드이며, 직전 관측값(12-26 63%)과 같은 자리의 값이다.
- 이 값만으로는 **오늘 11:05 실행의 행 수·성공 여부를 가릴 수 없다.** 예를 들어 68% 는 15/22=68.2%(오늘 실행이 아직 점수에 반영되지 않은 조합)로도, 오늘 1행 성공이 반영된 조합으로도 맞출 수 있다. 어제 전망치(1행 Successful 가정 16/23=69.6%→70%)와는 2%p 어긋난다. 2행 모두 성공이면 73~74%대여서 68 과는 거리가 있지만, 창 이탈 실행 구성에 대한 가정에 따라 달라지므로 **재발의 근거로도 쓰지 않는다.**
- Hub Listing `Health Check Status`(SUCCESS/FAILURE)와 툴팁의 마지막 실행 시각은 Studio 전용 화면이라 **미확인**.

## 3. 판정 — 보류

- **중복 트리거: 해소/재발 판정 보류(미확인).** 1행이면 `해소`로 닫고 초안 보류, 2행이면 `rq-doking3-rapidapi-support` 상정 — 이 분기는 실행 이력 확인 뒤에만 한다.
- 결재 요청: **7건 `blocked` 유지**(새 `rq` 없음). T-347 문의 초안(`t347-rapidapi-dup-trigger-inquiry-draft-2026-12-25.md`)은 **발송 없이 보관 유지**.
- 스케줄·공개 리스팅·Docs·테스트 플로우 **수정 0건**.

## 4. 메일·결재 상태 (A-99·A-100, 11:16~11:20 KST)

- Gmail `in:anywhere after:2026/12/27` **0통**. 12-26 10:20 이후 어제 들어온 것은 6통 전부 광고·스팸: AliExpress 4(11:59·15:26·20:24·23:11)·Agoda 1(17:29)·윙잇 1(22:07, 스팸). 도킹3 제품 심사·반려·정산·보안 변동 **0건**.
- NAVER INBOX 12-26 이후 2통: Brawl Stars 프로모션(12-27 09:46 KST)·Google 보안 경고(12-26 09:53 KST, 직전 회차에 확인한 SM-F966N 새 로그인 알림). Junk 1통: 교보문고 광고(12-26 07:25). 10:20 이후 신규는 Brawl Stars 1통뿐이며 도킹3 제품 변동 아님.
- `office/decisions/doking3.jsonl` 변동 없음(마지막 `d-1219-003`, 12-19). `rq-doking3-serp-ctr`·`rq-doking3-guide-boost`·`rq-doking3-wonback-edge` **미승인 유지** → 미승인 공개 수정 0.

## 5. 다음에 이어서 할 일 (브라우저 복구 후)

1. RapidAPI Studio → Tests → API Healthcheck → Results 에서 **Today at 11:05 AM** 행 수 확인(1페이지 10행 + RECENT RESULTS 사이드바).
2. 각 행의 Execution Report(실행 ID·스텝별 ms·`x-render-routing` 헤더 유무)와 Hub Listing General 의 Health Check Status·툴팁 시각 확인, 공개 리스팅 화면의 `Test %` 배지 재확인.
3. 1행이면 tracker `§11` 을 「해소」로 닫고 T-347 초안 보관 유지, 2행이면 `rq-doking3-rapidapi-support`(0원) 상정(`requests 7→8`). 캡처는 상단 계정 헤더·아바타·Provider 사이드바를 잘라 저장.
