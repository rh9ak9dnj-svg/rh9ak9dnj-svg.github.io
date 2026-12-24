# T-335③④ 최종본 — `guide-boost` · `deprecatedplan` · cron-job.org 승인 시 즉시 실행안 (2026-12-24)

- 작성: 2026-12-24 10:45 KST · 도킹3 · 회차 `R-2026-12-24-1000` · 인박스 `T-335` ③④
- 앞선 사전 체크리스트 `t331-guide-boost-checklist-2026-12-23.md`(12-23 12:24)를 12-24 실측 기준선으로 갱신·확장한 **최종본**이다. 충돌하면 이 문서가 우선한다.
- 대상: ① `rq-doking3-guide-boost`(5호 WonBack 공개 보강 2건, 0원) ② `rq-doking3-deprecatedplan`(3호 RapidAPI `$0 BASIC Deprecated` 정리 + 첫 문단 20초 안내, 0원) ③ cron-job.org 5분 워밍(T-327③ 제안, 0원 — 결재 카드 5건 밖)
- **승인 상태: 셋 다 미승인.** `office/decisions/doking3.jsonl` 은 기존 3행(`d-1214-001`·`d-1218-002`·`d-1219-003`) 그대로이고 `rq-doking3-guide-boost`·`rq-doking3-deprecatedplan` 결정이 없다 → **공개 파일 수정 0 · RapidAPI 저장 0 · GSC 색인 요청 0 · 외부 계정/등록 0**. 이 문서는 읽기(파일 md5·curl·Studio 조회)만으로 만들었다.

## 0. 승인 확인 — 실행 전 첫 줄

```bash
cd rh9ak9dnj-svg.github.io
git pull --rebase origin main
grep -n "rq-doking3-guide-boost\|rq-doking3-deprecatedplan\|rq-doking3-warmth" office/decisions/*.jsonl
```
- `"decision": "확정"`(또는 승인 취지) 행이 있고 그 `at` 이 오늘인지 확인한다. **행이 없으면 그 항목은 여기서 멈춘다**(공개 수정 0).
- 승인 확인 뒤 `python3 office/round_sync.py --id doking3 --beat` 로 회차 확인을 새로 남기고 시작한다.

## 1. 기준선 재측정 (2026-12-24 10:07~10:18 KST · HEAD `d8b74cf`)

| 파일 | `git log -1` | md5 (로컬 = 라이브) | 크기 |
|---|---|---|---:|
| `retainer-floor/guide/index.html` | `eb9ef8c` 12-21 12:20 도킹2 | `2d2d556d6ba829737f34c641d4b0c644` | 14,581 B |
| `retainer-floor/index.html` | `eb9ef8c` 12-21 12:20 도킹2 | `8b52bcc268d65042704462d60da306a8` | 21,965 B |
| `about.html` | `02962d0` 12-19 12:37 도킹3 | `2972a6a12962ac22de66a233d887d8f4` | 4,486 B |
| `index.html` (WonBack `/`) | `f64dfa9` 12-16 12:00 도킹3 | `4e8463df861364079ec2458416e7c7db` | 33,379 B |
| `sitemap.xml` | `eb9ef8c` 12-21 12:20 도킹2 | `0538173b66e453d37b8466705727d639` | 2,075 B |
| `climate-card.html` (수정 대상 아님) | `dd51ede` 12-22 12:01 도킹3 | `09dac626479980a471641e2819ca21f7` | 37,907 B |

- 12-24 10:18 `curl` 실측: `retainer-floor/guide/` 200·14,581 B·md5 `2d2d556d…` · `retainer-floor/` 200·21,965 B·md5 `8b52bcc2…` · 라이브가 HEAD 와 같다(전부 200·md5 동일).
- 12-23 12:20 기준선(`t331`) 이후 이 5개 파일을 건드린 커밋 **0건**(`git log -1` 그대로).
- guide `<article>` 본문 **626단어 / 3,514자**(12-24 재측정 · 토크나이저에 따라 ±30) · H2 6 · H3 4 · 표 1 · FAQ 0 · 외부 링크 9 · CTA 박스 2 · meta description 185자.
- 12-24 10:07:48 KST 라이브 회귀 **14/14**(`regression-14-live-2026-12-24.json`·`.log`) — 배포 뒤 비교 기준.
- 실행 직전 `git pull` 뒤 위 md5 가 그대로인지 다시 본다. 다르면 이 표를 먼저 갱신하고 변경분을 검토한다.

---

## 2. `rq-doking3-guide-boost` — 전/후 문구

### 2.1 범위 A-1 `retainer-floor/guide/index.html`

| 항목 | 전 (2026-12-24 현재) | 후 (승인 시 이 문자열로) |
|---|---|---|
| `<title>`·H1·H2 6·H3 4 | 그대로 | 유지 |
| meta description | `The four numbers that price a retainer: fully loaded cost per hour, the floor, the effective rate and the annual gap — with a worked sample, the discount table and a ten-minute version.` (**185자**) | `What a retainer floor is — loaded cost per hour, the floor, the effective rate and the annual gap. Worked sample, discount table, ten-minute version.` (**149자**) |
| 본문 분량 | 626단어 / 3,514자 | **1,200단어 이상** — (a) 샘플 12계정 표(계산기·워크북의 기존 공개 숫자만) (b) "Do it in ten minutes" 기존 식 3개에 숫자 넣기. **새 주장·새 수치 0**, 표 구조는 기존 `.table-wrap` 패턴 |
| FAQ 절 | 없음 | H2 `Questions a retainer owner asks` 절 추가, 아래 5문항 **계산기 원문 문자 그대로** |
| FAQPage JSON-LD | 없음(`@graph`: Article, BreadcrumbList) | 같은 `@graph` 에 `FAQPage` 노드 추가 — `mainEntity` 5개 Question, `acceptedAnswer.text` 가 아래 답변과 **문자 그대로 일치**. Article·BreadcrumbList 유지 |
| CTA 박스 | `.cta` 안 2개: `.box.free`(The Retainer Floor — Free Edition / `Download the free guide`) + `.box`(Agency Retainer Profit OS / `See the workbook`) | **1개**: `.box.free`(무료 키트)만 남기고, 유료 워크북은 바로 위 `Two files…` 절 문장에 텍스트 링크 1개로 |
| 외부 링크 | **9** (gumroad.com 1 · kit 2 · agency-retainer-profit-os 1 · freelancer-business-os(gumroad) 1 · notion templates 2 · notion @kingsearch 2) | **3**: ① kit(`…/l/retainer-floor-kit…`, CTA 버튼) ② agency-retainer-profit-os(`…/l/agency-retainer-profit-os…`, 본문 텍스트 링크) ③ `https://www.notion.com/templates/agency-retainer-profit-os` 1개. 삭제 대상: gumroad 스토어 루트 · freelancer-business-os 2개 · kit 중복 1 · @kingsearch 2 · notion freelancer 1. `/retainer-floor/` 문맥 링크("The four numbers, worked out →")와 푸터 계산기 링크는 유지, `rel` 속성은 원래 값 유지 |
| 수정일 3곳 | `dateModified` `2026-12-21` · `og:article:modified_time` `2026-12-21` · 본문 `updated 21 December 2026` | 배포일 `2026-12-24` / `24 December 2026` — **3곳을 함께** 바꾼다 |
| canonical·robots | self canonical · `index,follow,max-image-preview:large` | 유지 |

**FAQ 5문항 (출처: `retainer-floor/index.html` FAQPage JSON-LD — 문자 그대로 복사)**

1. Q: `What is a retainer floor?`
   A: `The hourly rate a retainer has to clear for the business to hit its target margin. It is total annual cost divided by billable hours, divided by one minus the margin. In the sample used above: $1,096,200 of cost, 10,476 billable hours and a 25% target gives a floor of $139.52 an hour.`
2. Q: `Why divide by one minus the margin instead of adding it?`
   A: `Because a margin is a share of revenue, not a markup on cost. Cost × 1.25 keeps 20% of revenue, not 25%. On $1.39 million of revenue that difference is roughly $69,000 of margin that never made it into the price.`
3. Q: `What is an effective hourly rate?`
   A: `Revenue divided by hours delivered, including hours that were never invoiced. It is the only rate that includes the work you gave away, which is why it is usually lower than the rate on the invoice and more useful than it.`
4. Q: `Why use billable hours instead of 2,080 hours per person?`
   A: `2,080 is a calendar number, not a billable one. The sample agency has a billable capacity of 11,558 hours (46 working weeks × 37.5 hours × each person's billable share) and delivered 10,476. Dividing cost by 20,800 instead would make every rate look half as expensive as it is.`
5. Q: `Is this the same arithmetic as the paid workbook?`
   A: `Yes — the figures on this page and in the free guide are reproduced from the sample file that ships with Agency Retainer Profit OS, evaluated independently so the two cannot disagree.`

### 2.2 범위 A-2 `about.html`

| 항목 | 전 | 후 |
|---|---|---|
| `href` 안 `retainer-floor` | **0건** | 아래 링크 2개 추가(본문 소개 문단 아래, 새 주장 0) |
| 링크 1 | — | `<a href="/retainer-floor/">See the retainer floor calculator</a>` |
| 링크 2 | — | `<a href="/retainer-floor/guide/">Read the retainer floor guide</a>` |

→ guide 인바운드 1→2페이지, `/retainer-floor/` 인바운드 0→1페이지. `Last updated 16 December 2026` 표기도 이 페이지를 고치면 배포일로 함께 갱신한다.

### 2.3 범위 B `index.html` (WonBack `/`)

**B-1 첫 문단 첫 문장 (검색어 정합)**

- 전: `Add each receipt from your shopping day. The calculator applies the ₩15,000 minimum, the in-store refund caps and the refund tiers, then shows what you would actually receive — not just the VAT.`
- 후: `This Korea tax refund calculator applies the ₩15,000 minimum, the in-store refund caps and the refund tiers to each receipt from your shopping day, then shows what you would actually receive — not just the VAT.`
- (H1·title 은 이미 `Korea tax refund calculator` 포함 — 그대로)

**B-2 제휴 블록 위치 이동 (링크·고지 유지, 삭제 0)**

- 전: `<section id="arrival">`(Klook 3카드, ≈10,979자 위치) · `<section id="stay">`(Trip.com 2카드, ≈13,857자) 가 계산기(`#calc`) 바로 아래 · `The short answer` H2 앞.
- 후: 두 `<section>` 을 통째로 **본문 핵심 안내 H2 7개(`The short answer` … `Five mistakes that cost travellers money`) 뒤 · `#faq` 앞**으로 이동. 카드 5개·문구·제휴 고지·`rel="sponsored nofollow noopener"` 그대로, 순서 자리만 옮긴다. 최종 위치는 승인 시 이대로 확정(이동만, 내용 수정 0).

### 2.4 배포 순서 (승인 직후 · 0원 · 30~60분)

1. §0 승인 확인 → §1 기준선 md5 재확인 → `round_sync --id doking3 --beat`.
2. `retainer-floor/guide/index.html` 수정(§2.1: 분량·FAQ 절·FAQPage·CTA·링크·description·수정일 3곳).
3. `about.html` 수정(§2.2 링크 2개).
4. `index.html` 수정(§2.3 B-1 lede → B-2 두 section 이동).
5. `sitemap.xml`: guide `<lastmod>` 를 배포일 `2026-12-24` 로 갱신(Gumroad·about 이 있으면 함께 — 현재 sitemap 에 URL 8개).
6. 사이트 파일은 root 커밋(=`office/push.sh` 허용 경로 밖, 선례 `02962d0`·`f64dfa9`·`dd51ede`): `git add retainer-floor/guide/index.html about.html index.html sitemap.xml` → `git commit -m "5호 WonBack 공개 보강(guide-boost 승인분): guide 완결 아티클·FAQPage·about 링크·홈 lede 검색어·제휴 블록 위치"` → `git push origin HEAD:main` → **배포 커밋 해시 `X` 기록**.
7. 배포 검증(§2.5) → **통과 뒤에만** GSC `retainer-floor/guide/` URL 검사 → **"색인 생성 요청" 1회** → 캡처(상단 아바타 가림) `gsc-guide-request-2026-12-24.png` · 결과 기록. 요청은 1회만.
8. 기록: 증거 md(`t335-guide-boost-result-2026-12-24.md`) + 캡처 커밋 · `office/agents/doking3.json`(완료 항목 추가, requests 에서 `rq-doking3-guide-boost` 제거) · `check_agent.py`·`check_all.py` → `bash office/push.sh doking3 "…"`.

### 2.5 검증 항목 (배포 뒤 라이브에서)

- GitHub Pages 빌드 success(푸시 1~2분 뒤) · guide·about·`/`·sitemap 200 + md5 가 새 로컬 md5 와 같은지.
- guide: `<article>` 단어 **≥1,200** · 표 2개 이상 · H2 7(FAQ 절 추가) · H3 4 · FAQ 5문항 화면 표시 · FAQPage JSON-LD 파싱 5문항의 질문·답이 ① 화면 FAQ ② `retainer-floor/index.html` FAQPage 와 **문자 그대로 같음** · 외부 링크 **3** · `.cta .box` **1** · description 149자 · `dateModified`·`og:article:modified_time`·본문 표시일 3곳 모두 `2026-12-24`/`24 December 2026`.
- about: `href` 안 `retainer-floor` **2건**.
- index: lede 첫 문장에 `Korea tax refund calculator` · `#arrival`·`#stay` 가 `#faq` 앞(핵심 안내 H2 7개 뒤) · 제휴 카드 5장·`rel` 값 그대로.
- **WonBack 라이브 회귀 14/14**:
  ```bash
  cd rh9ak9dnj-svg.github.io
  WONBACK_CHROME=/workspace/.verify/browsers/chromium-1148/chrome-linux/chrome \
  LD_LIBRARY_PATH=/workspace/.verify/sysroot/usr/lib/x86_64-linux-gnu:/workspace/.verify/sysroot/lib/x86_64-linux-gnu \
  python3 office/keyring/assets/wonback/regression.py --json office/keyring/assets/wonback/regression-14-live-<날짜>-post.json
  ```
  → **14/14 · exit 0**. 새로 생긴 guide 표·FAQ 와 이동한 제휴 블록은 375px·320px 에서 넘침 0px 를 DOM 으로 별도 확인(기존 회귀는 `index.html`·`climate-card.html` 만 잰다).

### 2.6 롤백 순서

- 배포 커밋 해시 `X` 기준.
  1. 전체: `git revert --no-edit <X>` → `git push origin HEAD:main` (Pages 1~2분). 부분: `git checkout <X>^ -- <파일>` 로 되돌려 새 커밋 → push.
  2. 라이브 md5 가 §1 기준선으로 돌아왔는지 curl 대조(`2d2d556d…`·`8b52bcc2…`·`2972a6a1…`·`4e8463df…`·`0538173b…`).
  3. 회귀 `regression.py` 라이브 14/14 재실행.
  4. 롤백 뒤 GSC 색인 요청 금지(상태 확인만).

---

## 3. `rq-doking3-deprecatedplan` — 전/후 문구와 순서

### 3.1 12-24 Studio 실측(10:22~10:33 · 조회만, 저장 0)

- 공개 리스팅(`https://rapidapi.com/…/api/invoice-core-api`, 10:22): Popularity 8.8 · Service Level 100% · Latency 810ms · **Test 42%** · 구독자 1 · 플랜 카드 **3장**: `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO ⭐`.
- Studio → Hub Listing → Monetize → Public Plans(10:23, 캡처 `rapidapi-monetize-public-plans-2026-12-24.png`): BASIC on($0.00, 100/월) · PRO on($29, 3,000/월, Recommended) · ULTRA off · MEGA off — **`BASIC Deprecated` 는 이 화면에 편집·삭제 항목이 없다.** Private Plans 0건.
- Community → Users → Free Users(1)(10:28): 구독자 1명 = **본인 계정**(2026-12-03 구독, Active, 60일 10회, 최근 30일 내 활성). Paid Users 0.
- RapidAPI 문서: *플랜을 수정하면 기존 구독자는 옛 플랜에 남고, 그 플랜이 "Deprecated Plan" 으로 표시된다.* → `$0 BASIC Deprecated` 카드는 목록에서 지울 항목이 아니라 **구독 1명(본인)이 아직 옛 BASIC 플랜에 남아 있어 보이는 카드**다. 그래서 순서가 "플랜 삭제"가 아니라 "구독을 현행 BASIC 으로 전환"이다.

### 3.2 실행 순서 (승인 후 · 0원 · 약 10분)

1. 승인 확인(§0). 다시 Free Users(1)=본인 1명·Paid 0 인지 보고, 다르면 **멈추고 보고**.
2. **구독 전환**: 공개 리스팅 로그인 상태 → `Subscribed to BASIC, you can always change your plan` 링크 → 현행 `$0.00 BASIC` 선택·확인. (같은 $0·100/월, 한도 변화 0)
3. 리스팅 새로고침 → 플랜 카드가 `$0.00 BASIC`·`$29.00 PRO` **2장**인지 확인. 사라지지 않으면 4.
4. 잔존 시: RapidAPI 지원에 '구독자 0인 Deprecated 플랜 표시 제거' 문의 1건(외부 문의 — 승인 뒤에만). 그때까지는 카드 1장 더 보이는 상태로 둔다.
5. **첫 문단 문구**(§3.3) → Hub Listing → General → Long Description 저장.
6. 검증: 공개 리스팅(로그아웃 뷰 또는 다른 브라우저)에서 첫 문단 안내 표시 · 플랜 카드 상태 · 지표(8.8·100%·810ms·42%) 변동 없음 · 구독 Active · `GET https://invoice-core-api.p-rapidapi.com/v1/formats` 200.
7. 캡처(계정 헤더·아바타 가림) → `office/keyring/assets/invoice-api/` · 증거 md · `doking3.json` requests 에서 `rq-doking3-deprecatedplan` 제거 · check → push.

### 3.3 첫 문단 20초 안내 — 전/후 문구

- 위치: Hub Listing → General → **Long Description 첫머리**(공개 리스팅 `API Overview` 최상단).
- **전** (12-24 10:22 공개 리스팅 실측, 문자 그대로):

  > **Cross-border AP invoice intake, deterministic and auditable.** Send a structured invoice and get back one normalized JSON plus a validation report:

- **후** (기존 두 문장은 그대로 두고, 안내 1문장을 맨 앞에 추가):

  > **Free-tier note:** this API runs on a free instance that sleeps after 15 minutes without traffic, so the first response can take up to about 20 seconds while it wakes up — usually 12–17 s. That is a cold start, not a test failure; the next calls answer in about 0.2 s.
  >
  > **Cross-border AP invoice intake, deterministic and auditable.** Send a structured invoice and get back one normalized JSON plus a validation report:

- 수치 근거: 콜드 12–17초(12-17·12-18 실측) · 웜 0.21–0.29초 · 공개 Docs README(`First request after idle` 절)와 같은 값.
- (선택 — **요청 범위 밖이라 넣지 않는다**): "1차 호출이 즉시 502 를 받으면 한 번 재시도" 한 문장. 넣으려면 승인 때 따로 확인한다(README 에는 이미 있음).
- 롤백: Long Description 에서 추가 문장 삭제 → Save → 공개 첫 문단이 위 "전" 과 같은지 확인. 구독 전환 롤백은 불필요(같은 $0·100/월 BASIC).

---

## 4. cron-job.org 5분 워밍 (T-327③ 제안 · 0원) — 견적·실행 순서

- **견적 1줄**: cron-job.org 무료 계정 1개 + Job 1개 — `GET https://invoice-core-api.onrender.com/health` **5분마다 · KST 06:00~24:00(18h/일)** → 하루 216회 → Render 무료 **558h/월 / 750h**(여유 192h) · **0원** · 카드 등록 없음 · 외부 계정 1개(이메일 인증) 필요.
- 실행 순서(승인 후 · 약 10분):
  1. **가입**: cron-job.org 무료 계정 1개 생성(인증 메일은 연결된 Gmail 에서 확인).
  2. **Job 등록**: Title `invoice-core-api keepalive` · URL `https://invoice-core-api.onrender.com/health` · Method `GET` · Schedule **Every 5 minutes** · 활성 시간 **KST 06:00–24:00**(동등한 UTC 창 00–14·21–23시) · Timeout 30초.
  3. **테스트**: Test run 1회 → 200 확인(잠든 인스턴스면 15~25초, 30초 한도 안).
  4. **모니터링**: 첫 24시간 — 06:00 이후 임의 시각 `curl -s -o /dev/null -w '%{http_code} %{time_total}' https://invoice-core-api.onrender.com/health` → 200·0.2초대 · 다음 날 11:05 RapidAPI scheduled 결과 · Render 대시보드 사용량 558h 목표.
  5. **`wfperm` 승인 시**: GitHub Actions cron 과 cron-job.org 중 **하나만** 남긴다(중복 핑 제거).
- 승인 전 실행 0건(계정 0 · 외부 등록 0). 승인 id 는 새 id(예: `rq-doking3-warmth`)로 남으면 실행 — 결재 카드 5건과 별건이다.

---

## 5. 이번 회차 미실행 (0건 확인)

- 공개 사이트 파일 수정 0 · RapidAPI 저장 0 · GSC 색인 요청 0 · 외부 계정/등록 0.
- 결재 5건(`guide-boost`·`wfperm`·`creator`·`pa06`·`deprecatedplan`) 모두 **blocked 유지**.
