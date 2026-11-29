#!/usr/bin/env python3
"""OG 이미지(1200x630) 생성 — 스마트픽 생활·절세 계산기 5종 허브"""
from PIL import Image, ImageDraw, ImageFont
import random

W, H = 1200, 630
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
OUT = "/workspace/work/calc-hub/og.png"


def f(size):
    return ImageFont.truetype(FONT, size)


def bold_text(d, xy, draw_text, font, fill, anchor="la", sw=2):
    d.text(xy, draw_text, font=font, fill=fill, anchor=anchor,
           stroke_width=sw, stroke_fill=fill)


img = Image.new("RGB", (W, H), "#0d2a4a")
d = ImageDraw.Draw(img)

top, bot = (13, 42, 74), (27, 93, 143)
for y in range(H):
    t = y / (H - 1)
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# 따뜻한 글로우
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r in range(380, 0, -6):
    a = int(28 * (1 - r / 380))
    gd.ellipse([W - 120 - r, -190 - r, W - 120 + r, -190 + r], fill=(255, 176, 32, a))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img)

random.seed(11)
for _ in range(80):
    x, y = random.randint(0, W), random.randint(0, H)
    r = random.choice([1, 1, 1, 2])
    d.ellipse([x, y, x + r, y + r], fill=(255, 255, 255, random.randint(18, 60)))

# 상단 배지 — 계산기 아이콘
bx, by, bw, bh = 80, 56, 468, 54
d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=27, fill=(255, 255, 255))
ix, iy = bx + 26, by + 11
d.rounded_rectangle([ix, iy, ix + 32, iy + 32], radius=6, fill="#ffb020")
d.rounded_rectangle([ix + 5, iy + 5, ix + 27, iy + 13], radius=2, fill="#0d2a4a")
for cx in (ix + 8, ix + 16, ix + 24):
    for cy in (iy + 19, iy + 26):
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill="#0d2a4a")
d.text((bx + 72, by + bh / 2), "2026년 요금·세법 기준 · 무료", font=f(24),
       fill="#155e9c", anchor="lm")

# 제목
bold_text(d, (78, 132), "생활·절세 계산기 5종", f(80), "#ffffff", sw=2)
d.text((82, 240), "전기요금 · 월세 공제 · 프리랜서 환급 · 실업급여 · 퇴직금", font=f(28), fill="#c8dcf0")

# 5개 카드
cards = [
    ("bolt", "전기요금", "누진제", (21, 94, 156)),
    ("home", "월세 공제", "17% · 15%", (15, 107, 92)),
    ("won", "프리랜서", "3.3% 환급", (107, 63, 160)),
    ("doc", "실업급여", "120~270일", (14, 111, 140)),
    ("coin", "퇴직금", "세금까지", (138, 90, 18)),
]
cw, gap, ch, cy = 190, 22, 202, 312
x0 = 80
for i, (icon, title, sub, color) in enumerate(cards):
    x = x0 + i * (cw + gap)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rounded_rectangle([x, cy, x + cw, cy + ch], radius=20, fill=(255, 255, 255, 22))
    od.rounded_rectangle([x, cy, x + cw, cy + ch], radius=20, outline=(255, 255, 255, 54), width=2)
    od.rounded_rectangle([x, cy, x + 6, cy + ch], radius=3, fill=color + (255,))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    d = ImageDraw.Draw(img)

    tx, ty = x + 24, cy + 24
    d.rounded_rectangle([tx, ty, tx + 42, ty + 42], radius=12, fill=(255, 255, 255, 235))
    if icon == "bolt":
        d.polygon([(tx + 24, ty + 8), (tx + 14, ty + 24), (tx + 21, ty + 24),
                   (tx + 18, ty + 34), (tx + 29, ty + 19), (tx + 22, ty + 19)], fill="#ffb020")
    elif icon == "home":
        d.polygon([(tx + 21, ty + 10), (tx + 9, ty + 21), (tx + 33, ty + 21)], fill=color)
        d.rectangle([tx + 12, ty + 20, tx + 30, ty + 33], fill=color)
        d.rectangle([tx + 19, ty + 26, tx + 24, ty + 33], fill=(255, 255, 255))
    elif icon == "won":
        d.text((tx + 21, ty + 21), "\u20a9", font=f(26), fill=color, anchor="mm")
    elif icon == "doc":
        d.rounded_rectangle([tx + 12, ty + 9, tx + 30, ty + 33], radius=3, fill=color)
        for k in range(3):
            d.rectangle([tx + 16, ty + 14 + k * 6, tx + 26, ty + 16 + k * 6], fill=(255, 255, 255))
    else:
        d.ellipse([tx + 10, ty + 10, tx + 32, ty + 32], fill="#e0a100")
        d.ellipse([tx + 15, ty + 15, tx + 27, ty + 27], outline=(255, 255, 255), width=3)

    bold_text(d, (x + 24, cy + 86), title, f(27), "#ffffff", sw=1)
    d.text((x + 24, cy + 134), sub, font=f(20), fill="#b9d2ea")

# 하단 브랜드
d.text((80, 570), "스마트픽 생활연구소  ·  smartpick-calc.pages.dev", font=f(24), fill="#8fb0cd")

img.save(OUT, "PNG", optimize=True)
print("saved", img.size, OUT)
