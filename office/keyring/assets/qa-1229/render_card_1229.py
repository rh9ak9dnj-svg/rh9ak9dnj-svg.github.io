#!/usr/bin/env python3
"""@doking.note 12-29 무링크 일반 글 — 겨울 정전기·옷 정전기 방지 스프레이 4:5 카드 (1080x1350).

카드 가독성 최소 규격(§6): 헤드라인 >=72 · 본문 행·값 >=40 · 박스 본문 >=34 · 섹션 라벨 >=28 · 출처 >=26
보조 회색 (110,104,95) on (247,244,239) = 5.03:1
근거:
- 한국전기연구원(2020·2018): 정전기는 습도 30% 이하에서 주로 발생, 겨울철 50~60% 습도 유지 권장
  카펫 위 걷기 전압: 습도 10~20% 35,000V / 65~90% 1,500V (Henry W. Ott, 1988 표 인용)
- 한국전기안전공사: 합성섬유(나일론·폴리에스터) 정전기 잘 생김 · 동전·손톱 톡톡·손에 입김
- 쿠팡 92182495 / itemId 19105309440 — 갓샵 옷 정전기 방지 스프레이 로즈향 본품, 60ml, 8개
  8,120원(100ml당 1,692원) · 리뷰 1,651 · 로켓배송 · 최대적립 406원 · 로우차트 12-29 기준(3주 평균 8,120원)
"""
from PIL import Image, ImageDraw, ImageFont

F = "work/blog/fonts/"
OUT = "work/threads/1229-post"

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

    put(d, (M, 70), "겨울 살림  ·  정전기", f("Pretendard-Medium.otf", 28), MUTED, tracking=2)

    h1 = "문 손잡이 찌릿,"
    h2 = "습도부터 확인"
    put(d, (M, 118), h1, f("Pretendard-SemiBold.otf", 72))
    put(d, (M, 204), h2, f("Pretendard-SemiBold.otf", 72))
    CHECK.append(("headline1", width(d, h1, f("Pretendard-SemiBold.otf", 72)), maxw))
    CHECK.append(("headline2", width(d, h2, f("Pretendard-SemiBold.otf", 72)), maxw))

    d.line([(M, 312), (W - M, 312)], fill=LINE, width=2)

    put(d, (M, 338), "정전기 덜 찌릿하게", f("Pretendard-Medium.otf", 30), MUTED)
    d.text((W - M, 336), "공식 기준", font=f("Pretendard-SemiBold.otf", 30),
           fill=MUTED, anchor="ra")

    rows = [
        ("습도 30% 이하", "정전기 잘 생김"),
        ("실내 습도", "50~60% 유지"),
        ("카펫 위 전압", "건조 35,000V"),
        ("문 잡기 전", "동전·손톱 톡톡"),
    ]
    ry = 392
    for label, val in rows:
        lf = f("Pretendard-SemiBold.otf", 40)
        vf = f("Pretendard-SemiBold.otf", 40)
        put(d, (M, ry + 2), label, lf)
        d.text((W - M, ry + 2), val, font=vf, fill=ACCENT if label == "실내 습도" else BODY, anchor="ra")
        CHECK.append((label, width(d, label, lf) + width(d, val, vf) + 40, maxw))
        ry += 78
        d.line([(M, ry - 26), (W - M, ry - 26)], fill=LINE, width=1)

    put(d, (M, ry - 4), "제품을 산다면 ( 옷 뿌리는 스프레이 )", f("Pretendard-Medium.otf", 30), MUTED)
    ry += 50

    rows2 = [
        ("정전기 방지 스프레이 8개", "8,120원"),
        ("리뷰 1,651 · 로켓배송", "60ml × 8개"),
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
    b1 = "니트·코트에 찌릿함이 잦은 집\n60ml 휴대용 8개 · 1개당 1,015원"
    d.text((M + 196, box_y + 72), b1, font=f("Pretendard-Regular.otf", 34), fill=SUBTLE, spacing=14)

    put(d, (M + 40, box_y + 184), "감안할 것", f("Pretendard-SemiBold.otf", 34), SUBTLE)
    b2 = "로즈향이 있어 향에 민감하면 확인\n완전히 없애기보다 중화하는 용도"
    d.text((M + 196, box_y + 182), b2, font=f("Pretendard-Regular.otf", 34), fill=SUBTLE, spacing=14)
    for ln in b1.split("\n") + b2.split("\n"):
        CHECK.append((ln, width(d, ln, f("Pretendard-Regular.otf", 34)), 896 - 196))

    fy = box_y + box_h + 20
    src_lines = [
        "출처: 한국전기연구원(습도 30% 이하 발생·50~60% 권장·카펫 35,000V)",
        "한국전기안전공사(합성섬유·동전·손톱 방전 안내) · 전압은 습도 10~20% 기준",
        "쿠팡 12-29 기준 · 리뷰 1,651 · 로켓배송 · 갓샵 스프레이 60ml×8개 8,120원",
    ]
    for i, s in enumerate(src_lines):
        d.text((M, fy + i * 32), s, font=f("Pretendard-Regular.otf", 26), fill=MUTED)
        CHECK.append((f"source{i+1}", width(d, s, f("Pretendard-Regular.otf", 26)), maxw))
    assert fy + 2 * 32 + 30 < H, (fy, fy + 2 * 32 + 30)

    p = f"{OUT}/01-static-spray-card.png"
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
