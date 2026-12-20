# T-304 준비 현황 (12-20 12:50 KST, 편집 대기 — 티스토리 로그인 캡차 차단)

## 차단 사유
- 원격 브라우저에 티스토리 관리자 세션이 없음(12-19 09:30까지 로그인돼 있던 세션 소멸). `manage/post/54` → `www.tistory.com/auth/login` 리다이렉트.
- 볼트에 tistory.com 로그인 없음. kakao.com(`dohoons2@kakao.com`, 비밀번호 저장)로 카카오계정 로그인 시도 → DKAPTCHA(지도 캡차) 표시. 60초×2 대기 후에도 유지 → 규칙상 캡차를 직접 풀지 않고 중단.
- QR 로그인(`accounts.kakao.com/qr_login`) 2회 발급(유효 5분) — 사용자 확인 없음. 25분 뒤 같은 비밀번호로 재로그인 시도 → 동일 캡차 재표시. 추가 반복 중단.

## 로그인 없이 끝낸 준비
1. 54번(전세보증금 반환보증): 현재 라이브 75점·P0 1(S2)·P1 1(S4) — before: `work/qa-1220/lint-54-before.json`, `t54-before.html`.
   - 수정안 `work/qa-1220/block-54.html`: 「이 글의 근거 자료」 표(공식 링크 4도메인 khug.or.kr·law.go.kr·hf.go.kr·gov.kr) + 「보증료 계산 예시」 표 + 「보증금 못 받을 때 청구 체크리스트」 표.
   - 새 직접 캡처 `work/qa-1220/cap-54-law-rental32-1200.png` (국가법령정보센터 주택임대차보호법 제3조의2 보증금의 회수, 1200×591).
   - 오프라인 시뮬레이션: 100점·P0 0·P1 0 (`work/qa-1220/sim_after.py`).
2. entry 5 「부모급여와 아동수당, 2026년에 얼마를 언제 받나」(12-19 감사 12점 — 12-15 이전 30편 최저점):
   - before: `work/qa-1220/t5-before.html` (12점·P0 3·S1/S1b/S2/S3/S4/S5/S7 실패).
   - 첫 4문단 병합 + 95자 문장 추가로 398자 마침표 경계: `work/qa-1220/intro-5-new.txt`.
   - `work/qa-1220/block-5.html`: 근거자료 표(mohw.go.kr·bokjiro.go.kr·law.go.kr) + 부모급여 계산 예시 표 + 신청 전 확인 체크리스트 + FAQ 4문항.
   - 직접 캡처 후보 `work/qa-1220/cap-5-mohw-parentpay-1200.png`(보건복지부 부모급여), `cap-5-mohw-childallow-1200.png`(보건복지부 아동수당).
   - 시뮬레이션 100점.
3. entry 3 「자동차세 연납, 1월에 내면 얼마나 아낄까」(25점 동점 10편 중 S6 통과·최신 발행 기준 선택):
   - before: `work/qa-1220/t3-before.html` (25점·P0 3·S1/S1b/S2/S3/S4/S5 실패).
   - 첫 5문단 병합 + 81자 문장 추가 398자 마침표: `work/qa-1220/intro-3-new.txt`.
   - `work/qa-1220/block-3.html`: 근거자료 표(law.go.kr 제128조·wetax.go.kr·110.go.kr·mois.go.kr) + 연납 공제 계산 예시 표 + 체크리스트.
   - 직접 캡처 `work/qa-1220/cap-3-law-localtax128-p3-1200.png` (지방세법 제128조 제3항 연납 공제 조문).
   - 시뮬레이션 100점.

## 공식 URL 실측(12-20, curl/Playwright 200)
- https://www.khug.or.kr/jeonse/index.jsp 200
- https://www.law.go.kr/법령/주택임대차보호법 200 · /지방세법/제128조 200 · /아동수당법 200
- https://www.hf.go.kr/ 200 · https://www.gov.kr/ 200
- https://mohw.go.kr/menu.es?mid=a10711030100 200 · https://www.mohw.go.kr/menu.es?mid=a10711030600 200
- https://www.bokjiro.go.kr/ 200 · https://www.wetax.go.kr/ 200 · https://www.mois.go.kr/ 200 · https://110.go.kr/data/counselView.do?num=A01_660057 200
