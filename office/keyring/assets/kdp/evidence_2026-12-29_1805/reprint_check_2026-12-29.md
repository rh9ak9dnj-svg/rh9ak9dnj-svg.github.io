# KDP 새 판 재출간 메타데이터 검사 결과 (reprint_meta_check)

- 실행 시각: 2026-12-29T18:13:12+09:00
- 후보 파일: `kdp-project/configs/reprint_candidates_2026-12-25.json`
- 판정: 후보 6건 · 통과 6 · 위반 0

## 1. 후보별 검사

| 후보 | 코드 | 검사 | 결과 | 값 |
| --- | --- | --- | --- | --- |
| `k3-A` | C1 | 제목+부제 ≤ 200 (KDP 콜론 1자) | PASS | 46+130+1 = 177자 (여유 23자) |
| `k3-A` | C1w | 199자 권장 여유 | PASS | 177자 ≤ 199 |
| `k3-A` | C2 | PDF 제목(T+": "+S) ≤ 200 | PASS | 46+2+130 = 178자 (여유 22자) |
| `k3-A` | C3 | 제목 유지 ↔ 앞표지 무변경 표시 | PASS | 제목 동일·앞표지 무변경 |
| `k3-A` | C4 | 앞표지 실물 md5 = 라이브 표지 | PASS | cover.pdf md5 3fa1dfcb · 라이브 3fa1dfcb |
| `k3-A` | C4b | 새 ISBN 바코드 자리 clean | PASS | barcode_zone: clean |
| `k3-A` | C5 | Previously published as 문구 | PASS | 87자 · 기대 문구와 일치 |
| `k3-A` | C5b | 설명 필드 맨 첫 줄 | PASS | 첫 줄 87자 · 빈 줄 뒤 본문 있음 |
| `k3-A` | C6 | Edition number ≥ 2 | PASS | edition=2 |
| `k3-A` | C7 | 시리즈 번호 유지 | PASS | 후보 1 · 현행 1 |
| `k3-A` | C8 | 금지 문구 0 | PASS | 0건 |
| `k3-A` | C9 | 사실 정합(수·연령·단면) | PASS | 숫자·연령·단면 표기 일치 |
| `k3-A` | C10 | 키워드 7칸·≤50자·중복/자매 0 | PASS | 7칸 · 최장 35자 |
| `k3-A` | C10b | 키워드가 제목·부제 밖 새 검색 축 | PASS | 7칸 모두 제목·부제에 없는 새 낱말 포함 |
| `k3-A` | C11 | ISBN | PASS | ASSIGN_AT_D1_KDP_FREE_ISBN — D+1 KDP 무료 ISBN 발급 예약(새 번호 기록) |
| `k3-B` | C1 | 제목+부제 ≤ 200 (KDP 콜론 1자) | PASS | 66+110+1 = 177자 (여유 23자) |
| `k3-B` | C1w | 199자 권장 여유 | PASS | 177자 ≤ 199 |
| `k3-B` | C2 | PDF 제목(T+": "+S) ≤ 200 | PASS | 66+2+110 = 178자 (여유 22자) |
| `k3-B` | C3 | 제목 유지 ↔ 앞표지 무변경 표시 | PASS | 제목 변경·표지 재제작 표시 |
| `k3-B` | C5 | Previously published as 문구 | PASS | 87자 · 기대 문구와 일치 |
| `k3-B` | C5b | 설명 필드 맨 첫 줄 | PASS | 첫 줄 87자 · 빈 줄 뒤 본문 있음 |
| `k3-B` | C6 | Edition number ≥ 2 | PASS | edition=2 |
| `k3-B` | C7 | 시리즈 번호 유지 | PASS | 후보 1 · 현행 1 |
| `k3-B` | C8 | 금지 문구 0 | PASS | 0건 |
| `k3-B` | C9 | 사실 정합(수·연령·단면) | PASS | 숫자·연령·단면 표기 일치 |
| `k3-B` | C10 | 키워드 7칸·≤50자·중복/자매 0 | PASS | 7칸 · 최장 35자 |
| `k3-B` | C10b | 키워드가 제목·부제 밖 새 검색 축 | PASS | 7칸 모두 제목·부제에 없는 새 낱말 포함 |
| `k3-B` | C11 | ISBN | PASS | ASSIGN_AT_D1_KDP_FREE_ISBN — D+1 KDP 무료 ISBN 발급 예약(새 번호 기록) |
| `k7-A` | C1 | 제목+부제 ≤ 200 (KDP 콜론 1자) | PASS | 37+149+1 = 187자 (여유 13자) |
| `k7-A` | C1w | 199자 권장 여유 | PASS | 187자 ≤ 199 |
| `k7-A` | C2 | PDF 제목(T+": "+S) ≤ 200 | PASS | 37+2+149 = 188자 (여유 12자) |
| `k7-A` | C3 | 제목 유지 ↔ 앞표지 무변경 표시 | PASS | 제목 동일·앞표지 무변경 |
| `k7-A` | C4 | 앞표지 실물 md5 = 라이브 표지 | PASS | cover.pdf md5 ca65bd65 · 라이브 ca65bd65 |
| `k7-A` | C4b | 새 ISBN 바코드 자리 clean | PASS | barcode_zone: clean |
| `k7-A` | C5 | Previously published as 문구 | PASS | 78자 · 기대 문구와 일치 |
| `k7-A` | C5b | 설명 필드 맨 첫 줄 | PASS | 첫 줄 78자 · 빈 줄 뒤 본문 있음 |
| `k7-A` | C6 | Edition number ≥ 2 | PASS | edition=2 |
| `k7-A` | C7 | 시리즈 번호 유지 | PASS | 후보 3 · 현행 3 |
| `k7-A` | C8 | 금지 문구 0 | PASS | 0건 |
| `k7-A` | C9 | 사실 정합(수·연령·단면) | PASS | 숫자·연령·단면 표기 일치 |
| `k7-A` | C10 | 키워드 7칸·≤50자·중복/자매 0 | PASS | 7칸 · 최장 31자 |
| `k7-A` | C10b | 키워드가 제목·부제 밖 새 검색 축 | PASS | 7칸 모두 제목·부제에 없는 새 낱말 포함 |
| `k7-A` | C11 | ISBN | PASS | ASSIGN_AT_D1_KDP_FREE_ISBN — D+1 KDP 무료 ISBN 발급 예약(새 번호 기록) |
| `k7-B` | C1 | 제목+부제 ≤ 200 (KDP 콜론 1자) | PASS | 57+129+1 = 187자 (여유 13자) |
| `k7-B` | C1w | 199자 권장 여유 | PASS | 187자 ≤ 199 |
| `k7-B` | C2 | PDF 제목(T+": "+S) ≤ 200 | PASS | 57+2+129 = 188자 (여유 12자) |
| `k7-B` | C3 | 제목 유지 ↔ 앞표지 무변경 표시 | PASS | 제목 변경·표지 재제작 표시 |
| `k7-B` | C5 | Previously published as 문구 | PASS | 78자 · 기대 문구와 일치 |
| `k7-B` | C5b | 설명 필드 맨 첫 줄 | PASS | 첫 줄 78자 · 빈 줄 뒤 본문 있음 |
| `k7-B` | C6 | Edition number ≥ 2 | PASS | edition=2 |
| `k7-B` | C7 | 시리즈 번호 유지 | PASS | 후보 3 · 현행 3 |
| `k7-B` | C8 | 금지 문구 0 | PASS | 0건 |
| `k7-B` | C9 | 사실 정합(수·연령·단면) | PASS | 숫자·연령·단면 표기 일치 |
| `k7-B` | C10 | 키워드 7칸·≤50자·중복/자매 0 | PASS | 7칸 · 최장 31자 |
| `k7-B` | C10b | 키워드가 제목·부제 밖 새 검색 축 | PASS | 7칸 모두 제목·부제에 없는 새 낱말 포함 |
| `k7-B` | C11 | ISBN | PASS | ASSIGN_AT_D1_KDP_FREE_ISBN — D+1 KDP 무료 ISBN 발급 예약(새 번호 기록) |
| `k7-C` | C1 | 제목+부제 ≤ 200 (KDP 콜론 1자) | PASS | 37+149+1 = 187자 (여유 13자) |
| `k7-C` | C1w | 199자 권장 여유 | PASS | 187자 ≤ 199 |
| `k7-C` | C2 | PDF 제목(T+": "+S) ≤ 200 | PASS | 37+2+149 = 188자 (여유 12자) |
| `k7-C` | C3 | 제목 유지 ↔ 앞표지 무변경 표시 | PASS | 제목 동일·앞표지 무변경 |
| `k7-C` | C4 | 앞표지 실물 md5 = 라이브 표지 | PASS | cover.pdf md5 ca65bd65 · 라이브 ca65bd65 |
| `k7-C` | C4b | 새 ISBN 바코드 자리 clean | PASS | barcode_zone: clean |
| `k7-C` | C5 | Previously published as 문구 | PASS | 78자 · 기대 문구와 일치 |
| `k7-C` | C5b | 설명 필드 맨 첫 줄 | PASS | 첫 줄 78자 · 빈 줄 뒤 본문 있음 |
| `k7-C` | C6 | Edition number ≥ 2 | PASS | edition=2 |
| `k7-C` | C7 | 시리즈 번호 유지 | PASS | 후보 3 · 현행 3 |
| `k7-C` | C8 | 금지 문구 0 | PASS | 0건 |
| `k7-C` | C9 | 사실 정합(수·연령·단면) | PASS | 숫자·연령·단면 표기 일치 |
| `k7-C` | C10 | 키워드 7칸·≤50자·중복/자매 0 | PASS | 7칸 · 최장 36자 |
| `k7-C` | C10b | 키워드가 제목·부제 밖 새 검색 축 | WARN | 제목·부제 단어로 이미 덮임(새 검색 축 0): maze activity book for kids ages 4-7 |
| `k7-C` | C11 | ISBN | PASS | ASSIGN_AT_D1_KDP_FREE_ISBN — D+1 KDP 무료 ISBN 발급 예약(새 번호 기록) |
| `k7-D` | C1 | 제목+부제 ≤ 200 (KDP 콜론 1자) | PASS | 37+149+1 = 187자 (여유 13자) |
| `k7-D` | C1w | 199자 권장 여유 | PASS | 187자 ≤ 199 |
| `k7-D` | C2 | PDF 제목(T+": "+S) ≤ 200 | PASS | 37+2+149 = 188자 (여유 12자) |
| `k7-D` | C3 | 제목 유지 ↔ 앞표지 무변경 표시 | PASS | 제목 동일·앞표지 무변경 |
| `k7-D` | C4 | 앞표지 실물 md5 = 라이브 표지 | PASS | cover.pdf md5 ca65bd65 · 라이브 ca65bd65 |
| `k7-D` | C4b | 새 ISBN 바코드 자리 clean | PASS | barcode_zone: clean |
| `k7-D` | C5 | Previously published as 문구 | PASS | 78자 · 기대 문구와 일치 |
| `k7-D` | C5b | 설명 필드 맨 첫 줄 | PASS | 첫 줄 78자 · 빈 줄 뒤 본문 있음 |
| `k7-D` | C6 | Edition number ≥ 2 | PASS | edition=2 |
| `k7-D` | C7 | 시리즈 번호 유지 | PASS | 후보 3 · 현행 3 |
| `k7-D` | C8 | 금지 문구 0 | PASS | 0건 |
| `k7-D` | C9 | 사실 정합(수·연령·단면) | PASS | 숫자·연령·단면 표기 일치 |
| `k7-D` | C10 | 키워드 7칸·≤50자·중복/자매 0 | PASS | 7칸 · 최장 31자 |
| `k7-D` | C10b | 키워드가 제목·부제 밖 새 검색 축 | PASS | 7칸 모두 제목·부제에 없는 새 낱말 포함 |
| `k7-D` | C11 | ISBN | PASS | ASSIGN_AT_D1_KDP_FREE_ISBN — D+1 KDP 무료 ISBN 발급 예약(새 번호 기록) |

## 2. 자수 시뮬레이션

| 후보 | 제목 자수 | 부제 자수 | 합계(KDP 콜론 1) | 여유(200) | PDF 제목(": ") | 표시 제목 미리보기 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `k3-A` | 46 | 130 | 177 | 23 | 178 | Scissor Skills Activity Book for Kids Ages 3-5: Cut, Color & Paste: 47 One-Sided Cutting Practice Pages with 4… |
| `k3-B` | 66 | 110 | 177 | 23 | 178 | Scissor Skills Activity Book for Kids Ages 3-5: Cut, Color & Paste: 47 One-Sided Cutting Practice Pages with 4… |
| `k7-A` | 37 | 149 | 187 | 13 | 188 | Cut and Solve Mazes for Kids Ages 4-7: 48 Cut-Out Maze Cards in 4 Skill Levels — Maze Activity Book, Cut the C… |
| `k7-B` | 57 | 129 | 187 | 13 | 188 | Cut and Solve Mazes: Maze Activity Book for Kids Ages 4-7: 48 Cut-Out Maze Cards in 4 Skill Levels — Cut the C… |
| `k7-C` | 37 | 149 | 187 | 13 | 188 | Cut and Solve Mazes for Kids Ages 4-7: 48 Cut-Out Maze Cards in 4 Skill Levels — Maze Activity Book, Cut the C… |
| `k7-D` | 37 | 149 | 187 | 13 | 188 | Cut and Solve Mazes for Kids Ages 4-7: 48 Cut-Out Maze Cards in 4 Skill Levels — Maze Activity Book, Cut the C… |

## 3. 현행 라이브 5권 점검

| 책 | 제목 | 부제 | 합계 | PDF 제목 | 키워드 | 최장 키워드 | 비고 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1호 워드서치 | 35 | 48 | 84 | 85 | 7 | 34 | — |
| 3호 가위놀이 (Book #1) | 46 | 103 | 150 | 151 | 7 | 35 | ⚠ 단면 책인데 제목·부제에 one-sided 표기 없음 |
| 2권 컷&페이스트 (Book #2) | 45 | 133 | 179 | 180 | 7 | 38 | — |
| 7호 미로 (Book #3) | 37 | 133 | 171 | 172 | 7 | 31 | ⚠ one-sided 키워드(카드 앞뒤 인쇄 책): ['one sided activity pages'] |
| 4호 카쿠로 | 24 | 66 | 91 | 92 | 7 | 34 | — |
