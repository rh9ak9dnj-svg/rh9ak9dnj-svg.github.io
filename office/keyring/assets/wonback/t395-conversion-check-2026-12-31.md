# T-395③ WonBack 계산기 → 제휴 블록/CTA 노출 1회 읽기 전용 점검 (2026-12-31)

- 회차: `R-2026-12-31-1600` `T-395`③ · 도킹3 · 2026-12-31 12:16~12:18 KST
- 성격: **읽기 전용 1회 실측 · 공개 수정 0 · 클릭 0**(제휴 리다이렉트 요청 0). 잠긴 파일 md5 불변 — `index.html` 4e8463df… · `assets/calc.js` ea029ee0… · `assets/app.js` fe7ea3be…
- 방법: Playwright Chromium 1148 헤드리스 → 라이브 https://rh9ak9dnj-svg.github.io/ 로드(HTTP 200) → 첫 영수증에 ₩50,000 입력 → DOM 좌표·상태 읽기. 스크립트 `t395-conversion-check.py`(이 폴더, 재실행 한 줄).
- 캡처(4장, 12-31 12:16): `t395-conversion-desktop-2026-12-31-calc.png` / `-arrival.png` · `t395-conversion-mobile-2026-12-31-calc.png` / `-arrival.png`

## 1. 계산기 입력 → 결과 (확인)

| 항목 | 입력 전 | ₩50,000 입력 후 | 1280×800 | 375×800 |
|---|---|---|---|---|
| Estimated refund | ₩0 | **₩3,000** (≈ $2.22) | 동일 | 동일 |
| You paid · VAT inside · Your rate | — | ₩50,000 · ₩4,545 · **6.0%** | 동일 | 동일 |
| 결과 카드 버튼 `Copy summary` | disabled | **enabled** (397×50 / 298×50) | 결과 카드 내 top 996 | top 1649 |
| 가로 넘침 | 0px | 0px | 0 | 0 |
| 문서 높이(입력 후) | — | — | 6,858px | 12,962px |

## 2. 계산기 → 제휴 블록 위치 (노출)

| 구간 | 데스크톱 1280×800 | 모바일 375×800 |
|---|---:|---:|
| `#calc` 계산기(결과 카드 포함) | 532–1175 | 567–1842 |
| 도구 스트립 `tool-strip`(내부 2카드) | 1215–1344 | 1882–2155 |
| **`#arrival` Klook 3장** | **1382–1822** · 계산기 끝 **+207px** · 문서 **20.2%** · 1.7화면 | **2193–3222** · **+351px** · **16.9%** · 2.7화면 |
| **`#stay` Trip.com 2장** | **1863–2280** · 문서 27.2% | **3264–4108** · 25.2% |
| 제휴 카드 첫 줄 top | 1513 (Klook 3장 한 줄) · 1994 (Trip 2장) | 2393 · 2622 · 2875 · 3464 · 3757 |

- `#calc` 안 **`<a>` 링크 0개**(계산기·결과 카드에서 나가는 링크 없음 — 버튼은 `＋ Add another receipt`·`Copy summary` 뿐).
- `#arrival`·`#stay` 모두 `display` 정상 · `visibility: visible` · `opacity: 1` · 크기 1080×439 / 1080×417(모바일 335×1029 / 335×844) → **보임 확인**.
- 광고 슬롯 `.ad-slot` 1개(계산기 아래, `aria-hidden` 빈 주석 — AdSense 승인 전 자리).

## 3. 제휴 링크 5개 상태 (클릭 0 — href·속성·목적지만 확인)

| 블록 | 카드 | CTA 문구 | 링크 | target · rel |
|---|---|---|---|---|
| `#arrival` | AREX express train ticket | Check dates on Klook → | `affiliate.klook.com/redirect?aid=145633&aff_adid=1603431&k_site=…activity/1163-airport-to-seoul-city-center-arex-train-incheon` | `_blank` · `sponsored nofollow noopener` |
| `#arrival` | Incheon Airport limousine bus | Check routes on Klook → | `…aff_adid=1603432…activity/121308-incheon-airport-limousine-bus-ticket` | 같음 |
| `#arrival` | SKT eSIM + free T-money card | See plans on Klook → | `…aff_adid=1603434…activity/74292-4g-esim-southkorea/` | 같음 |
| `#stay` | Seoul hotels you can walk back to | Search Seoul hotels on Trip.com → | `us.trip.com/hotels/list?city=274&Allianceid=11548713&SID=337282107&trip_sub1=wonback-home-seoul-hotels&trip_sub3=D21693247` | `_blank` · `sponsored nofollow noopener` |
| `#stay` | Flights into Seoul | Compare flights on Trip.com → | `us.trip.com/flights/to-seoul/airfares-sel/?Allianceid=11548713&SID=337282107&trip_sub1=wonback-home-flights-seoul&trip_sub3=D21693289` | 같음 |

- 5/5 href = https · 도메인·파라미터 정상 · `target=_blank` · `rel`에 `sponsored nofollow noopener` 3종 모두 있음 · 빈 href 0 · 공개 제휴 고지 2줄(`Affiliate disclosure:`) 각 블록 아래 존재(HTML 263·285행).
- 목적지 응답(제휴 리다이렉트는 호출하지 않음 — 클릭 집계 방지): Trip.com 2/2 **HTTP 200** · Klook 목적지 3/3 맨 HTTP 요청에 **403**(봇 차단으로 보임 — 브라우저로 재확인 안 함, 링크 깨짐 증거 아님).

## 4. 전환 실마리 1줄

**계산기·결과 카드 안에는 나가는 링크가 0개이고, 제휴 5개(#arrival Klook 3 · #stay Trip.com 2)는 입력 직후 결과 카드 끝에서 데스크톱 207px·모바일 351px 아래(문서 20%·17% 지점, 스크롤 1.7·2.7화면)에 전부 보이므로 — "환급 ₩3,000 확인" 직후 제휴로 이어지는 경로가 0인 것이 병목이고, 결과 카드에 `#arrival`(공항 가는 길) 앵커 링크 1줄을 다는 것이 가장 값싼 전환 개선(공개 수정 0 · `rq-doking3-wonback-edge` 승인 대기와 별건 제안).**

- 공개 수정 0: 이 점검으로 `index.html`·`assets/*`·리스팅 어떤 것도 바꾸지 않음(잠긴 md5 그대로). 개선 적용은 결재 필요 사항으로 남김.
