# T-347② RapidAPI 지원 문의 초안 — scheduled Health check 중복 트리거(최근 4일 중 3일 2행) · 영문 · 발송 0

- 작성: 2026-12-25 KST · 도킹3 (`R-2026-12-25-1600` `T-347`②)
- 상태: **초안만 작성 · 발송 0건 · 제출 0건** — 지원 접수는 승인 뒤에 1회 제출한다.
- 접수 경로(미제출): https://support.rapidapi.com/ → *Submit a request* (RapidAPI Product Support Web form)
- 마스킹(A-95): 실명·계정 이메일·계정 ID·API 키는 플레이스홀더. Provider 표시 이름·구독자 정보·결제 정보 없음.
- 근거: `rapidapi-healthcheck-evidence-2026-12-25.md` §2 · `t339-rapidapi-schedule-check-2026-12-24.md` §1 · `rapidapi-test-recovery-tracker-2026-12-19.md` §9

## 1. 문의 초안 (영문 — 그대로 붙여넣기용)

**Subject:** `Scheduled test "API Healthcheck" runs twice at the same minute with a single daily schedule (Invoice Core API)`

**Body:**

```text
Hello RapidAPI Support,

I am the provider of the API "Invoice Core API" on RapidAPI Hub. I am writing
about the scheduled test execution for this API in Studio: one test schedule is
configured, but the daily scheduled test is being executed twice on most days.

Setup (Studio > Invoice Core API > Tests > API Healthcheck > Schedule)
- Number of test schedules: 1 (one entry under "Test Schedules"; there is no
  second entry under "+ Add Schedule").
- Frequency: "Every 1 day" (the edit view shows "Every 24 hours").
- Location: N. Virginia (1 location selected). Environment: (none). Toggle: ON.
- I have not added a second schedule or changed the schedule settings. I opened
  the edit view and cancelled without saving on Dec 24, and only viewed the
  schedule on Dec 25. The schedule was still a single "Every 1 day" entry.

Observed behaviour (Studio > Invoice Core API > Tests > API Healthcheck > Results)
The Results list shows the following rows with Trigger "scheduled" at 11:05 AM
(local time, UTC+9):
- Dec 22, 11:05 AM: 2 rows - 1 Successful (15,277 ms), 1 Failed (716 ms, HTTP
  502 returned by my origin server during a cold start)
- Dec 23, 11:05 AM: 1 row  - Successful (16,841 ms)
- Dec 24, 11:05 AM: 2 rows - both Successful (16,167 ms and 16,409 ms)
- Dec 25, 11:05 AM: 2 rows - both Successful (14,850 ms and 14,596 ms)
  execution IDs: testexecution_14b4b50b-ec83-4c8e-b85b-679567791af9 and
  testexecution_b1f37f4a-fa5e-4cef-9df0-04c9e3c89335
Earlier days (Dec 19, 20, 21, 23) each show a single scheduled row.

The test itself ("API Healthcheck") sends two GET requests to
https://invoice-core-api.onrender.com/health and asserts HTTP 200 with a
single retry request; the test-level timeout setting shown in the execution
report is 300000 ms. Both rows of Dec 25 are separate executions with their own
execution IDs, and both took about 14-15 seconds, so they are not one execution
displayed twice.

Questions
1. Is this a known platform issue where one daily test schedule intermittently
   fires twice? Is there anything on the provider side that can cause it, or
   anything we should change?
2. Do both executions count against our plan's test-execution quota/allowance?
   We are on the Basic (free) plan.
3. Does the public listing's "Test" score count both executions? If one of the
   duplicate runs fails - as happened on Dec 22 - does that failure count as a
   separate failed test? If duplicates are platform-triggered, can they be
   de-duplicated or excluded from the Test score?
4. If you need account or API identifiers to look into this, please tell me
   which ones to send (account ID: [ACCOUNT ID], API ID: [API ID]).

We have not changed the schedule or the test, and we are not asking for a
change to the schedule. We would like to know whether this behaviour is
expected, whether duplicate runs affect our quota or the public Test score,
and whether there is a recommended fix on our side.

Thank you,
[YOUR NAME]
Provider, Invoice Core API
Contact email: [ACCOUNT EMAIL]
```

## 2. 근거 — 이 문의에 넣은 수치의 출처

| 주장 | 근거 (저장소 파일) |
| --- | --- |
| 스케줄 1개(`Every 1 day`·N. Virginia·1 location·ON), 수정 화면 `Every 24 hours`, 저장 0 | `t339-rapidapi-schedule-check-2026-12-24.md` §1 (12-24 12:27 KST 실측) |
| 12-22 2행(15,277 ms · 716 ms 502), 12-23 1행(16,841 ms), 12-24 2행(16,167 ms·16,409 ms), 12-25 2행(14,850 ms·14,596 ms) | `rapidapi-healthcheck-evidence-2026-12-25.md` §2 · `rapidapi-test-recovery-tracker-2026-12-19.md` §9 |
| 12-25 실행 ID 2개 | `rapidapi-healthcheck-evidence-2026-12-25.md` §1-1·§1-2 |
| 12-19·20·21·23 각 1행 | `rapidapi-test-recovery-tracker-2026-12-19.md` §1-2·§7-1·§9-1 |
| 테스트 스텝(Http.get 2회 + Assert)·타임아웃 300000 ms | `rapidapi-healthcheck-evidence-2026-12-25.md` §1-1 |
| 공개 `Test` 58%(12-25) | `rapidapi-healthcheck-evidence-2026-12-25.md` §4 |

## 3. 마스킹 점검 (A-95)

- 실명 → `[YOUR NAME]` · 계정 이메일 → `[ACCOUNT EMAIL]` · 계정/API ID → `[ACCOUNT ID]`·`[API ID]` 플레이스홀더.
- API 키·결제 수단·구독자 정보·Provider 표시 이름·계정 아바타/핸들 없음.
- 본문에 들어간 고유 식별자는 **실행 ID 2개**(`testexecution_…`)와 공개 엔드포인트 URL(`invoice-core-api.onrender.com/health`, 공개 Docs·리스팅에 있는 주소)뿐이다.
- 보내기 전에 플레이스홀더 3곳을 실제 값으로 바꿔 채운다 — 그 값은 저장소·문서에 남기지 않는다.

## 4. 발송 전 체크리스트 (승인 뒤 1회)

1. support.rapidapi.com → *Submit a request* → 주제: **Technical** (또는 Account) 선택.
2. Subject·Body 를 §1 그대로 붙여넣고 플레이스홀더 `[YOUR NAME]`·`[ACCOUNT EMAIL]`·`[ACCOUNT ID]`·`[API ID]`만 채운다.
3. 접수 뒤 받은 티켓 번호·응답을 이 폴더에 기록(`t347-rapidapi-inquiry-receipt-…md`). 발송 전에는 어떤 상태도 '발송됨'으로 적지 않는다.

## 5. 새 결재 id(0원) 상정 여부 — 별도 의견 (카드 `ack.note` 에도 기재)

- **이번 회차는 상정하지 않는다.** 이 문의는 0원·계정 변경 0이지만, 보내는 순간 RapidAPI 지원 쪽에 계정 접점이 하나 생기는 외부 발송이다. 기존 결재 6건(`rq-doking3-creator`·`pa06`·`wfperm`·`deprecatedplan`·`guide-boost`·`serp-ctr`)이 모두 미결인 상태에서 7건째를 더하면 결재 목록만 늘고 처리 속도는 떨어진다.
- **권고**: 12-26 11:05 실행이 또 2행이면(4일 중 4일) 그때 `rq-doking3-rapidapi-support`(0원, 제목 "RapidAPI 지원 문의 제출 1회")로 상정한다. 1행으로 돌아가면 이 초안은 보관만 하고 상정하지 않는다. 중복이 계속되면 `Test` 점수·쿼터 해석을 RapidAPI 답변으로 확정할 가치가 생기고, 간헐이면 문의 비용이 더 크다.
- 상정하더라도 기존 `rq-doking3-` 접두사와 겹치지 않는 새 id 를 쓰고(A-96), 문의 본문은 이 문서 §1 을 그대로 근거로 단다.
