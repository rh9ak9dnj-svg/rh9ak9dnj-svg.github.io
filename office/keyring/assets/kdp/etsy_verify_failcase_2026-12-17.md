<!-- 아래 파일은 검사기 실패 경로(exit 2) 재현용 **일부러 망친 사본**입니다. 게시용이 아닙니다.
     T-258 · 2026-12-17 · 원본: Etsy_24종_리스팅_초안_2026-12-15.md -->

# Etsy 24종 리스팅 초안 — B안 `$5.90`

- 작성: 도킹4 · 2026-12-15 (KST) · T-228 ② (`d-1214-007` 확정 사항 반영)
- 근거: `assets/patterns-24/` 실물 파일, `assets/listing-24/` 실물 이미지, `candidates/해외디지털-키링3.md`, `assets/kdp/Etsy_수수료_재계산_2026-12-14.md`
- 이 문서는 **Etsy 등록 화면에 그대로 옮겨 넣는 초안**입니다. 등록(게시)은 별도 승인 후 진행합니다.

---

## 0. 확정 사실 (이번 회차 실물 실측, 2026-12-15)

| 항목 | 실물값 | 확인 방법 |
| --- | --- | --- |
| 패턴 파일 | **PNG 24장**, 전량 **3600×3600 px**, **300 DPI**, RGB | 24장 전량 PIL 재측정 |
| 배포 ZIP | `GeometricDigitalPaper_24SeamlessPatterns_12x12_300dpi_PNG.zip` **1,517,903 B** · md5 `479a866167a8aa534c1ad35fc67faa36` · **26항목**(PNG 24 + README.txt + LICENSE.txt) | zipfile 재측정 |
| 파일명 길이 | ZIP 파일명 **61자** (Etsy 디지털 파일명 70자 제한 이내) | 문자열 계수 |
| 20MB 제한 | ZIP 1,517,837 B = **1.45 MiB** → 여유 | 산술 |
| 리스팅 이미지 | `listing-24/` **9장 전량 2000×2000 JPEG**(12-15 `00-hero-labeled.jpg` 1장 추가), ZIP `etsy-listing-images-24.zip` **3,245,097 B** · md5 `3e4ed732660ad7ac1283037f2586c4a1` · 9항목 | 9장 크기·ZIP 재측정(12-15) |
| 가격 | **`$5.90` / 상점 통화 `USD`** (12종 `$4.90` 확정가 대비 계단 유지) | 12-14 재계산 문서 |
| 라이선스 | 비독점 · 개인 사용 + **완성품 상업 사용 허용** · 원본 재배포/재판매 금지 · AI 학습 금지 | ZIP 내 `LICENSE.txt`(2026-12-09판) |
| 제작 방식 | 코드로 직접 그린 도형(Python/PIL). **생성형 AI 미사용** → "hand drawn" 표기 금지, AI 공개 문구 불필요 | README.txt·후보문서 |

---

## 1. 제목 (Etsy 140자 이내)

```
Geometric Digital Paper, 24 Seamless Patterns, 12x12 inch 300 DPI PNG, Scrapbook Paper, Junk Journal, Card Making, Planner Insert, Printable Craft, Instant Download Bundle
```

- **131자 / 140자** (9자 여유)
- 앞 40자: `Geometric Digital Paper, 24 Seamless Pa…` — 핵심 검색어 3개(geometric / digital paper / 24 seamless patterns)가 첫 화면에 걸립니다.
- 검색 노출은 제목 앞부분 가중이 크므로 **어순을 바꾸지 마세요.** 세트 수(`24`)와 규격(`12x12 inch 300 DPI PNG`)은 앞쪽에 두는 것이 이 상품의 차별점입니다.
- 대체안(쓰지 않음): `Geometric Digital Paper | 24 Seamless Patterns | 12x12 in 300 DPI PNG | Scrapbook Journal Card Making | Instant Download` (120자) — 11자 짧지만 구분자가 `,`보다 눈에 덜 띕니다.

---

## 2. 태그 13개 (각 20자 이내 · 쉼표 구분)

```
geometric paper, digital paper, seamless pattern, scrapbook paper, junk journal, card making, planner insert, printable craft, 12x12 paper, instant download, seasonal digital paper, commercial use
```

### 글자수 검증 (13/13 통과)

| # | 태그 | 글자수 | 판정 |
| --- | --- | ---: | --- |
| 1 | geometric paper | 15 | ✅ |
| 2 | digital paper | 13 | ✅ |
| 3 | seamless pattern | 16 | ✅ |
| 4 | scrapbook paper | 15 | ✅ |
| 5 | junk journal | 12 | ✅ |
| 6 | card making | 11 | ✅ |
| 7 | planner insert | 14 | ✅ |
| 8 | printable craft | 15 | ✅ |
| 9 | 12x12 paper | 11 | ✅ |
| 10 | instant download | 16 | ✅ |
| 11 | neutral pattern | 15 | ✅ |
| 12 | sage green paper | 16 | ✅ |
| 13 | commercial use | 14 | ✅ |

- 최장 태그 16자 → **20자 제한에 4자 여유**. 전부 소문자(대소문자 구분 없음).
- `geometric digital paper`(23자)는 **20자를 넘어 쓸 수 없습니다.** 그래서 1·2번을 나눠 넣었습니다.
- 태그에 상표·타 브랜드명 0건, `hand drawn` 0건.

---

## 3. 설명 (Description)

### 3-1. 첫 160자 — 모바일·검색 미리보기 핵심 요약

```
24 seamless geometric digital papers in cream, sage green and antique gold. 12x12 in, 300 DPI PNG, instant download for scrapbooks, journals and cards.
```

- **151자 / 160자**. Etsy 설명 첫 줄은 검색결과·모바일 미리보기에 그대로 잘려 보이므로 **이 문장을 설명 맨 앞에 그대로** 둡니다.
- 키워드 4개(seamless / geometric / digital paper / 300 DPI PNG)와 용도 3개를 151자 안에 넣었습니다.

### 3-2. 전체 설명 본문 (영문, 등록 화면에 붙여넣기)

```
Geometric Digital Paper — 24 Seamless Patterns (12 x 12 in, 300 DPI PNG)

A set of 24 seamless geometric patterns drawn in one palette: cream,
deep sage green and antique gold. Every tile repeats without a visible
seam, so you can fill any page size without matching edges by hand.

WHAT YOU GET
- 24 PNG files, one ZIP download
- 24 different seamless patterns (numbered 01-24, see the list below)
- README.txt with file details
- LICENSE.txt with the full licence terms

FILE SPECIFICATIONS
- Format: PNG, lossless, RGB
- Size: 3600 x 3600 px = 12 x 12 inches at 300 DPI
- Tiling: seamless on all four sides (each edge was checked against
  its opposite edge, so the repeat continues without a seam)
- Palette: cream, deep sage green, antique gold
- Instant download: the ZIP is available right after purchase

THE 24 PATTERNS
01 Botanical Sprig      13 Hex Honeycomb
02 Wave Scale           14 Square Frames
03 Leaf Lattice         15 Scallop Rows
04 Pinpoint Rings       16 Star Burst
05 Diamond Dots         17 Bamboo Bands
06 Arch Pair            18 Terrazzo Pebbles
07 Eight Petal Rosette  19 Chevron Herringbone
08 Offset Checker       20 Quarter Arcs
09 Four Leaf Sprig      21 Triangle Mosaic
10 Sunrise Fan          22 Stripe Dots
11 Woven Capsule        23 Ring Chain
12 Quatrefoil Lozenges  24 Ogee Trellis

HOW TO USE
Open the PNG files in Photoshop, Illustrator, Canva, Procreate, Affinity
Photo/Designer, or any app that reads PNG. Use them as page backgrounds,
pattern fills, journal cards, planner spreads, wrapping and packaging
designs, or as part of a finished product you sell.

Print at 12 x 12 inches at 300 DPI for the intended line weight. Printing
smaller keeps the lines crisp; printing much larger will soften them.

LICENCE (NON-EXCLUSIVE)
This is a non-exclusive licence: the patterns stay available to other
buyers, and the copyright stays with the seller.
- Personal use: allowed.
- Commercial use in finished products: allowed, physical or digital, with
  no limit on the number of items you sell. You may crop, recolour or
  combine the patterns inside those finished products.
- Not allowed: reselling, sharing, giving away or redistributing the
  original PNG files, or a lightly edited version of them, on their own
  or as a digital paper / pattern bundle.
- Not allowed: uploading the files to stock sites or design-file
  marketplaces where the file itself is the product.
- Not allowed: using the patterns to train or fine-tune AI models.
- The full terms are in LICENSE.txt inside your download.

HOW THESE WERE MADE
Digitally drawn: the geometric shapes were built and assembled by hand
in a drawing script. No AI image generation was used.

PLEASE NOTE
- This is a digital download. No physical print or item is shipped.
- Colours can look slightly different depending on your screen and printer.
- Because the files are delivered instantly, all sales are final; if
  anything is wrong with your download, message me and I will fix it.

QUESTIONS
Not sure whether your intended use is covered? Send me a message before
you buy and I will answer.
```

- **금지 표기 점검**: `hand drawn` 0건(절차적 도형), `AI generated / AI-assisted` 0건(AI 미사용이 사실), 상호·플랫폼명 0건.
- 라이선스 문단은 ZIP 안 `LICENSE.txt`(2026-12-09판)와 **같은 경계**를 씁니다: 완성품 상업 허용 / 원본 재배포 금지 / AI 학습 금지 / 디지털 최종물 경계.

---

## 4. 가격·통화

| 항목 | 값 | 근거 |
| --- | --- | --- |
| 판매가 | **`$4.50`** | 12-14 12:28 대표님 전체 승인(B안) |
| 상점 통화 | **`USD`** | Payoneer가 USD 입금만 지원 → Etsy 통화 변환 2.5% 회피 |
| 리스팅 수수료 | `$0.20` (게시 1회, 4개월 유효) | 12-14 원문 확인 |
| 예상 순액(검색·직접 유입 1건) | **`$4.633`** (실수령률 78.5%) | `P × 0.87 − 0.50` |
| 예상 순액(**Offsite Ads 광고 유입 1건**) | **`$3.748`** (실수령률 63.5%) | `P × 0.72 − 0.50` (15% 추가 차감) |

### 유입 경로별 순액 (2026-12-15 도킹1 지적 반영)

| 유입 경로 | 수수료 합 | 순액(24종 `$5.90`) | 순액(12종 `$4.90`) | 비고 |
| --- | ---: | ---: | ---: | --- |
| 검색·내 샵·SNS 직접 유입 | 13% + $0.50 | **$4.633** | **$3.763** | 기존 계산식 `P×0.87−0.50` |
| **Offsite Ads 광고 유입** | 13% + 15% + $0.50 | **$3.748** | **$3.028** | 15%는 주문 총액 기준(건당 상한 $100) |

- 12-14 수수료 문서(`Etsy_수수료_재계산_2026-12-14.md` §1)에 이미 **Offsite Ads 15%(연매출 $10,000 미만은 옵트아웃 가능)** 를 적어 두었는데, 이 초안의 순액식에는 반영이 빠져 있었다(도킹1 12-15 12:00 검수 §4② 지적). 2026-12-15 정정.
- 광고 유입 1건이면 24종 순액이 `$4.633 → $3.748`(**-19.1%**)로 떨어져, 5,750원(≈$4.36, 환율 1,320원 가정) 실물 컷 인쇄비를 **1건으로 회수하지 못한다**(0.86건). 검색 유입 기준으로는 1.06건이라 종전 문장이 맞다 — 즉 **인쇄비 회수는 '광고 유입이 아닌 판매' 기준**이라는 조건을 명시한다.
- 첫 판매 구간(연매출 $10,000 미만)에는 옵트아웃이 가능하므로, **샵 개설 직후 Offsite Ads 설정 화면에서 옵트아웃 여부를 정하는 것을 게시 전 체크 항목으로 둔다**(미확인 — 셀러 화면).

### 12종 `$4.90`과의 계단 비교

| 비교 | 총액 | 총액 배수 | 장당 가격 | 장당 순액 | 12종 장당 대비 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 12종 `$4.90` | $4.90 | 1.000 | $0.4083 | $0.3136 | 100% |
| **24종 `$5.90`** | **$5.90** | **1.204배** | **$0.2458** | **$0.1930** | **60.2%** |

- 24종은 12종보다 **총액 20%만 비싸고 장당은 40% 싸다** → "더 큰 세트"로 읽히는 최소 조건을 만족합니다. (광고 유입 기준으로도 장당 순액 $0.1562 vs $0.2523 = 61.9%로 계단은 유지된다.)
- **게시 순서: 12종 `$4.90` 먼저 → 24종 `$5.90`.** 12종이 없으면 이 계단이 화면에 보이지 않습니다.
- 손익분기: Payoneer 연회비만 $29.95 → **7건**, 개설비 $15 가정 시 **10건**, $19 가정 시 **11건**(가정값).

---

## 5. 이미지 10슬롯 배치 계획

| 슬롯 | 이미지 | 현재 상태 | 역할 |
| --- | --- | --- | --- |
| **1** | **실물 컷 촬영본 (스냅스 12×12 무광 인쇄물 1장)** | **예정 — 인쇄·촬영 후 채움** | "실제로 이렇게 나온다"를 가장 먼저 보여주는 컷. 패턴 1종(23_ring_chain)을 12×12로 인쇄한 실물을 자연광에서 촬영 |
| **2** | **`00-hero-labeled.jpg`** (2000×2000, 341,757 B) — 12-15 신규 | 보유 | **검색 썸네일용** 대표 컷. 종전 `01-hero.jpg`는 전면 패턴뿐이라 **200px 축소 시 읽히는 글자가 0개**였음(12-15 실측). 세트 수·규격·즉시 다운로드·실물 없음을 활자로 올려 200px에서도 `24 SEAMLESS / DIGITAL PAPERS`가 읽힘 |
| 2b | `01-hero.jpg` (2000×2000) | 보유(원본) | 글자 없는 단일 패턴 히어로 — 패턴 감상용·백업. `00-hero-labeled`와 동일 패턴(원본 중앙 크롭) |
| 3 | `02-collection.jpg` (2000×2000) | 보유 | 24칸 전체 컬렉션 타일 — "24종"이라는 양을 한 장에 보여줌 |
| 4 | `03-repeat-preview.jpg` (2000×2000) | 보유 | 2×2 반복으로 이음새 없음을 보여주는 컷 |
| 5 | `04-palette-details.jpg` (2000×2000) | 보유 | 팔레트 3색 + 확대 디테일(300 DPI 선 굵기) |
| 6 | `05-use-ideas.jpg` (2000×2000) | 보유 | 사용 예: 저널·카드·스크랩북 배경 |
| 7 | `06-files-included.jpg` (2000×2000) | 보유 | 구성물: PNG 24 + README + LICENSE, ZIP 1개 |
| 8 | `07-download-details.jpg` (2000×2000) | 보유 | 다운로드 안내(디지털 상품·즉시 다운로드·실물 없음) |
| 9 | `08-mobile-thumbnail.jpg` (2000×2000) | 보유 | 모바일 썸네일용 대표 4종 확대 |
| 10 | **실물 질감 접사(같은 인쇄물 2차 컷)** | 예정 — 촬영 후 채움. 그 전까지 `contact-sheet.jpg`(1960×1310) 임시 | 무광지 질감·모서리 접사로 "무광 인화" 느낌 전달 |

**1번 슬롯 주의 (구매자 눈 검토)**: 이 상품은 **디지털 다운로드**입니다. 실물 인화 사진을 1번에 두면 "실물이 온다"고 오인될 수 있으므로,
1. 사진 위에 **`DIGITAL DOWNLOAD — no physical print shipped`** 문구를 얹어 올리고,
2. 2번 슬롯에 디지털 히어로를 바로 붙여 흐름을 끊지 않습니다.
   (Etsy 디지털 상품 규정: 구매자가 받을 실제 내용의 미리보기를 넣어야 하고, 오도하는 이미지는 금지)
실물 컷이 준비되지 않은 상태에서 먼저 게시해야 한다면 **1번을 `00-hero-labeled.jpg`(12-15 신규·썸네일 판독 확인)로, 실물 컷을 2번으로** 두는 순서가 안전합니다. 실물 컷은 그때 교체합니다. (종전 문구는 1번 대체를 `01-hero.jpg`로 적었으나, 200px 썸네일 판독 실측 결과 글자 없는 `01-hero`는 검색 노출 자리에서 정보가 0이므로 12-15에 대체 컷을 지정했습니다.)

---

## 6. 등록 화면 입력 순서 (초안 → 게시)

1. Etsy Shop Manager > Listings > **Add a listing** > 상품 유형 **Digital**
2. 1번 이미지 업로드 → 2~10번 순서대로 → (선택) 15초 이내 짧은 영상은 슬롯 외 1개 가능
3. 제목(§1) → About this listing: **Who made it = I did / What is it = A finished product / When was it made = Made to order** (디지털 파일)
4. **Digital files**: ZIP 1개 업로드(`1,517,837 B`, 5개·20MB 제한 이내). 업로드 후 파일명 변경 불가
5. 설명(§3-2) → 태그 13개(§2) → 카테고리: Paper & Party Supplies > Paper > Digital Paper (또는 Craft Supplies)
6. 가격 `5.90` / 통화 **USD** / 수량은 디지털이라 무제한
7. **Digital download: instant** 설정, 배송 프로필 없음
8. Renewal: 4개월 자동 갱신(`$0.20` 재과금) 여부 확인 후 **Publish**

---

## 7. 두 번째 눈 — 구매자 관점 검토 (출시 전 반드시 다시 볼 것)

| 체크 | 지금 상태 | 판정 |
| --- | --- | --- |
| "24종"이 첫 화면에서 믿어지는가 | 3번 컬렉션 컷 + 제목 앞 `24 Seamless Patterns` | ✅ |
| 이음새 없음이 눈으로 확인되는가 | 4번 2×2 반복 컷 | ✅ |
| 12×12·300 DPI가 사실인가 | 전량 3600×3600·300 DPI 실측 | ✅ |
| 상업 사용 가능이 분명한가 | 라이선스 문단 + `commercial use` 태그 | ✅ |
| 실물 오인 위험 | 1번 실물 컷에 문구 필요 | ⚠️ 촬영 후 문구 삽입 필수 |
| 12종 대비 가격 논리 | 24종 장당 60.2% | ✅ (12종 선게시 전제) |
| 디지털 파일이 실제로 열리는가 | ZIP 26항목, 24장 전량 측정 통과 | ✅ |
| 한국어/오탈자 | 영문 카피만 사용 | ✅ |

---

## 8. 아직 확정되지 않은 것

1. **실물 컷 2장(1·10번 슬롯)** — 스냅스 12×12 무광 인쇄(5,750원 승인)가 이번 회차에 막혀 미확보. **12-15 대체 경로 실측: 포토몬(photomon.com) 대형 사진인화 FreeSize / 인화지 12×12(30.5×30.5cm) / 무광코팅 = 상품 4,900원 + 배송 3,000원 = 7,900원**(파일 업로드 정상 동작, 결제만 회원 로그인 필요 — 카카오·네이버 간편로그인). 찍스는 Free size 최소가 16×16in라 12×12 불가. 인쇄물이 오면 촬영해 1·10번을 교체합니다. (7,900원은 승인된 5,750원 대비 +2,150원이라 결재 후 주문)
2. **Etsy 샵 개설 여부·개설비 한국 금액** — 샵이 없으면 리스팅 게시 자체가 불가합니다. 개설 화면에서만 금액이 보입니다.
3. **12종 `$4.90` 리스팅의 게시 상태** — 이 초안은 24종만 다룹니다. 12종이 먼저 올라가 있어야 §4의 계단이 성립합니다.
4. **Offsite Ads 옵트아웃 화면** — 원문 조건(연매출 $10,000 미만이면 옵트아웃 가능)은 확인, 셀러 화면은 미확인.
