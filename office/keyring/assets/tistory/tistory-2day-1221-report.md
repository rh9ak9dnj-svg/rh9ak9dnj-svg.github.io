# 🚀 12-21 2일 주기 대규모 퀄리티 업데이트 — 도킹1 보고 (저장소 증거본)

- 시작: 2026-12-21 09:27 KST · 완료: 2026-12-21 10:05 KST (총 약 38분, 브라우저 독립 세션 → `browser_close`)
- 커밋: `6fefede` (origin/main) · `check_data`·`check_agent`·`check_all` 실패 0·경고 0 · 라이브 `office/summary.json` 배포 확인(asOf 2026-12-21T09:59:46+09:00 · 티스토리 74/36/3/35 · pendingApprovals 16)
- 범위: 티스토리 「생활의 기술」 (404 원인 규명 포함) · 스레드 @doking.note → 리틀리 · WonBack · 네이버 블로그 「도킹노트」 · office 사무실 데이터 · Drive 01·04

## ① 문제·부족점 (실측)

| 항목 | 실측 (12-21) | 비고 |
|---|---|---|
| GSC 404 알림 | 12-21 07:28 「찾을 수 없음(404) 일부 미해결」 (메일 1a29591cebf90f4d) | 사이트맵 45 URL 200 · 내부 링크 264개 중 **404 18개** |
| 404 ① 글 링크 | 글 16·31·52가 글 49 옛 slug `...잠금-대비`를 링크 | 실제 글 49 slug `...잠김-대비` (200) |
| 404 ② 태그 링크 | 사이드바 `<s_random_tags>` 30개 중 **17개가 404** | 공개 글 36편 전부에 링크 → 링크 인스턴스 17×36=612 |
| 티스토리 54번 (12-20) | 라이브 **75점** · P0 1(S2 공식 출처 0) · P1 1(S4) | 로그인 DKAPTCHA 차단으로 보강 대기 (12-20 준비분 100점 시뮬) |
| 티스토리 35번 (12-21 07:00) | 공개 전환·**100점** · P0 0 · P1 0 | 4,678자 · 공식 3 · 직접 캡처 1 · alt 4/4 · meta 400자 |
| 티스토리 공개 36편 | 평균 **46.7점** · 100점 5편(63·67·69·57·35) | 37 → 88점 · 54 → 75점 · 25점 이하 11편 |
| 스레드 → 리틀리 | 30일 조회 12,901(+10.1%) · 리틀리 7일 31뷰 **0클릭** | 리틀리 뷰의 절반(미국 10·아일랜드 5·Boardman 10)은 링크 미리보기 크롤러 추정, `l.threads.com` 1방문 0클릭 |
| 4:5 카드 가독성 | 12-14~12-18 5장 전부 본문 27~33px·출처 20px | 375px 환산 본문 9.4~11.5px·출처 6.9px (확대 없이 읽기 어려움), 보조 회색 대비 4.1:1 |
| 사무실 정합성 | `pendingApprovals` 15 vs 열린 요청 16 | 도킹2 `rq-doking2-pa29`(T-309) 누락, `summary.json` 12-19 기준, dDay 8건 어긋남 |
| Drive `04_보안·작업_로그` | 12-13 10:30 이후 갱신 없음 | 12-14~12-20 계정 작업 기록 누락 |

## ② 실제 개선 내역 (전후)

1. **티스토리 404 원인 규명 + 재발 방지 도구** — 공개 크롤링으로 404 18건을 전부 특정(`tistory-link-check-1221.json`): 글 3편의 옛 slug 링크 + 사이드바 랜덤 태그 위젯의 고아 태그 17개. 로그인 후 바로 적용할 **수정 팩**(`tistory-404-fix-pack.md`: 글 3편 교체 HTML, 스킨 위젯 삭제안·검증 태그 13개 정적 목록안)과 새 검사기 **`analysis/tistory_link_check.py`**(저장소 사본 `tistory/tistory_link_check.py`)를 만들었다. 라이브 편집은 로그인 DKAPTCHA(09:32 1회 시도 즉시 차단)로 blocked — 편집 0건.
2. **스레드 15:00 발행 파이프라인 개선 2건 (실제 반영)** — `scheduled-actions/🧵-스레드-평일-15시-자동-발행/action.md` §6·§7 + `notes.md` 신설:
   - **4:5 카드 최소 글자 규격**: 헤드라인 ≥72 · 본문·값 ≥40 · 박스 ≥34 · 라벨 ≥28 · 출처 ≥26px(375px 환산 25 / 13.9 / 11.8 / ~10 / 9.0px), 보조 회색 (110,104,95) 대비 5.03:1, 표 5줄·박스 2항목 이하. 규격 데모 재렌더 `qa-1221/card-1221-spec-after.png` (전) 본문 10.4px → (후) 13.9px.
   - **T-308 첫 답글 링크 문장 B안**: 12-21 회차는 리틀리·UTM 그대로 두고 첫 답글 첫 줄에 한 문장 CTA로 링크를 먼저 둔다. 12-18 A안 3시간(9·8·0·0)·52시간(14·12명·프로필 0)을 기준선으로 `notes.md`에 기록 → 15:00 자동 발행이 이 규칙을 읽고 실행.
3. **사무실·Drive 동기화** — `summary.json`·`data.json` meta를 12-21 실측으로 갱신(티스토리 74/36/3/35·네이버 21·이웃 37·조회 2,126·오늘 16), dDay 8건 재계산, `pendingApprovals` 15→**16**(rq-doking2-pa29 추가), `rq-doking1-littly` 4건→**8건** 정정(상품 링크 8개 전부 UTM 없음 실측), `mailfeed` 8→9건(GSC 404), `doking1` 카드 ack R-2026-12-21-1000. `check_data`·`check_agent`·`check_all` 모두 실패 0 · 경고 0.
4. **Drive 01_도킹1234_전체현황판** — 기준 시각 12-19 10:10 → **12-21 10:10**, 「12-21 동기화 점검」 절 추가(14,395 → 17,128자, modifiedTime 2026-12-21T01:01:15Z).
5. **Drive 04_보안·작업_로그** — 12-13 이후 첫 갱신. 12-21 실패 로그인 1회·업데이트 작업·GSC 미접속 기록 추가(7,444 → 8,277자, modifiedTime 2026-12-21T01:01:26Z).
6. **크로스체크(공개 화면)** — WonBack 라이브 데스크톱 1440·모바일 390: 오류 0·넘침 0·메타 53/150·59/144·FAQ 9=9·계산기 6종 정상·사이트맵 11/11 200(Googlebot UA 200). `wonback.pages.dev` 는 타사 사이트(캐나다 창호업체)이며 우리 WonBack 은 `rh9ak9dnj-svg.github.io` 임을 확인. 네이버 블로그 375px 가로 0·로딩 5.25초·글 21·이웃 37·미답변 댓글 2건 유지. 리틀리 375px 로딩 3.91초·가로 0·상품 8+블로그 2.

## ③ 대표님 승인·로그인 대기

- **티스토리 로그인(DKAPTCHA)**: 404 수정 팩(글 3편 slug 교체 + 사이드바 태그 위젯) · 54번 block-54 반영 · 저점 2편(entry 5·3) 반영 — 로그인만 열리면 약 15분.
- **리틀리 상품 링크 UTM 8건**(rq-doking1-littly, 대표님 3분 작업) — 관리 화면에서 상품별 utm_content 추가.
- **도킹3(WonBack) 이관 제안**: GSC 「사이트맵 가져올 수 없음」은 실측상 sitemap.xml 200(application/xml, Googlebot UA 200)·XML 정상·11/11 URL 200 이므로 GSC 에서 삭제 후 재제출 확인 필요. 페이지 이미지 0장(og:image 만 있음) → 본문 스크린샷 1~2장 추가 검토.
- **티스토리 12-15 이전 공개 30편 보강** 제안 유지(평균 36.9점).

## ④ 증거 파일 (`office/keyring/assets/qa-1221/`)

`tistory-404-audit-1221.json` · `tistory-404-fix-pack.md` · `tistory-link-check-1221.json` · `tistory_link_check.py` · `lint-summary-1221.json` · `live-meta-1221.json`(`tistory/live-meta-1221.json`) · `threads-funnel-1221.json` · `card-readability-1221.json` · `card-1221-spec-after.png` · `littly-audit-1221.json` · `littly-1221-mobile-375-fold.png` · `littly-1221-mobile-375-full.png` · `naver-audit-1221.json` · `naver-comments-1221.json` · `naver-1221-home-mobile.png` · `wonback-live-audit.json` · `wonback-interact.json`
