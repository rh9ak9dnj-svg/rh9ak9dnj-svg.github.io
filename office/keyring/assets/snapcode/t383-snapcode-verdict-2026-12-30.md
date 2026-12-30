# T-383② 1호 SnapCode Studio — 12-23~12-30 정리 판정 (1쪽)

- 작성: 2026-12-30 10:15 KST · 도킹3 · 회차 `R-2026-12-30-1000` · 인박스 `T-383` ②
- 목적: 12-23~12-30 정리 판정 구간의 최종 근거와 권고 1개.
- 판정 기준(2026-12-02 18:30 구조조정): `v0.3.0` 재배포(12-02 19:07) 후 **3~4주 내 유료 전환 0이면 정리**, 판정 기한 **2026-12-23~12-30**.
- 읽기 전용 실측 1회(12-30 10:07~10:11 KST) — Marketplace 게시·수정 **0** · 확장/명령 실행 **0** · 결제·구매 **0** · 공개 파일 수정 **0**.
- 도구: VS Code Marketplace 공개 `extensionquery` API(filterType 7, flags 914) · `scripts/marketplace-rank.py --json`(filterType 10, relevance, 50건) · Polar 체크아웃 GET 1회.

## 1. 12-30 실측 vs 기준선(12-24·12-28·12-29)

| 항목 | 12-24 | 12-28 기준선 | 12-29 기준선 | **12-30 실측** | 12-24→12-30 |
|---|---:|---:|---:|---:|---:|
| 내려받기 `downloadCount` | 143 | 144 | 144 | **146** | **+3** (12-29→12-30 +2) |
| 설치 `install` | 11 | 13 | 13 | **13** | **+2** (12-29→12-30 0) |
| `updateCount` | 5 | 5 | 5 | **5** | 0 |
| 평점 | 0 | 0 | 0 | **0** (`ratingcount` 없음 · `weightedRating` 4.4444 값만 잔존) | 0 |
| 버전 | v0.3.3 | v0.3.3 | v0.3.3 | **v0.3.3** (2026-12-07T08:38:53Z · versions[0]) | 0 |
| 결제 | 0 | 0 | 0 | **0** | 0 |
| 트렌딩 daily/weekly/monthly | — | 0/0/0 | 0/0/0 | **0/0/0** | — |

- 원본 통계(12-30 10:07 KST 응답): `downloadCount 146.0` · `install 13.0` · `updateCount 5.0` · `trendingdaily 0.0` · `trendingmonthly 0.0` · `trendingweekly 0.0` · `weightedRating 4.444463021469916`(ratingcount 없음 → 평점 표시 0) · flags `validated, public`.
- 결제 0: Polar 판매자 주문 API 토큰은 이 환경에 없다(`POLAR_ORGANIZATION_ID`·`POLAR_CHECKOUT_URL`·`POLAR_LICENSE_BENEFIT_ID`만 존재) → 주문 목록 직접 조회 불가. 대신 ① `$9` 체크아웃 링크 GET **200** · 50,394 B · `SnapCode Studio Pro`·`$9` 표시(판매 경로 생존) ② 12-29 12:30 이후 Gmail·NAVER·Junk 신규 메일 중 결제·정산 통지 **0**(T-383⑤ 메일 점검) ③ 이전 회차 기준선 0 → **결제 0 유지**로 판정한다(새 결제가 있었다면 Polar 영수증 메일 또는 별도 보고가 있어야 한다).
- 12-30 `downloadCount` +2(144→146)는 설치 0과 함께 왔다 — 내려받기만 늘고 설치는 그대로다.

## 2. 키워드 순위 — 12-29와 13/13 동일 (10:09~10:11 KST)

| 검색어 | 12-29 | **12-30** |
|---|---:|---:|
| `code screenshot` | 2/50 | **2/50** |
| `screenshot code` | 1/50 | **1/50** |
| `code to image` | 4/50 | **4/50** |
| `code image` | 40/50 | **40/50** |
| `beautiful code screenshot` | 12/50 | **12/50** |
| `code screenshot generator` | 6/50 | **6/50** |
| `code image generator` | 20/50 | **20/50** |
| `code snippet image` | 31/50 | **31/50** |
| `snapcode` | 6/10 | **6/10** |
| `snapcode studio` | 1/50 | **1/50** |
| `code screenshots` | 50위 밖 | **50위 밖** |
| `code snapshot` | 50위 밖 | **50위 밖** |
| `snippet image` | 50위 밖 | **50위 밖** |

- 상위 노출(`code screenshot` 2위·`screenshot code` 1위·`code to image` 4위)이 12-07 이후 3주 넘게 유지되는데도 유료 전환은 0이다.

## 3. 12-23~12-30 구간 추이

| 날짜 | 내려받기 | 설치 | updateCount | 평점 | 결제 | `code screenshot` / `screenshot code` / `code to image` |
|---|---:|---:|---:|---:|---:|---|
| 12-24 | 143 | 11 | 5 | 0 | 0 | 2 / 1 / 4 |
| 12-26 | 143 | 12 | 5 | 0 | 0 | 2 / 1 / 3 |
| 12-28 | 144 | 13 | 5 | 0 | 0 | 2 / 1 / 3 |
| 12-29 | 144 | 13 | 5 | 0 | 0 | 2 / 1 / 4 |
| **12-30** | **146** | **13** | **5** | **0** | **0** | **2 / 1 / 4** |

- 7일 구간 누적: 내려받기 **+3**(143→146) · 설치 **+2**(11→13) · 평점 **0** · 결제 **0**. 설치 증가는 12-24~12-28 사이에 이미 끝났고 12-29·12-30 이틀 연속 0이다.

## 4. 판정 권고 (1개): **정리**

**정리** — 추가 투자 중단·현 상태 0원 동결을 권고한다. 마켓 삭제·비공개 전환 등 외부 변경은 대표님 승인 전까지 실행 0(이 회차 실행 0).

근거:
1. **4주 유료 전환 0** — `v0.3.0` 라이브 12-02 19:07부터 28일(4주) 동안 결제 0·평점 0. 12-02 구조조정에서 정한 정리 조건(3~4주 내 유료 전환 0)을 그대로 충족했다.
2. **전환 신호 없음** — 최근 7일 +3 내려받기·+2 설치는 12-28에 멈췄고 updateCount 0·평점 0·결제 0. `$9` 판매 경로는 살아 있으나 구매 0.
3. **노출 대비 퍼널이 얇다** — `code screenshot` 2위·`screenshot code` 1위·`code to image` 4위로 상위 노출이 3주 넘게 고정인데도 총 146 내려받기·13 설치·0 결제. 추가 순위·문구 투자의 기대값이 낮다.
4. **개발 경로도 이미 막혀 있다** — `v0.3.4` 패키지는 있으나 마켓 업로드는 `rq-doking3-wfperm`(`blocked`)에 묶여 있고, 12-13 이후 2주 넘게 마켓 수치가 그대로다.

## 5. 0원 유지 조건 (정리 실행 시)

- **비용 0 유지**: VS Code Marketplace 리스팅은 무료, Polar는 거래 수수료만(고정비 0), 서버·호스팅 없음 → 현 상태 유지 비용 **월 0원**.
- **추가 투자 0**: 새 코드·순위/문구 작업·광고·유료 프로모션·새 채널(Open VSX 등) 투입 0. `v0.3.4` 업로드도 승인 전까지 0(`rq-doking3-wfperm` blocked 유지).
- **외부 변경 0**: 마켓 리스팅·Polar `$9` 링크는 그대로 둔다. 삭제·비공개·가격 변경은 대표님 승인 사항으로 이번 회차에는 하지 않는다.
- **재검토 트리거(하나라도 나오면 재개 검토)**: 유료 결제 1건 · 평점/리뷰 1건 · 설치 주간 +5 이상. 없으면 추가 작업 0을 유지한다. 유료 인프라(고정비)가 필요해지는 시점에 즉시 중단한다.

## 6. 재현 명령 (읽기 전용)

```bash
# 1) 확장 통계 (filterType 7, flags 914)
curl -s -X POST 'https://marketplace.visualstudio.com/_apis/public/gallery/extensionquery' \
  -H 'Accept: application/json;api-version=7.2-preview.1;excludeUrls=true' \
  -H 'Content-Type: application/json' \
  --data-binary '{"filters":[{"criteria":[{"filterType":7,"value":"pixelforge-studio.snapcode-studio"}],"pageNumber":1,"pageSize":1,"sortBy":0,"sortOrder":0}],"assetTypes":[],"flags":914}'
# 2) 키워드 순위 13개
cd /workspace/projects/snapcode-studio && python3 scripts/marketplace-rank.py --json
# 3) Polar $9 체크아웃 생존 확인
curl -s -o /dev/null -w '%{http_code} %{size_download}\n' -L 'https://buy.polar.sh/polar_cl_Ql9QT9p0e8rSuwsZXhlW6M9qVJViijPKFjU6L0CI0f1'
```

## 7. 확정 — `12-30 16:00` 회차 `T-387` ①: **결재 없이 `0원 동결 유지`로 닫는다** (2026-12-30 12:15~12:30 KST)

- 인박스 `T-387` ①(「1호 SnapCode 정리 판정 1쪽을 대표님 결재로 올릴지 확정 — 0원 요청 1건을 requests 에 새 id 로 상정하거나, 결재 없이 동결 유지로 닫는다」)에 대한 답: **결재 상정 없이 `0원 동결 유지`로 확정**한다. 새 결재 카드(`requests`) 추가 **0** → `requests 7` 유지 (`Q-01~Q-07` blocked 그대로).
- 확정 사유:
  1. §4 판정(정리)은 이미 **추가 투자 중단·현 상태 0원 동결**이고, 외부 삭제·비공개 전환은 어차피 대표님 승인 전 실행 0이다. 지금 필요한 것은 새 결재가 아니라 **0원으로 가만히 두는 것**이다.
  2. 대표님에게 미응답 `0원` 결재가 이미 7건(`Q-01~Q-07`, `rq-doking3-*`) 쌓여 있다 — 8번째 카드를 더해도 결정이 늦어질 뿐이다.
  3. ⑤번(`Q-01~Q-07 blocked · requests 7 유지`)과 정합한다.
- 확정 근거 수치(12-30 10:07~10:11 KST 실측, §1·§3): 내려받기 **146** · 설치 **13** · `updateCount` **5** · 평점 **0** · 결제 **0** · 버전 **v0.3.3**(2026-12-07T08:38:53Z) · **4주 유료 전환 0**(`v0.3.0` 12-02 19:07 라이브 이후 28일) · 순위 13/13 동일(`code screenshot` 2/50 · `screenshot code` 1/50 · `code to image` 4/50).
- 유지 조건(§5 그대로): 추가 투자 0 · 비용 0 · 외부 변경 0. 재검토 트리거(유료 결제 1건 · 평점/리뷰 1건 · 설치 주간 +5 이상)가 하나라도 나오면 재개 검토.
- **예외 1줄**: 외부 삭제·비공개 전환이 필요해지는 경우에만(예: 마켓 정책 위반 통지·보안 문제) 추후 별도 결재를 올린다.
- 이 회차 실행: 외부 변경 **0**(마켓 삭제·비공개·가격 변경 없음), `requests` 추가 **0**.
