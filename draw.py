#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — a 1024x1024 square picture drawn in code.

A chubby orange tabby kitten sits front and centre, playing with a coral
yarn ball, on a warm cream-and-peach background. Everything is drawn with
PIL primitives on a 3x supersampled canvas and downscaled, so edges stay
clean and tidy even at small size. No randomness, no network, no photos:
re-running this file produces byte-identical output.
"""
import math

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
SS = 3                      # supersample factor; final art is SIZE x SIZE
W = SIZE * SS

# ---- warm cozy palette -------------------------------------------------
CREAM_TOP = (255, 246, 220)
CREAM_BOT = (251, 214, 158)
GLOW = (255, 233, 190)
OUTLINE = (122, 74, 34)     # warm brown outline used on every shape
FUR = (245, 164, 82)        # orange tabby
FUR_DARK = (222, 120, 46)   # tabby stripes
FUR_LIGHT = (255, 205, 140) # light fur highlight
CREAM_FUR = (255, 240, 214) # muzzle / belly / paws
EAR_PINK = (255, 182, 178)
NOSE = (238, 118, 128)
BLUSH = (246, 168, 160)
EYE = (58, 42, 30)
YARN = (232, 90, 90)        # coral yarn ball
YARN_DARK = (198, 58, 58)
BOW = (244, 130, 150)
GOLD = (232, 168, 92)
SHADOW = (190, 130, 70)
WHISKER = (178, 148, 118)
TEXT_BROWN = (122, 74, 34)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def s(v):
    """Scale a 1024-space coordinate to the supersampled canvas."""
    return int(round(v * SS))


def rr(draw, box, radius, **kw):
    """Rounded rectangle in 1024-space coordinates."""
    draw.rounded_rectangle([s(v) for v in box], radius=s(radius), **kw)


def ell(draw, box, **kw):
    draw.ellipse([s(v) for v in box], **kw)


def poly(draw, pts, **kw):
    draw.polygon([(s(x), s(y)) for x, y in pts], **kw)


def line(draw, pts, width, **kw):
    draw.line([(s(x), s(y)) for x, y in pts], width=s(width), **kw)


def arc(draw, box, start, end, width, **kw):
    draw.arc([s(v) for v in box], start, end, width=s(width), **kw)


def vertical_gradient(size, top, bottom):
    img = Image.new("RGB", (1, size))
    px = img.load()
    for y in range(size):
        t = y / max(1, size - 1)
        px[0, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return img.resize((size, size))


def soft_disc(layer, cx, cy, r, color, alpha):
    """A soft radial glow disc, painted onto an RGBA overlay layer."""
    d = ImageDraw.Draw(layer)
    steps = 24
    for i in range(steps, 0, -1):
        a = int(alpha * (1 - i / steps) ** 2)
        rad = r * i / steps
        d.ellipse([s(cx - rad), s(cy - rad), s(cx + rad), s(cy + rad)],
                  fill=color + (a,))
    return layer


def star(d, cx, cy, r, color, outline=None):
    """A simple four-point sparkle."""
    pts = [(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy),
           (cx + r * 0.28, cy + r * 0.28), (cx, cy + r),
           (cx - r * 0.28, cy + r * 0.28), (cx - r, cy),
           (cx - r * 0.28, cy - r * 0.28)]
    poly(d, pts, fill=color, outline=outline)


def heart(d, cx, cy, r, color):
    """A simple heart built from two discs and a triangle."""
    ell(d, (cx - r, cy - r * 0.7, cx, cy + r * 0.3), fill=color)
    ell(d, (cx, cy - r * 0.7, cx + r, cy + r * 0.3), fill=color)
    poly(d, [(cx - r * 0.95, cy - r * 0.05), (cx + r * 0.95, cy - r * 0.05),
             (cx, cy + r)], fill=color)


# ---- background --------------------------------------------------------
def draw_background(img):
    bg = vertical_gradient(W, CREAM_TOP, CREAM_BOT)
    img.paste(bg, (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    # soft warm glow behind the kitten
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    soft_disc(glow, 512, 480, 440, GLOW, 170)
    img.paste(glow, (0, 0), glow)
    # thin warm frame so the picture reads as one complete card
    d.rounded_rectangle([s(14), s(14), s(1010), s(1010)], radius=s(46),
                        outline=OUTLINE, width=s(5))
    # dotted ring + sparkles in the empty corners
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        x = 512 + math.cos(a) * 452
        y = 480 + math.sin(a) * 452
        if 70 < y < 950:
            ell(d, (x - 5, y - 5, x + 5, y + 5), fill=GOLD)
    star(d, 150, 150, 16, (255, 255, 255))
    star(d, 884, 132, 13, (255, 255, 255))
    star(d, 892, 836, 15, (255, 255, 255))
    star(d, 128, 852, 12, (255, 255, 255))
    star(d, 872, 300, 10, (255, 255, 255))
    star(d, 140, 330, 9, (255, 255, 255))


# ---- kitten ------------------------------------------------------------
def draw_tail(d):
    # tail curls out from behind the body on the right and up, as a smooth
    # cubic bezier swept with overlapping discs (constant-width strokes
    # would leave sharp joints, so discs keep the curve silky)
    p0, p1, p2, p3 = (650, 840), (820, 900), (920, 830), (885, 690)
    n = 48
    pts = []
    for i in range(n + 1):
        t = i / n
        mt = 1 - t
        x = (mt ** 3 * p0[0] + 3 * mt * mt * t * p1[0]
             + 3 * mt * t * t * p2[0] + t ** 3 * p3[0])
        y = (mt ** 3 * p0[1] + 3 * mt * mt * t * p1[1]
             + 3 * mt * t * t * p2[1] + t ** 3 * p3[1])
        r = 26 + (16 - 26) * t
        pts.append((x, y, r))
    for (x, y, r) in pts:
        ell(d, (x - r - 5, y - r - 5, x + r + 5, y + r + 5), fill=OUTLINE)
    for (x, y, r) in pts:
        ell(d, (x - r, y - r, x + r, y + r), fill=FUR)
    # stripe bands across the tail, perpendicular to the curve
    for ti in (0.35, 0.55, 0.75):
        i = int(ti * n)
        x, y, r = pts[i]
        x2, y2, _ = pts[min(i + 1, n)]
        dx, dy = x2 - x, y2 - y
        ln = max(1.0, math.hypot(dx, dy))
        px, py = -dy / ln, dx / ln
        line(d, [(x - px * r * 0.95, y - py * r * 0.95),
                 (x + px * r * 0.95, y + py * r * 0.95)], 9, fill=FUR_DARK)
    # fluffy light tip
    tx, ty, tr = pts[-1]
    ell(d, (tx - tr, ty - tr, tx + tr, ty + tr), fill=FUR_LIGHT,
        outline=OUTLINE, width=s(5))


def draw_body(d):
    cx = 512
    # chubby sitting body
    ell(d, (cx - 182, 580, cx + 182, 892), fill=FUR, outline=OUTLINE,
        width=s(7))
    # cream belly patch
    ell(d, (cx - 112, 640, cx + 112, 884), fill=CREAM_FUR)
    # tabby stripes on the flanks
    for sx in (-1, 1):
        for (y0, y1) in ((640, 668), (700, 728), (760, 788)):
            x0 = cx + sx * 168
            x1 = cx + sx * 128
            line(d, [(x0, y0), (x1, y1)], 10, fill=FUR_DARK)
    # front paws, cream with toe lines
    for px in (cx - 74, cx + 74):
        rr(d, (px - 46, 806, px + 46, 876), 24, fill=CREAM_FUR,
           outline=OUTLINE, width=s(5))
        line(d, [(px - 14, 842), (px - 14, 872)], 4, fill=OUTLINE)
        line(d, [(px + 14, 842), (px + 14, 872)], 4, fill=OUTLINE)


def draw_head(d):
    cx = 512
    # ears: triangles with pink inner ears
    poly(d, [(342, 268), (308, 96), (482, 208)], fill=FUR, outline=OUTLINE)
    poly(d, [(682, 268), (716, 96), (542, 208)], fill=FUR, outline=OUTLINE)
    poly(d, [(368, 238), (348, 140), (438, 202)], fill=EAR_PINK)
    poly(d, [(656, 238), (676, 140), (586, 202)], fill=EAR_PINK)
    # head: big round shape
    ell(d, (cx - 195, 205, cx + 195, 595), fill=FUR, outline=OUTLINE,
        width=s(7))
    # forehead tabby stripes
    for (x0, y0, x1, y1) in ((468, 252, 468, 288), (512, 242, 512, 282),
                             (556, 252, 556, 288)):
        line(d, [(x0, y0), (x1, y1)], 11, fill=FUR_DARK)
    # cream muzzle
    ell(d, (cx - 76, 428, cx + 76, 522), fill=CREAM_FUR)
    # eyes: large, dark, glossy
    for ex in (cx - 82, cx + 82):
        ell(d, (ex - 40, 348, ex + 40, 448), fill=EYE)
        ell(d, (ex - 23, 360, ex + 9, 392), fill=(255, 255, 255))
        ell(d, (ex + 17, 412, ex + 31, 426), fill=(255, 255, 255))
    # blush cheeks
    for bx in (cx - 138, cx + 138):
        ell(d, (bx - 30, 458, bx + 30, 486), fill=BLUSH)
    # pink triangle nose
    poly(d, [(cx - 20, 452), (cx + 20, 452), (cx, 478)], fill=NOSE)
    # little "w" mouth under the nose
    arc(d, (cx - 34, 476, cx, 512), 15, 165, 6, fill=OUTLINE)
    arc(d, (cx, 476, cx + 34, 512), 15, 165, 6, fill=OUTLINE)
    # whiskers
    for sx in (-1, 1):
        x0 = cx + sx * 84
        line(d, [(x0, 452), (x0 + sx * 96, 432)], 5, fill=WHISKER)
        line(d, [(x0, 470), (x0 + sx * 100, 470)], 5, fill=WHISKER)
        line(d, [(x0, 488), (x0 + sx * 96, 508)], 5, fill=WHISKER)
    # pink bow on the left ear
    bx, by = 382, 198
    poly(d, [(bx - 40, by - 16), (bx - 4, by), (bx - 40, by + 16)],
         fill=BOW, outline=OUTLINE)
    poly(d, [(bx + 40, by - 16), (bx + 4, by), (bx + 40, by + 16)],
         fill=BOW, outline=OUTLINE)
    ell(d, (bx - 11, by - 11, bx + 11, by + 11), fill=BOW,
        outline=OUTLINE, width=s(4))


def draw_yarn(d):
    # yarn ball at the kitten's right, with a string to its paw
    bx, by, r = 775, 845, 55
    # ground shadow under the ball
    ell(d, (bx - 62, by + r - 12, bx + 62, by + r + 12), fill=SHADOW + (90,))
    # loose string curling from the ball to the paw
    pts = []
    for i in range(41):
        t = i / 40
        x = bx - 40 - (bx - 40 - 612) * t
        y = by - 30 - 46 * math.sin(t * math.pi * 1.6) - 30 * t
        pts.append((x, y))
    line(d, pts, 7, fill=YARN_DARK, joint="curve")
    # the ball itself
    ell(d, (bx - r, by - r, bx + r, by + r), fill=YARN, outline=OUTLINE,
        width=s(6))
    # wrapped strands: curved arcs across the ball
    arc(d, (bx - r + 4, by - r + 4, bx + r - 4, by + r - 4), 200, 340, 8,
        fill=YARN_DARK)
    arc(d, (bx - r + 4, by - r + 4, bx + r - 4, by + r - 4), 20, 160, 8,
        fill=YARN_DARK)
    arc(d, (bx - r + 18, by - r + 18, bx + r - 18, by + r - 18), 100, 260, 7,
        fill=YARN_DARK)
    ell(d, (bx - 34, by - 40, bx - 8, by - 14), fill=(255, 150, 150))


def draw_extras(d):
    # hearts floating beside the kitten
    heart(d, 182, 300, 20, BOW)
    heart(d, 852, 330, 17, (244, 130, 130))
    heart(d, 880, 560, 14, BOW)
    # tiny flowers
    for fx, fy in ((176, 640), (856, 600)):
        for dx, dy in ((0, -13), (12, -4), (8, 11), (-8, 11), (-12, -4)):
            ell(d, (fx + dx - 8, fy + dy - 8, fx + dx + 8, fy + dy + 8),
                fill=(255, 255, 255), outline=OUTLINE, width=s(3))
        ell(d, (fx - 8, fy - 8, fx + 8, fy + 8), fill=GOLD,
            outline=OUTLINE, width=s(3))
    # caption pill at the bottom
    measure_font = ImageFont.truetype(FONT, 34)
    font = ImageFont.truetype(FONT, s(34))
    label = "CUTEST CAT"
    tw = d.textlength(label, font=measure_font)
    px0, px1 = 512 - tw / 2 - 34, 512 + tw / 2 + 34
    rr(d, (px0, 940, px1, 990), 25, fill=(255, 255, 255), outline=OUTLINE,
       width=s(4))
    d.text((s(512 - tw / 2), s(948)), label, font=font, fill=TEXT_BROWN)


def main():
    img = Image.new("RGB", (W, W))
    draw_background(img)
    d = ImageDraw.Draw(img, "RGBA")
    # ground shadow under the kitten
    ell(d, (512 - 205, 868, 512 + 205, 904), fill=SHADOW + (90,))
    draw_tail(d)
    draw_body(d)
    draw_head(d)
    draw_yarn(d)
    draw_extras(d)
    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png 1024x1024")


if __name__ == "__main__":
    main()
