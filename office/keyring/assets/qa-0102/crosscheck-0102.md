# 01-02 2일 주기 업데이트 — 교차 확인·수치 정합성 크로스체크 (도킹1)

- 시각: 2027-01-02 09:27~10:0x KST (약 40분)
- 방법: 공개 사이트 재실측(크롤 캐시 `work/qa-0102/`) + `office/agents/doking1.json`·`office/data.json`·`office/summary.json`·`office/registry/mailfeed.json` 직접 대조

## 1. 전(12-31·01-01 보고값) → 후(01-02 실측)
| 항목 | 전 | 후 (01-02 09:xx) | 어디 |
|---|---|---|---|
| 티스토리 4xx | 12-31: 링크 804 = 200 642 + 404 162 · 403 비공개 35 | **링크 806 = 200 644 + 404 162**(태그 161 + slug 1) · 기타 4xx 0 · 목록 39=사이트맵 39 | qa-0102/tistory-link-check-0102.json |
| 티스토리 연도 의존 글 | 미점검 | **제목 '2026년' 4편 · 지난해 마감 문구 2편** → 2027 전환 수정팩(패치 1~3) | qa-0102/tistory-2027-fix-pack-0102.md |
| 스레드 다음 후보 | 없음(01-02 10:00 판정 전) | **01-04 후보: 차 앞유리 성에제거제**(nimin 500ml 9,900원·리뷰 310·로켓배송) · 카드 169,013B OVER 0 · 본문 237자 | qa-0102/threads-0104-candidate.md |
| 리틀리 375px | 12-31 15:17: 링크 19 · 2,389px · 로딩 5.85~6.38초(2.5초 대기 포함) | **링크 20(쿠팡 18 302 lptag AF5697151·채널 2 200) · 2,487px · 첫 카드 y=379 · 가로 0 · alt 22/22 빈 값 · load 3.24~3.41초**(2회) | qa-0102/littly-0102-mobile375.json · littly-0102-timing.json |
| 네이버 블로그 | 07:59 오늘 7·전체 2,644 | **09:44 오늘 10·전체 2,647·이웃 40·글 23** · RSS 23편 · 2022년 글 3편 공개 · 최신 글 내부링크 0 | qa-0102/naver-0102-check.md |
| mailfeed | 12-31 18:50 · 9건 | **01-02 09:45 · 11건** (신규 2: GitHub classic PAT `keyring2-office-1209` ≈01-08 07:22 · OLIVE YOUNG GLOBAL 약관 02-01 PT) | office/registry/mailfeed.json |
| doking1 카드 | beat 01-01 18:47 · completed 12 · improve 3 | current 4건 note 갱신 · **completed 신규 1**(01-02 업데이트, 오래된 1건 archive) · **improve 신규 1**(오래된 1건 archive) — 상한 유지(12/3) | office/agents/doking1.json · office/archive/doking1/*-2027-01-02.json |
| data.json·summary.json | asOf 12-31 10:09 | **asOf 2027-01-02 09:57** · highlights 4건 01-02 값 · tistory note 806링크 · doking1 사본(completed 160자 절단) | office/data.json · office/summary.json |
| dDay | data.json 8건 D+n-1 어긋남(check_data 경고 8) | **`sync_dday.py --write` 8건 반영** → check_data 경고 0(개인정보 0) | office/data.json |

## 2. 검사
- `python3 office/check_agent.py office/agents/doking1.json` ✓ (completed 12 · improve 3 · current 6 상한 유지)
- `python3 office/check_all.py` — **실패 0 · 경고 3**(doking2 pa22 잔존 결정 · data.json 189KB · agents 216KB — 기존 경고)
- `python3 office/check_data.py` — **통과 · 개인정보 패턴 0건**(qa-0102 에 섞인 naver id → `{naver-id}` 마스킹, `{owner}` 등 자리표시자만)
- `git status` 기준 이번 작업이 건드린 파일: agents/doking1.json · data.json · summary.json · registry/mailfeed.json · archive/doking1 2개 · qa-0102/(13개)

## 3. 2회 발전적 크로스체크 (구조·매출 개선안)
1. **연도 라벨은 1월 1일 0시에 낡는다 — 제목에 연도를 박지 않는다.** 39편 중 제목에 '2026년'을 박은 3편(기초연금·월세 세액공제·모바일 주민등록증)과 "올해 신청은 12월 31일까지"·"12월 1일 전에"처럼 지난해 마감을 현재형으로 쓴 2편이 01-01부터 '작년 정보'로 검색에 걸린다. → 앞으로 **제목엔 연도 고정 금지, '2027년 기준'은 리드·표에만**; 마감·시행일은 **절대 날짜 + 상태(계류·고시 전)** 를 함께 적는다(이번 팩이 그 형식). 매년 1월 첫 회차에 "연도 의존 글" 전수 스캔을 정례화.
2. **리틀리는 로딩 3.24초의 절반 가까이가 결제 SDK다.** 느린 리소스: litt.ly main.js 1.69초 · **payple payment.js 1.67초 · gpay 1.23초** · kakao 0.52초 — 썸네일은 전건 15KB 이하로 원인이 아니다. 상품 판매가 아니라 링크 모음만 하는 페이지라 **리틀리 판매 기능을 끄면 결제 스크립트가 빠질 수 있다**(설정 확인 필요, 효과 미확정). → Q-02에 E항(결제 SDK 끄기 확인)으로 반영, C(UTM)·A(협업 제안 내리기)·D(alt 22장)는 유지.
3. **네이버 블로그 최신 글이 고립돼 있다.** 최신 12-22 대영박물관 글은 내부 링크 0(12-08 글은 2개), 해시태그 0, 그리고 RSS 23편 중 3편(13%)이 2022년 개인 글. → 최신 런던 시리즈 상호 링크 3개·태그 5~8개, 2022년 글 3편 비공개 — 전부 로그인 후 대표님 5분.
4. (보조) 티스토리 404는 12-31 패치 v2가 그대로 유효 — **오늘 재크롤로 변동 0 확인**. 4xx 해소는 여전히 카카오 로그인 1회가 열쇠.

## 4. 승인이 필요한 항목 (외부 공개 0)
1. **티스토리 카카오 로그인 1회(DKAPTCHA)** → 01-02 2027 전환 수정팩(6편 20~25분) + 12-31 4xx 패치 v2(15분).
2. **01-04 15:00 스레드 자동 발행** — 기존 평일 스케줄대로 후보(성에제거제) 사용, 15:00 회차에서 파트너스 단축링크 발급·리틀리 맨 위 블록. 19h 판정(01-02 10:00) 결과로 변수 1개 확정.
3. **리틀리 `rq-doking1-littly`**(0원·대표님 3분) — C UTM 18건 → A 협업 제안 내리기 → D alt 22장 → E 결제 SDK 설정 확인.
4. **네이버 블로그**: 2022년 글 3편 비공개 · 최신 글 내부 링크 3개·태그 추가(로그인 후).
5. **GitHub 토큰 2개**(keyring1-office-1208 ≈01-07 · keyring2-office-1209 ≈01-08) 그대로 만료(B안) 권고 유지 — 도킹 자동화 미사용.
