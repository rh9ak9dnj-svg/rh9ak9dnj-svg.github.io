#!/usr/bin/env python3
"""@doking.note 12-30 무링크 일반 글 — 한파·눈 예보 앞두고 현관 앞 제설(제설용 염화칼슘) 4:5 카드 (1080x1350).

카드 가독성 최소 규격(§6): 헤드라인 >=72 · 본문 행·값 >=40 · 박스 본문 >=34 · 섹션 라벨 >=28 · 출처 >=26
보조 회색 (110,104,95) on (247,244,239) = 5.03:1
근거:
- 연합뉴스 2022-01-20 (도로교통연구원): 염화칼슘 농도 30% 수용액은 결빙점 -52℃까지 내려감 · 녹을 때 발열(용해열)
- 동아사이언스 2024-01-31: 염화칼슘이 녹으며 내는 용해열이 제설에 도움 · 부식·염해 주의
- 레이디경향 2026-01-21: 눈이 쌓이기 전·초기에 삽으로 먼저 치우고, 알갱이가 띄엄띄엄 보일 정도면 충분 · 출입문·보행로 집중
- 쿠팡 7558851541 / itemId 19909508933 — 서울염업 고순도 제설용 염화칼슘 74% 본품, 10kg, 1개
  8,400원(1개당 8,400원 · 1kg당 840원) · 리뷰 953 · 로켓배송 · 최대적립 420원 · 로우차트 12-30 기준(역대최저·3주 평균과 동일)
"""
from PIL import Image, ImageDraw, ImageFont

F = "work/blog/fonts/"
OUT = "work/threads/1230-post"

W, H = 1080, 1350
M = 92
BG = (247, 244, 239)
INK = (25, 24, 23)
BODY = (70, 66, 60)
MUTED = (110, 104, 95)
SUBTLE = (60, 56, 51)
LINE = (223, 217, 208)
ACCENT = (164, 72, 44)
BOXBG = (238, 233, 225)

CHECK = []


def f(name, size):
    return ImageFont.truetype(F + name, size)


def put(d, xy, s, font, color=INK, tracking=0):
    x, y = xy
    if tracking:
        for ch in s:
            d.text((x, y), ch, font=font, fill=color)
            x += d.textlength(ch, font=font) + tracking
        return
    d.text((x, y), s, font=font, fill=color)


def width(d, s, font):
    return d.textlength(s, font=font)


def card():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    maxw = W - 2 * M

    put(d, (M, 70), "겨울 살림  ·  제설제", f("Pretendard-Medium.otf", 28), MUTED, tracking=2)

    h1 = "눈 오기 전에"
    h2 = "현관 앞부터 뿌려두기"
    put(d, (M, 118), h1, f("Pretendard-SemiBold.otf", 72))
    put(d, (M, 204), h2, f("Pretendard-SemiBold.otf", 72))
    CHECK.append(("headline1", width(d, h1, f("Pretendard-SemiBold.otf", 72)), maxw))
    CHECK.append(("headline2", width(d, h2, f("Pretendard-SemiBold.otf", 72)), maxw))

    d.line([(M, 312), (W - M, 312)], fill=LINE, width=2)

    put(d, (M, 338), "염화칼슘 제설제", f("Pretendard-Medium.otf", 30), MUTED)
    d.text((W - M, 336), "공식 기준", font=f("Pretendard-SemiBold.otf", 30),
           fill=MUTED, anchor="ra")

    rows = [
        ("30% 용액 결빙점", "영하 52℃"),
        ("물에 녹을 때", "열도 발생"),
        ("뿌리는 양", "띄엄띄엄이면 충분"),
        ("뿌리는 때", "눈 쌓이기 전·초기"),
    ]
    ry = 392
    for label, val in rows:
        lf = f("Pretendard-SemiBold.otf", 40)
        vf = f("Pretendard-SemiBold.otf", 40)
        put(d, (M, ry + 2), label, lf)
        d.text((W - M, ry + 2), val, font=vf, fill=ACCENT if label == "뿌리는 양" else BODY, anchor="ra")
        CHECK.append((label, width(d, label, lf) + width(d, val, vf) + 40, maxw))
        ry += 78
        d.line([(M, ry - 26), (W - M, ry - 26)], fill=LINE, width=1)

    put(d, (M, ry - 4), "제품을 산다면 ( 제설용 염화칼슘 )", f("Pretendard-Medium.otf", 30), MUTED)
    ry += 50

    rows2 = [
        ("제설용 염화칼슘 10kg", "8,400원"),
        ("리뷰 953 · 로켓배송", "10kg × 1개"),
    ]
    for label, val in rows2:
        lf = f("Pretendard-SemiBold.otf", 40)
        vf = f("Pretendard-SemiBold.otf", 40)
        put(d, (M, ry + 2), label, lf)
        d.text((W - M, ry + 2), val, font=vf, fill=BODY, anchor="ra")
        CHECK.append((label, width(d, label, lf) + width(d, val, vf) + 40, maxw))
        ry += 76
        d.line([(M, ry - 24), (W - M, ry - 24)], fill=LINE, width=1)

    box_y = ry + 12
    box_h = 290
    d.rectangle([M, box_y, W - M, box_y + box_h], fill=BOXBG)
    put(d, (M + 40, box_y + 20), "살까 말까 3초 정리", f("Pretendard-SemiBold.otf", 30), ACCENT)

    put(d, (M + 40, box_y + 74), "사는 쪽", f("Pretendard-SemiBold.otf", 34), SUBTLE)
    b1 = "눈·빙판 자주 생기는 현관·계단 있는 집\n10kg 한 포대 · 1kg당 840원"
    d.text((M + 196, box_y + 72), b1, font=f("Pretendard-Regular.otf", 34), fill=SUBTLE, spacing=14)

    put(d, (M + 40, box_y + 184), "감안할 것", f("Pretendard-SemiBold.otf", 34), SUBTLE)
    b2 = "철제·콘크리트 부식 있어 뿌린 뒤 청소\n반려동물은 산책 후 발 꼭 씻기기"
    d.text((M + 196, box_y + 182), b2, font=f("Pretendard-Regular.otf", 34), fill=SUBTLE, spacing=14)
    for ln in b1.split("\n") + b2.split("\n"):
        CHECK.append((ln, width(d, ln, f("Pretendard-Regular.otf", 34)), 896 - 196))

    fy = box_y + box_h + 20
    src_lines = [
        "출처: 연합뉴스(2022)·동아사이언스(2024) — 30% 용액 -52℃·용해열",
        "레이디경향(2026) — 눈 쌓이기 전·초기, 띄엄띄엄이면 충분",
        "쿠팡 12-30 기준 · 리뷰 953 · 로켓배송 · 염화칼슘 10kg 8,400원",
    ]
    for i, s in enumerate(src_lines):
        d.text((M, fy + i * 32), s, font=f("Pretendard-Regular.otf", 26), fill=MUTED)
        CHECK.append((f"source{i+1}", width(d, s, f("Pretendard-Regular.otf", 26)), maxw))
    assert fy + 2 * 32 + 30 < H, (fy, fy + 2 * 32 + 30)

    p = f"{OUT}/01-snow-salt-card.png"
    img.save(p)
    return p, fy, CHECK


if __name__ == "__main__":
    p, fy, checks = card()
    print(p, fy)
    bad = 0
    for name, w, lim in checks:
        flag = "OK" if w <= lim else "OVER"
        if flag == "OVER":
            bad += 1
        print(f"{flag} {w:.0f}/{lim:.0f}  {name}")
    print("OVER", bad)
