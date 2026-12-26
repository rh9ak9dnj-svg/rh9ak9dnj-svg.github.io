# T-355① `rq-doking3-wonback-edge` 결재 요청 근거 — WonBack 계산기 엣지 패치 3건 (0원 · 승인 전 적용 0)

- 작성: 2026-12-26 12:2x KST · 도킹3 (`R-2026-12-26-1600` `T-355`①)
- 상태: **결재 상정만 · 라이브 적용 0건** — `rq-doking3-wonback-edge` 신규 요청(requests 6→7, 상한 8). 공개 파일 수정 0.
  - `index.html` md5 `4e8463df861364079ec2458416e7c7db` (검증 전후 동일)
  - `assets/calc.js` md5 `ea029ee0af24748a0e3eb43225952022` (검증 전후 동일)
  - `assets/app.js` md5 `fe7ea3beba67220cf98945f2110171cd` (검증 전후 동일)
- 근거 실측: `t351-edge-cases-2026-12-26.md` (T-351③ 12-26 10:10~10:20 라이브 3케이스 · 커밋 `5781c42`)
- 패치 파일 3개 (적용 0 · `git apply --check` 검증만):

| 패치 | 대상 | 변경량 | 크기 · md5 |
| --- | --- | --- | --- |
| `t351-patch-calc-belowmin-tip.patch` | `assets/calc.js` | `3 + 1 -` | 729 B · `d27c23af7f0b6f13001ca386416ad175` |
| `t351-patch-dutyfree-hint.patch` | `index.html` | `1 +` | 611 B · `8132d3b50c37397e9ff5dfc0abe119c6` |
| `t351-patch-calc-over6m-message.patch` | `assets/calc.js` | `3 + 1 -` | 960 B · `d2694b866aed9cdce40c0b63653771bf` |

## 1. 패치 3건 — 전 → 후 문구 · 대상 파일 · 근거

| # | 항목 | 대상 파일 · 줄 (현행) | 전 (라이브 실측 12-26) | 후 (패치 적용) | 근거 |
| --- | --- | --- | --- | --- | --- |
| ① | ₩15,000 미달 영수증 다음 구간 팁 누락 | `assets/calc.js` 216행 | `var tier = eligible ? nextTier(amount) : null;` → ₩14,900 입력 시 `No refund` · `Below the KRW 15,000 minimum for one receipt.` **팁 없음** (₩10,000·₩14,999 동일) | `var tier = nextTier(amount);` (+ 아래 주석 2줄) → 기존 문구 + `Spend ₩100 more on this receipt (₩15,000) and the refund becomes ₩1,000 (+₩1,000).` (₩10,000 → `Spend ₩5,000 more …` · ₩14,999 → `Spend ₩1 more …`) | `nextTier()`(154~156행)는 15,000 미만에서 이미 `{from:15000, refund:1000, gap:15000-won, gain:1000}`을 반환하지만 `evaluate()`의 `eligible` 분기가 그 분기를 막아 죽은 코드였다. 페이지 본문 "Why a ₩1,000 extra item can be worth ₩2,000" 취지와 어긋남. 계산 금액·미달 안내 자체는 그대로(거짓 정보 아님, 표시 누락) |
| ② | 면세·비환급 품목 안내 없음 | `index.html` 172행(영수증 추가 버튼) 바로 아래 173행에 1줄 삽입 | 입력부 주변에 안내 0 — ₩50,000 입력 시 `₩3,000 · 6.0% · 6.0% of what you paid · refund at the store` 산출(면세점 구매라면 환급 대상 아님) | `<p class="hint" id="receipt-eligibility-hint">Only receipts from tax-refund shops count. Duty-free purchases and meals, hotels or transport are not eligible — leave them out, because the calculator treats every amount here as a VAT-included purchase.</p>` 추가. JS·계산 로직 변경 0, 계산 결과 불변 | FAQ `Is this the same as duty free?` → `No. Duty-free shops sell without VAT, so there is nothing to claim. Tax refund shops charge the tax and you claim it back.` · `Do restaurants and hotels count?` → `No. The scheme covers goods you export, not meals, accommodation or transport.` — 안내는 접힌 FAQ·본문 하단에만 있고 계산기 입력부에는 없었음 |
| ③ | ₩6,000,000 초과 + 즉시환급(store) 경로 안내가 카운터 한도와 모순 | `assets/calc.js` 203~205행 (`amount >= INSTANT_MAX_PER_PURCHASE` 분기) | ₩6,000,001 + `Refund at the store` → `KRW 1,000,000 or more cannot be refunded in store. Claim it at a refund counter or the airport kiosk.` (같은 금액 `Claim later` → `Over KRW 6,000,000 is above the per-receipt agent limit. Use the airport kiosk and customs desk.`) | `amount > AGENT_MAX_PER_RECEIPT`(6,000,000)이면 `KRW 1,000,000 or more cannot be refunded in store, and over KRW 6,000,000 is above the per-receipt counter limit too. Use the airport kiosk and customs desk.` / 6,000,000 이하(₩1,000,000·₩6,000,000 store)는 기존 문구 그대로 | 페이지 규칙표 `Refund through a downtown counter, per receipt — ₩6,000,000 or less` — ₩6,000,001 이상에서 카운터를 권하는 문구는 잘못된 경로 안내. `later` 분기(210~211행)는 이미 6,000,000 초과를 별도 처리 |

적용 뒤 계산 결과 불변(패치 사본 실측): ₩15,000 → ₩1,000 · 6.7% · ₩50,000 → ₩3,000 · 6.0% · ₩500,000 → ₩35,000 · 7.0% · ₩1,000,000 store → 기존 문구 · ₩6,000,000 later → ₩490,900 · 8.2%.

## 2. 검증 기록 (2026-12-26 12:2x KST)

| 검사 | 내용 | 결과 |
| --- | --- | --- |
| `git apply --check` 개별 3회 | `git apply --check office/keyring/assets/wonback/t351-patch-*.patch` (저장소 루트) | **3/3 exit 0** |
| `git apply --check` 함께 | 세 패치 한 번에 | **exit 0** (`index.html 1+` · `assets/calc.js 3+1-` × 2) |
| 패치 사본 줄 일치 | 현행 `index.html`·`assets/calc.js` 사본에 3패치 적용 → md5 `2abf67a1…` · `74dcb03d…` (10:19 T-351③ 스모크 사본과 동일) | 일치 |
| 회귀 18/18 (패치 적용본) | 현재 `regression.py --local` (C8 신설 포함) 을 3패치 적용 사본에 실행 | **18/18 통과** (판정 18 + 참고 4, 실패 0) — `t355-patched-regression-18-local-2026-12-26.json` |
| 스모크 10케이스 | ₩14,900·10,000·14,999·15,000·50,000·1,000,000·6,000,000(store·later)·6,000,001(store·later) | `t355-patched-smoke-2026-12-26.json` |
| 새 안내 320px | `#receipt-eligibility-hint` 폭 243px · 문서 scrollWidth 320 = clientWidth 320 (넘침 0) | 통과 |
| 라이브 무변경 | `md5sum index.html assets/calc.js assets/app.js` | 전후 동일(적용 0) |

## 3. 회귀 18/18 유지 조건 (승인 후 적용 뒤에도)

- 적용 직후 `python3 office/keyring/assets/wonback/regression.py`(라이브)로 **18/18 통과 · exit 0**.
  - C1·C2 320px · 텍스트 200% 넘침 0px (새 안내 문단 포함)
  - C3 경계 5,999,999 → ₩480,000 + `₩10,900` 안내 / 6,000,000 → ₩490,900 + 안내 없음 (변화 0)
  - C4 FAQPage 9문항 화면 = JSON-LD (변화 0)
  - C5 표 내부 넘침 0 · C6 동률 안내·할증 문구 · C7 복사 문구 (변화 0)
  - **C8 기준 ₩50,000 → ₩3,000 · VAT ₩4,545 · 6.0% · 팁 `Spend ₩25,000 more on this receipt (₩75,000)` / 최소 미달 ₩14,900 → ₩0 · 0.0% · `Below the KRW 15,000 minimum for one receipt.`** — ① 패치로 팁이 추가돼도 C8 판정식(환급액·요율·미달 안내)을 그대로 만족함을 패치 사본에서 확인.
- 18/18 이 하나라도 깨지면 적용분을 커밋 전에 멈추고 `git apply -R` 로 되돌린다.

## 4. 승인 뒤 적용 순서 (1커밋 · 승인 전에는 실행 0)

```bash
# 저장소 루트에서 — 승인 뒤에만
git apply office/keyring/assets/wonback/t351-patch-calc-belowmin-tip.patch \
          office/keyring/assets/wonback/t351-patch-dutyfree-hint.patch \
          office/keyring/assets/wonback/t351-patch-calc-over6m-message.patch
# index.html 493행 캐시 쿼리 1줄: assets/calc.js?v=1215 → assets/calc.js?v=1226 (신규 JS 전달용, 내용 변경 아님)
git diff --stat          # index.html | 2 +  ·  assets/calc.js | 6 + 2 -
python3 office/check_all.py
# 커밋 1개 → bash office/push.sh doking3 "…"
```

적용 뒤 라이브 확인 절차 (`https://rh9ak9dnj-svg.github.io/` · 원격 Chrome):
1. **₩14,900 + Refund at the store** → `₩0 · 0.0%` + `Below the KRW 15,000 minimum for one receipt.` + **`Spend ₩100 more on this receipt (₩15,000) and the refund becomes ₩1,000 (+₩1,000).`** (팁 표시 확인). ₩10,000 → `Spend ₩5,000 more …` · ₩14,999 → `Spend ₩1 more …`.
2. **₩50,000 + Refund at the store** → 입력부에 **`#receipt-eligibility-hint` 1줄**(`Only receipts from tax-refund shops count. Duty-free purchases and meals, hotels or transport are not eligible — …`) 표시 확인, 계산 결과는 `₩3,000 · 6.0%` 그대로.
3. **₩6,000,001 + Refund at the store** → **`KRW 1,000,000 or more cannot be refunded in store, and over KRW 6,000,000 is above the per-receipt counter limit too. Use the airport kiosk and customs desk.`** (카운터 초과 안내). ₩1,000,000·₩6,000,000 store 는 기존 문구 유지, ₩6,000,001 `Claim later` 는 기존 문구 유지.
4. `python3 office/keyring/assets/wonback/regression.py` 라이브 **18/18** → 카드 `completed` 에 전/후 문구·라이브 확인·회귀 18/18 기록.
5. 롤백: 해당 커밋 `git revert <커밋>` 또는 `git apply -R` (패치 3개 + 캐시 쿼리 1줄).

## 5. 비용 · 개인정보

- 비용 **0원** — 공개 정적 페이지 문구·계산 분기 3건뿐, 외부 API·유료 자원 0.
- 새 계정·외부 발송·결제 없음. 증거 파일은 WonBack 공개 페이지의 문구·계산 결과만 담았고 이메일·실명·전화 등 PII 0 (A-95·A-98).
- 승인 전까지 공개 수정 **0**, 기존 결재 6건 `blocked` 유지.
