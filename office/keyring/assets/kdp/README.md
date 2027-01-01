# KDP A+ 노출 실측 증거 (T-155, 2026-12-11)

지시 `T-158`(회차 `R-2026-12-12-1000`)에 따라, `T-155` A+ 노출 실측(2026-12-11 16:11~16:37 KST, Amazon US 상세페이지, 계정 `A2V7YQJS36R880`, 로그인 `{표시 이름}`)의 스크린샷 중 **핵심 3장**을 이 폴더에 커밋했다. 1장(`amazon_4ho_chart_label_2214.png`)은 3장 중 ③의 라벨 행이 기존 파일에서 화면 아래로 잘려 보이지 않아, 같은 페이지에서 12-11 22:14 KST에 라벨 행이 보이도록 추가 촬영한 보강본이다.

전체 15장 + `T-155_A+_노출_실측.md`는 Google Drive에 있다(아래 §2). 로컬 원본: `kdp-project/evidence/2026-12-11_t155/`.

## 1. 이 저장소에 커밋한 파일 (4장)

| 파일 | 무엇을 증명하는가 | 도서(ASIN) | 촬영 시각(KST) | 크기 | md5 |
|---|---|---|---|---|---|
| `amazon_6ho_aplus_start.png` | **① 6호 5/5 노출** — `From the Publisher` 헤더 + 모듈1 헤드라인 `One page. One picture. Cut, match, glue — done.`(2차 수정본) + 내지 2쪽 이미지가 실제로 렌더됨 | 6호 Cut & Paste (`B0HV3MCJX5`) | 2026-12-11 16:15 | 331,889 B · 1920×945 | `41158c96f2448d437bdedbc992fa18c3` |
| `amazon_3ho_aplus_m2_m3.png` | **② 3호 오버레이 가림** — 모듈2 3특징(`First snips` / `Curves and corners` / `Cut and play`)과 모듈3 문안 상자 `Three to five, four levels, no tears`가 세 번째 그림(고양이 조각)의 머리 위에 놓인 장면. 노출은 정상, 가림이 결함 | 3호 Scissor Skills (`B0HTZ9P3NM`) | 2026-12-11 16:31 | 132,612 B · 1920×945 | `a402a420f21c1509ca67b0651f015410` |
| `amazon_4ho_aplus_m4_m5.png` | **③ 4호 비교표(모듈4+5)** — `Inside the book` 8행 사양표와 4권 비교표 표지·제목·`Add to Cart`·`Price $13.99/9.99/9.99/12.99`까지. 라벨 행은 이 컷에서는 화면 아래로 잘렸다(→ 다음 파일) | 4호 Kakuro (`B0HTZYS3YX`) | 2026-12-11 16:36 | 259,524 B · 1920×945 | `9965d53b6f3edac4c270628f46b34d43` |
| `amazon_4ho_chart_label_2214.png` | **③ 보강 — 4호 비교표 라벨 행** — 같은 페이지를 스크롤해 `Price` 아래 지표 행 라벨이 **`Inside each book`**(문장형: `100 themed puzzles, 122 pages, one puzzle per page.` / `47 cutting activities in four levels, 104 pages.` / `48 picture scenes in four levels, 106 pages, one-sided.` / `120 cross sums in four levels, cells up to 1.2 in.`)임을 그대로 보여준다 | 4호 Kakuro (`B0HTZYS3YX`) | 2026-12-11 22:14 | 193,717 B · 1920×945 | `1a3c8ebbfa482b501ab87f0a8fd583a1` |

- 6호·1호의 비교표는 같은 자리에 숫자형 `Puzzles or activities`(100/47/48/120)가 들어 있다(6호: `amazon_6ho_aplus_m5_chart.png`, Drive §2). 같은 4권을 비교하는 표가 페이지마다 다르게 보이는 것이 ②와 함께 이번 2일 주기에서 고친 두 결함이다.
- 봇 확인(`I am human`) 창은 체크박스를 누르지 않았고, 권당 1회 접속·5~7분 간격 재시도로 통과했다(경위: `T-155_A+_노출_실측.md` §3).

## 2. 나머지 — Google Drive (검수함)

- 위치: `도킹-통합본부 > 검수함(초안-피드백) > T-155_실측증거_2026-12-11`
- 폴더 ID: `1CC8irr2sD1BTRrHNWAnk-eLdS7_FSoJE`
- 폴더 URL: https://drive.google.com/drive/folders/1CC8irr2sD1BTRrHNWAnk-eLdS7_FSoJE
- 내용: 스크린샷 15장 전체 + `T-155_A+_노출_실측.md` = 16개 파일. **16개 전부 업로드 후 Drive `md5Checksum` = 로컬 md5 일치 확인**(2026-12-11 22:05~22:15 KST).

| 파일 | Drive 파일 ID | 크기 | md5 |
|---|---|---|---|
| `T-155_A+_노출_실측.md` | `1fzoy-j4Oo7LLFqxn0S1bGCYFg_OpetRJ` | 17,704 | `86ddd2197c23…` |
| `amazon_1ho_aplus_m2_m4.png` | `1rwTITDYe4TVxwFTzdmCMakB_2a9odwBY` | 330,550 | `8c0c47cd5ade…` |
| `amazon_1ho_aplus_m4_m5.png` | `1TIiaymoqJ1t4jRFTK3XrrD-ugyxg7tpH` | 263,842 | `ad8f28219b73…` |
| `amazon_1ho_aplus_start.png` | `1R73EHhJLk744G5r6IfnhVeRExJvTGtt8` | 512,609 | `ca71e470a726…` |
| `amazon_3ho_aplus_m2_m3.png` | `1mfdMWbEi7HAK5bxVWX-OSQG87oCng6Uv` | 132,612 | `a402a420f21c…` |
| `amazon_3ho_aplus_m4_m5.png` | `1I7g3hflRYMYnaKmvSUQdvRQI7Vr-lRck` | 257,407 | `57258ef56639…` |
| `amazon_3ho_aplus_start.png` | `1watpWVLuKvK2MQ3QkYmmHuXZh2DSYlqv` | 363,178 | `991d17987d37…` |
| `amazon_4ho_aplus_m2_m3.png` | `1tWcP8S6UvuitVSrpvckyggn03CWur7rb` | 279,276 | `ad04903eeee3…` |
| `amazon_4ho_aplus_m4_m5.png` | `10eXm9Fu4s6_RByNTE1EiBiMYxoIZFWHK` | 259,524 | `9965d53b6f3e…` |
| `amazon_4ho_aplus_start.png` | `1MDboS1Esxo51GsdM4BUbf7IzmAWkRYTw` | 372,425 | `1d02b6899991…` |
| `amazon_4ho_chart_label_2214.png` | `1X9u9iuxWjBVPMM1MNmQ0UBIbndoZ4fPI` | 193,717 | `1a3c8ebbfa48…` |
| `amazon_6ho_aplus_chart_tops.png` | `1kzvPVtFUu7AZMMbArM6tp5toOGxcS2D4` | 255,051 | `c16ef099cefa…` |
| `amazon_6ho_aplus_m2.png` | `1L7bbJuVIiVHyHlY81KR7CV4XhyKuZ1QY` | 222,569 | `b60642e0873e…` |
| `amazon_6ho_aplus_m3_m4.png` | `1qVE9PM7GPYT6_lr1TuaJMD-ifFQENd7M` | 286,602 | `9c21e0db632e…` |
| `amazon_6ho_aplus_m5_chart.png` | `1HWmKdOM4x5KNvpMoeXKB9fH9lYFrYoq4` | 227,592 | `1de43c76d855…` |
| `amazon_6ho_aplus_start.png` | `1rNMTPSZ1abcMNTQIAofeCroJAKO5W8Re` | 331,889 | `41158c96f244…` |

- md5 전체값은 로컬 `kdp-project/evidence/2026-12-11_t155/`에서 `md5sum *.png`으로 재확인할 수 있다. Drive 값과 16개 모두 일치했다.

## 3. 7b8693c의 '14장' 대조

`7b8693c`(`T-155 스크린샷 수 정정(14장)`, 2026-12-11 16:37)는 카드 문구만 14장으로 고친 커밋이라 그 자체로는 검증할 수 없었다. 지금은 이렇게 대조한다.

1. 원본 폴더 스크린샷은 **14장**(6호 5 + 1호 3 + 3호 3 + 4호 3) — 7b8693c의 숫자와 일치.
2. 이 폴더에 커밋한 핵심 3장의 md5가 Drive의 같은 이름 파일 md5와 일치한다(위 §1·§2 표).
3. 12-11 22:14 보강 1장을 더해 Drive 폴더에는 스크린샷 **15장** + `T-155_A+_노출_실측.md` = **16개**가 있다. Drive 폴더 목록의 파일 수·크기와 §2 표가 1:1로 맞으므로, 14장 전체가 실제로 존재하고 그중 3장이 이 저장소의 3장과 같은 파일임을 확인할 수 있다.

---

## 3. 2026-12-13 T-184 — 3·4호 A+ 비교표 라벨 라이브 재확인 (2장)

회차 `R-2026-12-13-1600` 지시 `T-184`(마감 17:00). 12-11 22:14 보강컷 이후 라벨이 바뀌었는지 **읽기 전용**으로 재실측했다. 결론: **두 페이지 모두 아직 `Inside each book`(문장형)** — Q-03 재제출 승인 전이므로 예상대로 미반영이며, 이 2장이 재제출 후 '전' 비교 근거가 된다. 전체 기록: `kdp-project/evidence/2026-12-13_t184/T-184_A+_비교표_라벨_라이브_실측_및_3권_Live_확인.md`

| 파일 | 무엇을 증명하는가 | 도서(ASIN) | 촬영 시각(KST) | 크기 | md5 |
|---|---|---|---|---|---|
| `amazon-3ho-aplus-chart-label-2026-12-13-2026-12-13-161900.png` | 3호 비교표(모듈5) 지표 행 라벨이 **`Inside each book`** 문장형 그대로 — `Price $13.99/$9.99/$9.99/$12.99` 행과 `Product details`의 `ASIN : B0HTZ9P3NM`·`Book 1 of 3`이 한 화면 | 3호 Scissor Skills (`B0HTZ9P3NM`) | 2026-12-13 16:19 | 201,465 B · 1920×945 | `ffd08db9ba10ab1a077c57f404225c83` |
| `amazon-4ho-aplus-chart-label-2026-12-13-2026-12-13-162531.png` | 4호 비교표 지표 행 라벨도 **`Inside each book`** 그대로($12.99 열 강조) — `ASIN : B0HTZYS3YX`가 한 화면 | 4호 Kakuro (`B0HTZYS3YX`) | 2026-12-13 16:25 | 193,691 B · 1920×945 | `6615c73c974cd89b63455512d441fe4a` |

- 두 페이지 모두 봇 확인 창 없이 1회 접속으로 통과했다(권당 5~7분 간격).
- 두 비교표에는 새 3권 `Cut and Solve Mazes`(`B0HVWBVF1F`) 칸이 아직 없다 — Q-03 재제출은 라벨 통일만이고, 5권으로 늘리는 것은 별도 판단.

## 3. A+ 밴드 안전영역 검사기 · 호수 표기 통일 (T-196·T-197, 2026-12-14)

2026-12-14 회차(`R-2026-12-14-1000`)에 추가한 검수용 사본이다. 원본은 `kdp-project/tools/`·`kdp-project/docs/` 에 있고, 아래 Drive `검수함 > T-196_197_밴드검사기·표기통일_2026-12-14`(폴더 ID `1R2AeirD-vJTawGNNwEwNL_j88vJo4QW7`)에도 같은 내용을 올렸다.

| 파일 | 무엇인가 | Drive 파일 ID |
|---|---|---|
| `aplus_band_check.py` | 밴드 PNG를 열어 내용 bbox x 최대 비율을 재고 **60% 초과면 exit 2** 로 멈추는 검사기(`--safe`·`--tol`·`--md`·`--json`) | `1ppXlKi__rENjHlmnVVbxIadFX6VFbLaM` |
| `band_gate.py` | 제작 스크립트가 부르는 두 줄짜리 문 — `assert_band_safe(png)` 가 60% 초과 시 `SystemExit(2)` | `1T0GZc8qcLjJygCXJh0JBEkb1aTSlrrvr` |
| `A+밴드_안전영역_측정_2026-12-14.md` | 밴드 PNG 23개 전수 측정표(제작분 10 통과 · 보관본·초안 13 초과) | `1rKd3BeNUCfIxRhrLWFdht5NmuePMQWSB` |
| `호수_표기_통일_2026-12-14.md` | 구매자 표기 `Book #n` 기준표(5권 ASIN·쪽·활동·내부번호)와 쓰지 않는 표기 예 | `1Viyw3QffvojXDnIzFD9GXXznPWn-AWji` |

- 측정 결과(tol 12 재현): Word Search A+ 밴드 v2 **57.1%**, Book #3 **57.9%**, Book #1 **57.9%**, Book #2 **37.4%**, Kakuro **59.8%**(한계까지 4px — 재렌더 후보), 1호 구 전폭 **96.8%**.
- 게이트 연결: `tools/make_aplus_books13.py`, `kakuro/tools/make_aplus.py`, `cut-and-paste/tools/make_aplus.py`, `cut-solve-mazes/tools/make_aplus.py` — 밴드 저장 직후 호출.

## 4. Etsy 수수료 재계산 · evidence 사본 (T-216·T-217, 2026-12-14 16:00)

회차 `R-2026-12-14-1600` 지시 `T-217`(「`data:kdp-project/...` 는 검수자가 열 수 없다 — 같은 문서를 저장소에 두고 그 경로를 적어라」) 이행분. 아래 4건은 원본을 이 폴더로 **복사**해 카드 evidence 가 저장소 경로를 가리키게 한 것이고, 새로 만든 문서 1건은 Google Drive `도킹-통합본부` **바로 아래**에 올렸다(검수함 아님).

| 파일 | 무엇인가 | 크기 | Drive 파일 ID |
|---|---|---:|---|
| `Etsy_수수료_재계산_2026-12-14.md` | 12·24종 3안(B $5.90·C $8.90) 순액·장당 계단·손익분기(개설비 미확인 3구간) 표. 2026-12-14 원문 확인 수수료(한국 6.5% + $0.30, 입금 최소액 없음) | 7,106 B | `1VSPzxdODJ4byZwlPQ_X1BeTXxxBPT0Gs` |
| `A+_5권_묶음_제출_실행_2026-12-14.md` | 12-14 13:04 A+ 5권 일괄 제출·Approved 실행 기록 | 6,315 B | (로컬 원본 `kdp-project/docs/`) |
| `CF_포트폴리오_계정표기_라이브확인_2026-12-14.md` | CF 포트폴리오 `ending in 53` 라이브 노출 실측 | 2,488 B | (로컬 원본 `kdp-project/docs/`) |
| `06_A+콘텐츠_문안_3권.md` | Book #3 A+ 문안·alt·spec 원문(호수 표기 통일 적용본) | 11,078 B | (로컬 원본 `kdp-project/cut-solve-mazes/`) |

- **스크린샷은 저장소에 넣지 않았다**: `browser/kdp_aplus_manager_5approved_...png`(KDP 셀러 화면)는 계정 식별자가 보여 카드 evidence 에서 뺐다. T-195·T-196·T-197 의 Drive 파일 7건은 카드 `delivered[]` 에 파일명·바이트·ID 로 기입했다.
