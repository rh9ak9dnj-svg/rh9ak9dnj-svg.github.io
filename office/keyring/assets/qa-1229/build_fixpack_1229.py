#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-29 Tistory 100점 수정팩 v1 빌더 — 12-15 이전 저점수 2편(08 에너지바우처 · 03 자동차세 연납).

무엇을 고치나
 A. 인트로 5문단 → 398자 한 문단(티스토리 meta description 398자+'..' 규칙에 맞춰 문장 접합·목차·절단 제거)
 B. 💡 1분 핵심 요약 박스(목차 바로 아래 · answer-first GEO)
 C. 이 글의 근거 자료 표(공공기관 1차 출처 링크 + 직접 캡처 1장 + 기준일 주석)
 D. 계산 예시 표 · 신청 전 체크리스트 표 (자체 가치)
 E. 내부 링크 2 → 4개(전부 200 확인)
 F. 03 자동차세 연납: 2026년 값(1/14~2/4 · 4.57% · 윤년 366일) → 2027년 기준(1/16~2/1 · 4.58% · 평년 365일)으로 정정
 G. '7. 결론:' 상투어·'첫째, 둘째,' 나열 제거
"""
import re, html, json, importlib.util, os, urllib.parse

spec = importlib.util.spec_from_file_location("lint", "/workspace/analysis/tistory_lint_1215.py")
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

BASE = "/workspace/work/qa-1229"
SRC = f"{BASE}/tistory"
OUT = f"{BASE}/fixpack-v1"
os.makedirs(OUT, exist_ok=True)

T = '<table style="border-collapse: collapse; width: 100%; margin: 20px 0;" data-ke-align="alignLeft">\n<tbody>\n{rows}\n</tbody>\n</table>'
H2 = '<h2 data-ke-size="size26">{}</h2>'
P = '<p data-ke-size="size16">{}</p>'


def tbl(header, rows):
    h = "<tr>" + "".join("<th>%s</th>" % c for c in header) + "</tr>"
    body = "\n".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows)
    return T.format(rows=h + "\n" + body)


def fig(fname, alt):
    return '<p><figure class="imageblock alignCenter" data-filename="%s"><span><img src="%s" alt="%s" /></span></figure></p>' % (fname, fname, alt)


def summary_box(rows, title="💡 1분 핵심 요약"):
    trs = "\n".join(
        '<tr>\n<td style="width: 28%%;"><b>%s</b></td>\n<td>%s</td>\n</tr>' % (a, b) for a, b in rows)
    return ('<div style="background: #f5f7fa; border: 1px solid #dfe4ec; border-radius: 8px; padding: 20px 22px; margin: 28px 0 24px;">\n'
            '<h2 style="font-size: 24px; font-weight: bold; color: #1b365d; line-height: 1.35; margin: 0 0 14px; padding: 0; border: 0;" data-ke-size="size26">%s</h2>\n'
            '<table style="border-collapse: collapse; width: 100%%; margin: 0;" data-ke-align="alignLeft">\n<tbody>\n%s\n</tbody>\n</table>\n</div>' % (title, trs))


# ---------------------------------------------------------------- 08 에너지바우처
EV_INTRO = ("겨울 난방비 고지서를 열어 보고 한숨이 나오는 달이 있습니다. 전기요금과 도시가스 요금이 함께 오르면 아무리 아껴도 부담이 줄지 않습니다. "
            "이런 가구를 위해 냉·난방 비용을 미리 넣어 주는 제도가 에너지바우처입니다. 나중에 돌려받는 방식이 아니라 바우처로 요금을 먼저 차감하는 구조입니다. "
            "그래서 대상이 되고도 신청하지 않으면 받지 못합니다. 2026년 신청은 12월 31일에 끝나고, 소득기준과 세대원 특성기준을 모두 충족해야 받을 수 있습니다. "
            "금액은 1인 세대 295,200원부터 4인 이상 세대 701,300원까지입니다. 아래에 대상 조건, 세대별 금액, 사용 기간, 신청 절차를 순서대로 정리했습니다. "
            "등본에 올라온 세대원 수가 금액을 정하니까, 신청 전에 주민등록등본부터 꼭 떼어 확인하시길 권합니다.")

EV_SUMMARY = summary_box([
    ("신청 기간", "2026년 6월 15일 ~ <b>12월 31일</b> · 읍·면·동 행정복지센터 또는 복지로"),
    ("대상", "생계·의료·주거·교육 급여 중 하나 이상 수급 <b>+</b> 세대원 특성기준(노인·영유아·장애인·임산부·중증질환·한부모·소년소녀가정·다자녀) 모두 충족"),
    ("지원금", "1인 세대 <b>295,200원</b> ~ 4인 이상 세대 <b>701,300원</b> · 2026년 7월 1일 ~ 2027년 5월 31일 사용"),
])

EV_BLOCKS = "\n".join([
    H2.format("이 글의 근거 자료"),
    P.format("수치와 기준은 아래 1차 자료에서 확인했습니다. 궁금한 항목은 원문에서 다시 볼 수 있게 링크를 붙였습니다."),
    tbl(["확인한 내용", "1차 자료", "맡은 부분"], [
        ["신청 기간·지원금·사용 기간",
         '<a href="https://www.energy.or.kr/front/conts/105001004002000.do" target="_blank" rel="noopener">한국에너지공단 에너지바우처 사업 안내</a>',
         "신청 2026.6.15~12.31 · 사용 2026.7.1~2027.5.31 · 세대원 수별 금액"],
        ["대상 요건·근거 법령",
         '<a href="https://www.gov.kr/portal/rcvfvrSvc/dtlEx/B55353000001" target="_blank" rel="noopener">정부24 보조금24 에너지바우처</a>',
         "소득기준·세대원 특성기준 · 에너지법 제16조의2~제16조의4"],
        ["신청 방법·온라인 신청",
         '<a href="https://www.bokjiro.go.kr" target="_blank" rel="noopener">복지로</a>',
         "읍·면·동 방문 신청, 복지로 온라인 신청"],
        ["잔액·사용 내역 확인",
         '<a href="https://www.energyv.or.kr" target="_blank" rel="noopener">에너지바우처 누리집</a>',
         "잔액·사용 내역 조회 · 통합상담센터 1600-3190"],
        ["근거 법령 원문",
         '<a href="https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EC%97%90%EB%84%88%EC%A7%80%EB%B2%95" target="_blank" rel="noopener">국가법령정보센터 에너지법</a>',
         "제16조의2 에너지바우처 지원 등"],
    ]),
    fig("cap-08-energyvoucher.png", "한국에너지공단 에너지바우처 사업 안내 페이지 직접 캡처"),
    P.format("※ 기준일 2026년 12월 29일. 한국에너지공단 사업 안내와 정부24 보조금24, 에너지법 조문을 기준으로 정리했고, 실제 대상 여부는 주민센터나 통합상담센터(1600-3190) 조회로 확인해야 합니다."),
    H2.format("세대원 수별 지원금 계산 예시"),
    P.format("금액은 주민등록표 등본에 올라 있는 세대원 수로 정해집니다. 괄호 안 금액은 연탄쿠폰·연탄전환 바우처나 긴급복지 연료비 지원을 함께 받는 세대에 적용되는 하절기 한정 금액입니다."),
    tbl(["세대원 수", "연 총 지원금", "하절기 한정 금액", "남은 기간(2026.10.1~2027.5.31)"], [
        ["1인 세대", "295,200원", "40,700원", "동절기 난방비 차감 또는 카드 결제"],
        ["2인 세대", "407,500원", "58,800원", "동절기 난방비 차감 또는 카드 결제"],
        ["3인 세대", "532,700원", "75,800원", "동절기 난방비 차감 또는 카드 결제"],
        ["4인 이상", "701,300원", "102,000원", "동절기 난방비 차감 또는 카드 결제"],
    ]),
    P.format("예시 1 — 1인 세대가 12월에 신청해 도시가스 요금 차감을 고르면, 잔액 295,200원에서 사용 기간(2027년 5월 31일까지) 안에 고지된 가스요금이 먼저 빠집니다. 기간이 끝나면 남은 금액은 소멸합니다."),
    P.format("예시 2 — 4인 이상 세대가 국민행복카드 결제를 고르면 등유·LPG·연탄·전기·도시가스를 701,300원 한도에서 직접 결제합니다. 지역난방은 카드 결제로 쓸 수 없습니다."),
    H2.format("신청 전 확인 체크리스트"),
    tbl(["확인 항목", "기준", "어디서 확인하나"], [
        ["소득기준", "생계·의료·주거·교육 급여 중 하나 이상 수급", "주민센터, 복지로"],
        ["세대원 특성", "노인(1961.12.31 이전 출생)·영유아·장애인·임산부·중증질환자·한부모·소년소녀가정·다자녀 중 하나", "주민등록등본"],
        ["세대원 수", "등본에 등재된 세대원 수(1인 295,200원 ~ 4인 이상 701,300원)", "주민등록등본"],
        ["신청 기한", "2026년 12월 31일까지", "한국에너지공단 안내"],
        ["사용 기한", "2026년 7월 1일 ~ 2027년 5월 31일", "에너지바우처 누리집"],
    ]),
])

# ---------------------------------------------------------------- 03 자동차세 연납
TAX_INTRO = ("12월은 자동차세를 내는 달입니다. 배기량에 따라 20만원에서 40만원 안팎이 한 번에 나가니 부담이 큽니다. 같은 세금을 1월에 미리 내면 4%대의 공제를 받습니다. "
             "위택스에서 신청 한 번이면 끝나고, 따로 준비할 서류도 없습니다. 공제율은 남은 기간에 5%를 곱해 정해집니다. 그래서 1월이 가장 크고, 9월은 1%대까지 내려갑니다. "
             "2027년 1월 연납은 1월 16일부터 2월 1일까지입니다. 1월 31일이 일요일이라 기한이 하루 늘어납니다. 서울에 차고지가 있는 차량은 위택스가 아니라 서울 이택스로 신청해야 합니다. "
             "12월 정기분을 내기 전에, 다가오는 1월 기준으로 계산법과 신청 순서를 정리했습니다. 연납분은 자동이체가 되지 않으니, 기한 안에 직접 납부해야 공제가 적용됩니다. 꼭 확인해야 합니다.")

TAX_SUMMARY = summary_box([
    ("2027년 1월 기간", "1월 16일(토) ~ <b>2월 1일(월)</b> · 법정 기한은 1월 16일~31일, 1월 31일이 일요일이라 하루 연장"),
    ("공제율", "지방세법 시행령 제125조 제6항 <b>연 5%</b> · 1월 연납 실효 약 <b>4.58%</b>(2월~12월 334일분)"),
    ("신청처", "서울 차량은 서울 이택스·STAX, 그 밖은 위택스 · <b>연납분은 자동이체 불가</b>(직접 납부)"),
])

TAX_BLOCKS = "\n".join([
    H2.format("이 글의 근거 자료"),
    P.format("일정과 공제율은 아래 법령 조문과 공공기관 안내에서 확인했습니다. 궁금한 항목은 원문에서 다시 볼 수 있게 링크를 붙였습니다."),
    tbl(["확인한 내용", "1차 자료", "맡은 부분"], [
        ["연납 기간·공제 계산식",
         '<a href="https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95" target="_blank" rel="noopener">국가법령정보센터 지방세법</a>',
         "제128조 제3항 · 1·3·6·9월 16일~말일 · 남은 기간 세액의 10% 한도"],
        ["연납 이자율",
         '<a href="https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95%EC%8B%9C%ED%96%89%EB%A0%B9" target="_blank" rel="noopener">국가법령정보센터 지방세법 시행령</a>',
         "제125조 제6항 · 이자율 연 100분의 5"],
        ["기한 특례(주말 연장)",
         '<a href="https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EC%A7%80%EB%B0%A9%EC%84%B8%EA%B8%B0%EB%B3%B8%EB%B2%95" target="_blank" rel="noopener">국가법령정보센터 지방세기본법</a>',
         "제24조 · 납부기한이 토·일·공휴일이면 다음 날"],
        ["2027년 1월 연납 일정",
         '<a href="https://www.yd21.go.kr/kr/html/sub02/020101.html?mode=V&amp;no=9b1e2ba795bb18ac18e60db36e647e9e" target="_blank" rel="noopener">영동군청 「2027년 자동차세 연납 신청·납부 안내」</a>',
         "2026-12-21 공지 · 위택스 2027.1.16~2.1 · 연납 공제율"],
        ["신청·납부",
         '<a href="https://www.wetax.go.kr" target="_blank" rel="noopener">위택스</a>',
         "신청 → 연세액 납부 → 자동차세 → 연세액납부 신청"],
    ]),
    fig("cap-03-yd21-cartax-2027.png", "영동군청 2027년 자동차세 연납 신청·납부 안내 공지 직접 캡처"),
    fig("cap-03-law-cartax-decree.png", "국가법령정보센터 지방세법 시행령 본문 직접 캡처"),
    P.format("※ 기준일 2026년 12월 29일. 2027년 1월 연납 공제율은 현행 지방세법 시행령(연 5%)을 기준으로 계산했고, 행정안전부의 2027년 전용 안내는 아직 나오지 않았습니다. 최종 금액은 위택스 고지서로 확인해야 합니다."),
    H2.format("2027년 1월 연납 공제 계산 예시"),
    P.format("공제액은 연세액에 남은 기간의 일수 비율과 5%를 곱해 구합니다. 2027년은 평년(365일)이라 1월 연납은 2월 1일~12월 31일 334일분, 3월 연납은 4월 1일~12월 31일 275일분입니다."),
    tbl(["연세액(본세 기준)", "1월 연납 공제액", "실효 공제율", "3월 연납 공제액"], [
        ["30만 원", "약 13,726원", "약 4.58%", "약 11,301원"],
        ["50만 원", "약 22,877원", "약 4.58%", "약 18,836원"],
        ["70만 원", "약 32,027원", "약 4.58%", "약 26,370원"],
    ]),
    P.format("예시 — 연세액이 30만 원인 차량이 2027년 1월 16일에 연납하면 300,000 × 334 ÷ 365 × 5%로 약 13,726원이 깎입니다. 자동차세에 붙는 지방교육세(자동차세의 30%)도 함께 줄어듭니다."),
    H2.format("연납 전 확인 체크리스트"),
    tbl(["확인 항목", "기준"], [
        ["신청 기간", "2027년 1월 16일(토) ~ 2월 1일(월) — 법정 기한 1월 16일~31일, 1월 31일이 일요일이라 하루 연장"],
        ["차량 등록지", "서울이면 서울시 이택스·STAX, 그 밖의 지역은 위택스·스마트위택스"],
        ["공제율", "지방세법 시행령 제125조 제6항 연 5% (1월 실효 약 4.58%)"],
        ["연세액 10만 원 미만", "1월과 3월에만 연납 신청 가능"],
        ["납부", "연납분은 자동이체 대상이 아님 — 기한 안에 직접 납부"],
        ["환급", "연납 후 차량을 이전·말소하면 남은 기간을 일할 계산해 환급"],
    ]),
])

NEW_LINKS = {
    "08": [
        ("근로장려금 신청 기간과 가구별 지급액, 12월 1일 전에 챙길 것",
         "https://daily-saving-note.tistory.com/entry/%EA%B7%BC%EB%A1%9C%EC%9E%A5%EB%A0%A4%EA%B8%88-%EC%8B%A0%EC%B2%AD-%EA%B8%B0%EA%B0%84%EA%B3%BC-%EA%B0%80%EA%B5%AC%EB%B3%84-%EC%A7%80%EA%B8%89%EC%95%A1-12%EC%9B%94-1%EC%9D%BC-%EC%A0%84%EC%97%90-%EC%B1%99%EA%B8%B8-%EA%B2%83"),
        ("기초연금 2026년 수급 자격과 소득인정액 계산 및 신청 방법",
         "https://daily-saving-note.tistory.com/entry/%EA%B8%B0%EC%B4%88%EC%97%B0%EA%B8%88-2026%EB%85%84-%EC%88%98%EA%B8%89-%EC%9E%90%EA%B2%A9%EA%B3%BC-%EC%86%8C%EB%93%9D%EC%9D%B8%EC%A0%95%EC%95%A1-%EA%B3%84%EC%82%B0-%EB%B0%8F-%EC%8B%A0%EC%B2%AD-%EB%B0%A9%EB%B2%95"),
    ],
    "03": [
        ("운전면허 갱신 생일 기준 6개월, 적성검사 대상과 과태료 정리",
         "https://daily-saving-note.tistory.com/entry/%EC%9A%B4%EC%A0%84%EB%A9%B4%ED%97%88-%EA%B0%B1%EC%8B%A0-%EC%83%9D%EC%9D%BC-%EA%B8%B0%EC%A4%80-6%EA%B0%9C%EC%9B%94-%EC%A0%81%EC%84%B1%EA%B2%80%EC%82%AC-%EB%8C%80%EC%83%81%EA%B3%BC-%EA%B3%BC%ED%83%9C%EB%A3%8C-%EC%A0%95%EB%A6%AC"),
        ("한전 주택용 에너지캐시백 신청 방법과 조건, 절감액 계산 정리",
         "https://daily-saving-note.tistory.com/entry/%ED%95%9C%EC%A0%84-%EC%A3%BC%ED%83%9D%EC%9A%A9-%EC%97%90%EB%84%88%EC%A7%80%EC%BA%90%EC%8B%9C%EB%B0%B1-%EC%8B%A0%EC%B2%AD-%EB%B0%A9%EB%B2%95%EA%B3%BC-%EC%A1%B0%EA%B1%B4-%EC%A0%88%EA%B0%90%EC%95%A1-%EA%B3%84%EC%82%B0-%EC%A0%95%EB%A6%AC"),
    ],
}

REPL = {
    "08": [
        ("<li>7. 결론: 오늘 할 일 두 가지</li>", "<li>7. 오늘 할 일 두 가지</li>"),
        ('<h2 data-ke-size="size26">7. 결론: 오늘 할 일 두 가지</h2>', '<h2 data-ke-size="size26">7. 오늘 할 일 두 가지</h2>'),
        ("<b>첫째, 등본과 급여 종류를 확인하세요.</b>", "<b>등본과 급여 종류를 확인하세요.</b>"),
        ("<b>둘째, 주민센터나 복지로에서 신청을 마치세요.</b>", "<b>주민센터나 복지로에서 신청을 마치세요.</b>"),
        ("이 글의 수치와 조건은 2026년 11월 기준 한국에너지공단과 복지로의 제도 안내로 확인했습니다.",
         "이 글의 수치와 조건은 2026년 12월 29일 기준 한국에너지공단과 복지로, 정부24 보조금24 안내로 확인했습니다."),
    ],
    "03": [
        ("<li>7. 결론: 12월에 할 일 두 가지</li>", "<li>7. 12월에 할 일 두 가지</li>"),
        ('<h2 data-ke-size="size26">7. 결론: 12월에 할 일 두 가지</h2>', '<h2 data-ke-size="size26">7. 12월에 할 일 두 가지</h2>'),
        ("공제율은 신청한 달에 따라 달라집니다. 2026년 신청 기간과 공제율은 다음과 같았습니다.",
         "공제율은 신청한 달에 따라 달라집니다. 2027년 신청 기간과 공제율은 다음과 같습니다(현행 지방세법 시행령 기준)."),
        ("<td>약 4.57%</td>", "<td>약 4.58%</td>"),
        ("<td>약 3.76%</td>", "<td>약 3.77%</td>"),
        ("<td>2월~12월</td>", "<td>2월~12월(334일)</td>"),
        ("<td>4월~12월</td>", "<td>4월~12월(275일)</td>"),
        ("약 4.57%, 3월은 3.76%, 6월은 2.52%까지 내려갑니다.", "약 4.58%, 3월은 3.77%, 6월은 2.52%까지 내려갑니다."),
        ("2026년은 윤년이라 366일로 나눕니다.", "2027년은 평년이라 365일로 나눕니다."),
        ("300,000 &times; 335 &divide; 366 &times; 5%로, 약 1만 3,700원이 깎입니다.",
         "300,000 &times; 334 &divide; 365 &times; 5%로, 약 1만 3,700원(13,726원)이 깎입니다."),
        ("<b>첫째, 12월 정기분을 낸 뒤 1월 신청 기간을 달력에 적어 두세요.</b> 2026년에는 1월 14일부터 2월 4일까지였습니다.",
         "<b>12월 정기분을 낸 뒤 1월 신청 기간을 달력에 적어 두세요.</b> 2027년에는 1월 16일부터 2월 1일까지입니다."),
        ("<b>둘째, 서울 차량이면 이택스로 들어가세요.</b>", "<b>서울 차량이면 이택스로 들어가세요.</b>"),
        ("이 글의 수치와 일정은 2026년 11월 기준 국민콜110 정부민원안내와 위택스 안내로 확인했습니다.",
         "이 글의 수치와 일정은 2026년 12월 29일 기준 지방세법·시행령 조문과 위택스, 지자체 공지로 확인했습니다."),
    ],
}

TITLE_NEW = {"08": "에너지바우처 지원금 신청 대상과 금액, 12월 31일까지"}

INTRO = {"08": EV_INTRO, "03": TAX_INTRO}
SUMMARY = {"08": EV_SUMMARY, "03": TAX_SUMMARY}
BLOCKS = {"08": EV_BLOCKS, "03": TAX_BLOCKS}
SRC_HTML = {"08": "ev.html", "03": "tax.html"}


def get_inner(path):
    h = open(path, encoding="utf-8").read()
    i = h.find("tt_article_useless_p_margin contents_style")
    s = h.rfind("<", 0, i)
    j = h.find("<!-- System - START -->", i)
    j = j if j != -1 else len(h)
    art = h[s:j].rstrip()
    assert art.endswith("</div>"), art[-40:]
    return h, art[:-6]


def get_title(h):
    m = re.search(r"(?is)<title[^>]*>(.*?)</title>", h)
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()


def replace_intro(inner, intro_text):
    """목차 박스 앞의 인트로 텍스트 문단(표지 figure 제외)을 한 문단으로 교체."""
    ti = inner.find(">목차</h2>")
    assert ti != -1
    toc_start = inner.rfind("<div", 0, ti)
    seg = inner[:toc_start]
    ps = list(re.finditer(r"(?is)<p\b[^>]*>.*?</p>", seg))
    intro_ps = [m for m in ps
                if "<figure" not in m.group(0)
                and re.sub(r"<[^>]+>", "", m.group(0)).replace("&nbsp;", "").strip()]
    assert intro_ps, "no intro paragraphs"
    # 연속 블록만 (표지 figure 문단이 사이에 끼면 그 앞/뒤 중 가장 긴 연속 묶음 사용)
    groups, cur = [], [intro_ps[0]]
    for prev, m in zip(intro_ps, intro_ps[1:]):
        between = seg[prev.end():m.start()]
        if "<figure" in between:
            groups.append(cur); cur = [m]
        else:
            cur.append(m)
    groups.append(cur)
    pick = max(groups, key=lambda g: g[-1].end() - g[0].start())
    start, end = pick[0].start(), pick[-1].end()
    new = seg[:start] + '<p data-ke-size="size16">%s</p>' % intro_text + seg[end:]
    return new + inner[toc_start:]


def insert_summary(inner, box):
    ti = inner.find(">목차</h2>")
    ue = inner.find("</ul>", ti)
    de = inner.find("</div>", ue) + len("</div>")
    return inner[:de] + "\n" + box + inner[de:]


def add_links(inner, k):
    anchor = inner.find("함께 읽으면")
    ul_end = inner.find("</ul>", anchor)
    assert anchor != -1 and ul_end != -1
    add = ""
    for title, href in NEW_LINKS[k]:
        add += ('\n<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (href, html.escape(title, quote=False)))
    return inner[:ul_end] + add + inner[ul_end:]


def build(k):
    h, inner = get_inner(f"{SRC}/{SRC_HTML[k]}")
    inner = replace_intro(inner, INTRO[k])
    inner = insert_summary(inner, SUMMARY[k])
    applied = []
    for a, b in REPL[k]:
        c = inner.count(a)
        assert c >= 1, (k, a)
        inner = inner.replace(a, b)
        applied.append((a[:30], c))
    inner = add_links(inner, k)
    inner = inner + "\n" + BLOCKS[k] + "\n</div>"
    open(f"{OUT}/fix-{k}-inner.html", "w", encoding="utf-8").write(inner)

    # sim page
    art_start = h.rfind("<", 0, h.find("tt_article_useless_p_margin contents_style"))
    j = h.find("<!-- System - START -->", art_start)
    j = j if j != -1 else len(h)
    newpage = h[:art_start] + inner + h[j:]
    txt = L.strip_all(inner); txt = re.sub(r"[\r\n\t]+", "", txt); txt = re.sub(r" {2,}", " ", txt).strip()
    desc = txt[:398] + ".."
    newpage = re.sub(r"(?is)<meta\b[^>]*\bname=[\"']?description[\"']?[^>]*>",
                     '<meta name="description" content="%s">' % html.escape(desc, quote=True), newpage, count=1)
    open(f"{OUT}/fix-{k}-sim.html", "w", encoding="utf-8").write(newpage)
    title = TITLE_NEW.get(k) or get_title(h)
    res = L.check(newpage, title, assets_dir=f"{BASE}/captures")
    return {"key": k, "title": title, "score": res["score"], "p0": res["p0_failed"], "p1": res["p1_failed"],
            "chars": res["chars"], "desc_len": res["desc_len"], "desc_head": desc[:80],
            "findings": res["findings"], "applied": applied}


if __name__ == "__main__":
    out = {}
    for k in ["08", "03"]:
        r = build(k); out[k] = r
        print("=" * 20, k, r["title"], "intro_len", len(INTRO[k]))
        print("  score", r["score"], "p0", r["p0"], "p1", r["p1"], "chars", r["chars"], "desc", r["desc_len"])
        print("  desc_head:", r["desc_head"])
        for f in r["findings"]:
            print("   ", "OK  " if f["ok"] else "FAIL", f["code"], f["detail"][:170])
    json.dump(out, open(f"{OUT}/fixpack-v1-sim.json", "w"), ensure_ascii=False, indent=1)
