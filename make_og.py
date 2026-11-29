#!/usr/bin/env python3
"""OG 이미지(1200x630) 생성 — 스마트픽 생활·절세 계산기 3종 허브"""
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

# 상단 배지 — 계산기 아이콘 직접 그림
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
bold_text(d, (78, 138), "생활·절세 계산기 3종", f(84), "#ffffff", sw=2)
d.text((82, 248), "전기요금 · 월세 세액공제 · 프리랜서 3.3% 환급", font=f(34), fill="#c8dcf0")

# 3개 카드 (미니)
cards = [
    ("bolt", "겨울 전기요금", "누진제 · 난방가전", (21, 94, 156)),
    ("home", "월세 세액공제", "연말정산 17%·15%", (15, 107, 92)),
    ("won", "프리랜서 환급", "3.3% → 종합소득세", (107, 63, 160)),
]
cw, gap, ch, cy = 328, 24, 196, 318
x0 = 80
for i, (icon, title, sub, color) in enumerate(cards):
    x = x0 + i * (cw + gap)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rounded_rectangle([x, cy, x + cw, cy + ch], radius=22, fill=(255, 255, 255, 22))
    od.rounded_rectangle([x, cy, x + cw, cy + ch], radius=22, outline=(255, 255, 255, 54), width=2)
    od.rounded_rectangle([x, cy, x + 6, cy + ch], radius=3, fill=color + (255,))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    d = ImageDraw.Draw(img)
    tx, ty = x + 26, cy + 24
    d.rounded_rectangle([tx, ty, tx + 46, ty + 46], radius=13, fill=(255, 255, 255, 235))
    if icon == "bolt":
        d.polygon([(tx + 26, ty + 8), (tx + 15, ty + 26), (tx + 23, ty + 26),
                   (tx + 19, ty + 38), (tx + 31, ty + 20), (tx + 23, ty + 20)], fill="#ffb020")
    elif icon == "home":
        d.polygon([(tx + 23, ty + 11), (tx + 10, ty + 23), (tx + 36, ty + 23)], fill=color)
        d.rectangle([tx + 13, ty + 22, tx + 33, ty + 36], fill=color)
        d.rectangle([tx + 21, ty + 28, tx + 26, ty + 36], fill=(255, 255, 255))
    else:
        d.text((tx + 23, ty + 23), "\u20a9", font=f(28), fill=color, anchor="mm")
    bold_text(d, (x + 26, cy + 90), title, f(33), "#ffffff", sw=1)
    d.text((x + 26, cy + 136), sub, font=f(22), fill="#b9d2ea")

# 하단 브랜드
d.text((80, 566), "스마트픽 생활연구소  ·  smartpick-calc.pages.dev", font=f(24), fill="#8fb0cd")

img.save(OUT, "PNG", optimize=True)
print("saved", img.size, OUT)
