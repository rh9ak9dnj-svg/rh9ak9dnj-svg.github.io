# T-379② 1호 SnapCode Studio — 12-29 시점 내려받기·설치·순위 읽기 전용 실측

- 작성: 2026-12-29 12:32 KST · 도킹3 · 회차 `R-2026-12-29-1600` · 인박스 `T-379` ②
- 목적: 내일(`12-30 11:43`) 48시간 회차의 **1호 SnapCode Studio 12-23~12-30 정리 판정** 마지막 근거.
- 읽기 전용 실측 1회 — Marketplace 게시·수정 **0** · 확장/명령 실행 **0** · 결제·구매 **0** · 공개 파일 수정 **0**.
- 측정 도구: VS Code Marketplace 공개 `extensionquery` API (filterType 7, flags 914) · `scripts/marketplace-rank.py --json` (filterType 10, relevance, 50건) · Polar 체크아웃 GET 1회.

## 1. 12-28 기준선 대비 — 12-29 실측

| 항목 | 12-28 기준선 | **12-29 실측** | Δ |
|---|---:|---:|---:|
| 내려받기 `downloadCount` | 144 | **144** | 0 |
| 설치 `install` | 13 | **13** | 0 |
| `updateCount` | 5 | **5** | 0 |
| 평점 | 0 | **0** (`ratingcount` 없음 · `weightedRating` 4.44 값만 잔존) | 0 |
| 버전 | v0.3.3 (2026-12-07T08:38:53Z) | **v0.3.3** (2026-12-07T08:38:53Z · versions[0]) | 0 |
| 결제 | 0 | **0** (Polar `$9` 체크아웃 **200** · 52,841 B · "SnapCode Studio Pro"·"$9" 표시 — 판매 경로 생존, 신규 결제 보고 0) | 0 |
| 트렌딩 `trendingdaily/weekly/monthly` | — | 0 / 0 / 0 | — |

- 원본 통계(12-29 12:29:25 KST 응답): `install 13.0` · `updateCount 5.0` · `downloadCount 144.0` · `trendingdaily 0.0` · `trendingmonthly 0.0` · `trendingweekly 0.0` · `weightedRating 4.444463021469916` (ratingcount 없음 → 평점 표시 0) · flags `validated, public`.
- 결제 0 은 **12-28 기준선 유지**다. Polar 판매자 계정의 주문 목록은 이 회차에서 조회하지 않았다(체크아웃 링크 200 만 확인) — 새 결제가 있었다면 이전처럼 별도 보고가 있어야 한다.

## 2. 키워드 순위 — 12-28 대비 (12:30:31 ~ 12:31:51 KST 13개 검색어, `code to image` 1건 재확인)

| 검색어 | 12-28 | **12-29** | Δ |
|---|---:|---:|---:|
| `code screenshot` | 2/50 | **2/50** | 0 |
| `screenshot code` | 1/50 | **1/50** | 0 |
| `code to image` | 3/50 | **4/50** | **−1** |
| `code image` | 40/50 | **40/50** | 0 |
| `beautiful code screenshot` | 12/50 | **12/50** | 0 |
| `code screenshot generator` | 6/50 | **6/50** | 0 |
| `code image generator` | 20/50 | **20/50** | 0 |
| `code snippet image` | 31/50 | **31/50** | 0 |
| `snapcode` | 6/10 | **6/10** | 0 |
| `snapcode studio` | 1/50 | **1/50** | 0 |
| `code screenshots` | 50위 밖 | **50위 밖** | 0 |
| `code snapshot` | 50위 밖 | **50위 밖** | 0 |
| `snippet image` | 50위 밖 | **50위 밖** | 0 |

- 13개 중 12개 그대로, `code to image` 만 3위 → 4위(재실행 1회도 4/50 — 일시 오류 아님). 상위 10개 검색어 순위는 12-26·12-28 과 사실상 동일.
- `code to image` 상위: Code OCR - Extract Code from Image (설치 8,430). `screenshot code`·`snapcode studio` 1위는 그대로.

## 3. 12-23~12-30 정리 판정 구간 변화 요약 (참고)

| 날짜 | 내려받기 | 설치 | updateCount | 평점 | 결제 | `code screenshot` / `screenshot code` / `code to image` |
|---|---:|---:|---:|---:|---:|---|
| 12-24 | 143 | 11 | 5 | 0 | 0 | 2 / 1 / 4 |
| 12-26 | 143 | 12 | 5 | 0 | 0 | 2 / 1 / 3 |
| 12-28 | 144 | 13 | 5 | 0 | 0 | 2 / 1 / 3 |
| **12-29** | **144** | **13** | **5** | **0** | **0** | **2 / 1 / 4** |

- 7일 구간 누적: 내려받기 +1(143→144) · 설치 +2(11→13) · 평점 0 · 결제 0. 12-28→12-29 하루 변동은 내려받기·설치 0, `code to image` −1위뿐.
- 12-30 11:43 48시간 회차에서 이 표와 12-30 당일 재측정으로 최종 판정한다(추가 투자 0 유지 · 마켓 업로드 v0.3.4 는 `rq-doking3-wfperm` blocked).

## 4. 재현 명령 (읽기 전용)

```bash
# 1) 확장 통계 (filterType 7, flags 914)
curl -s -X POST 'https://marketplace.visualstudio.com/_apis/public/gallery/extensionquery' \
  -H 'Accept: application/json;api-version=7.2-preview.1;excludeUrls=true' \
  -H 'Content-Type: application/json' \
  --data-binary '{"filters":[{"criteria":[{"filterType":7,"value":"pixelforge-studio.snapcode-studio"}],"pageNumber":1,"pageSize":1,"sortBy":0,"sortOrder":0}],"assetTypes":[],"flags":914}'
# 2) 키워드 순위 13개
cd /workspace/projects/snapcode-studio && python3 scripts/marketplace-rank.py --json
# 3) Polar 체크아웃 생존 확인
curl -s -o /dev/null -w '%{http_code} %{size_download}\n' -L 'https://buy.polar.sh/polar_cl_Ql9QT9p0e8rSuwsZXhlW6M9qVJViijPKFjU6L0CI0f1'
```
