#!/usr/bin/env python3
"""Sleepy owl barista, faceless by design: blank head, big Z letters,
FIRST DAY apron, wing pouring milk into a giant mug with a crooked heart.
Deterministic, stdlib + PIL only, no network. Writes /output/entry.png
(or ./entry.png when /output is not writable)."""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample, final 1024x1024
W = H = 1024 * S


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, size * S)
    return ImageFont.load_default(size=size * S)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def heart_points(cx, cy, scale, tilt_deg, wobble=0.0):
    pts = []
    tilt = math.radians(tilt_deg)
    for i in range(140):
        t = 2 * math.pi * i / 140
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        # crooked: left lobe swollen, right lobe squashed, tip bent sideways
        if x < 0:
            x *= 1.28
            y = y * 1.08 + 1.2
        else:
            x *= 0.72
            y *= 0.86
        if y < -6:
            x += wobble * (-y - 6)
        x, y = x * scale, -y * scale
        rx = x * math.cos(tilt) - y * math.sin(tilt)
        ry = x * math.sin(tilt) + y * math.cos(tilt)
        pts.append((cx + rx, cy + ry))
    return pts


def main():
    img = Image.new("RGB", (W, H), (18, 58, 66))
    d = ImageDraw.Draw(img, "RGBA")

    # dawn cafe background: teal gradient + big amber window disc
    for y in range(H):
        d.line([(0, y), (W, y)], fill=lerp((16, 52, 62), (38, 96, 96), y / H))
    d.ellipse([120 * S, 40 * S, 760 * S, 680 * S], fill=(246, 178, 84))
    d.ellipse([165 * S, 85 * S, 715 * S, 635 * S], fill=(252, 205, 120))
    # window mullions
    for x in (300, 440, 580):
        d.line([(x * S, 70 * S), (x * S, 650 * S)], fill=(214, 140, 66), width=10 * S)
    d.line([(140 * S, 360 * S), (740 * S, 360 * S)], fill=(214, 140, 66), width=10 * S)
    # hanging lamps right
    for cx, cy in ((860, 120), (950, 210)):
        d.line([(cx * S, 0), (cx * S, cy * S)], fill=(12, 34, 40), width=6 * S)
        d.polygon([(cx - 52) * S, (cy + 52) * S, (cx + 52) * S, (cy + 52) * S,
                   (cx + 22) * S, cy * S, (cx - 22) * S, cy * S], fill=(224, 84, 60))
        d.ellipse([(cx - 18) * S, (cy + 44) * S, (cx + 18) * S, (cy + 80) * S],
                  fill=(255, 226, 150))
    # counter
    d.rectangle([0, 800 * S, W, H], fill=(92, 52, 34))
    d.rectangle([0, 800 * S, W, 828 * S], fill=(128, 76, 46))
    for x in range(40, 1024, 120):
        d.line([(x * S, 840 * S), ((x - 30) * S, H)], fill=(76, 42, 28), width=5 * S)

    # ---- owl (faceless: plain blank head, no features at all) ----
    # body: big rounded silhouette, tilted head merged into body
    d.ellipse([70 * S, 150 * S, 560 * S, 860 * S], fill=(122, 74, 44))
    d.ellipse([105 * S, 185 * S, 525 * S, 825 * S], fill=(146, 92, 54))
    # layered wing feathers hugging both sides of the body (owl cue, no face)
    for side in (0, 1):
        for i in range(5):
            y = 430 + i * 74
            x0 = 84 + i * 7 if side == 0 else 410 - i * 7
            d.polygon([(x0 * S, y * S), ((x0 + (118 if side == 0 else 118)) * S, (y + 26) * S),
                       ((x0 + (96 if side == 0 else 96)) * S, (y + 96) * S),
                       ((x0 + 18) * S, (y + 78) * S)],
                      fill=(104, 62, 36) if i % 2 == 0 else (92, 54, 32))
    # chest feather scallops between blank face and apron
    for row, y in enumerate((468, 500)):
        for i in range(5):
            x = 205 + i * 56 + (28 if row else 0)
            d.arc([x * S, y * S, (x + 52) * S, (y + 44) * S], 0, 180,
                  fill=(96, 56, 32), width=7 * S)
    # a few stray ruffled feathers on top of the head silhouette
    for x, y, x2, y2 in ((210, 168, 185, 112), (300, 152, 300, 92), (395, 166, 425, 112)):
        d.line([(x * S, y * S), (x2 * S, y2 * S)], fill=(122, 74, 44), width=16 * S)
        d.ellipse([(x2 - 13) * S, (y2 - 13) * S, (x2 + 13) * S, (y2 + 13) * S],
                  fill=(122, 74, 44))
    # plain blank face surface: one flat colour, nothing drawn on it
    d.ellipse([165 * S, 215 * S, 465 * S, 500 * S], fill=(196, 140, 92))

    # apron with FIRST DAY
    d.polygon([185 * S, 520 * S, 445 * S, 520 * S, 485 * S, 845 * S, 145 * S, 845 * S],
              fill=(250, 240, 216))
    d.polygon([185 * S, 520 * S, 445 * S, 520 * S, 455 * S, 600 * S, 175 * S, 600 * S],
              fill=(238, 222, 188))
    d.line([(225 * S, 525 * S), (205 * S, 462 * S)], fill=(250, 240, 216), width=20 * S)
    d.line([(405 * S, 525 * S), (425 * S, 462 * S)], fill=(250, 240, 216), width=20 * S)
    d.rectangle([225 * S, 640 * S, 405 * S, 745 * S], outline=(196, 120, 70), width=6 * S)
    f_apron = font(46)
    d.text((315 * S, 668 * S), "FIRST", font=f_apron, fill=(150, 62, 40), anchor="mm")
    d.text((315 * S, 716 * S), "DAY", font=f_apron, fill=(150, 62, 40), anchor="mm")
    # pocket heart (small, straight) as apron badge
    d.polygon(heart_points(315 * S, 800 * S, 1.15 * S, 0), fill=(224, 84, 60))

    # drooping left wing (sleepy), pouring right wing raised to pitcher
    d.polygon([95 * S, 500 * S, 175 * S, 560 * S, 150 * S, 760 * S, 80 * S, 700 * S],
              fill=(104, 62, 36))
    d.polygon([455 * S, 500 * S, 620 * S, 420 * S, 660 * S, 500 * S, 500 * S, 590 * S],
              fill=(104, 62, 36))
    # feet on counter
    for cx in (215, 415):
        for dx in (-34, 0, 34):
            d.line([(cx * S, 845 * S), ((cx + dx) * S, 882 * S)],
                   fill=(240, 150, 52), width=13 * S)

    # ---- giant mug right-bottom ----
    # handle
    d.arc([880 * S, 620 * S, 1050 * S, 830 * S], 270, 90, fill=(214, 62, 52), width=34 * S)
    # body
    d.rounded_rectangle([520 * S, 560 * S, 960 * S, 930 * S], radius=55 * S,
                        fill=(228, 72, 58))
    d.rounded_rectangle([520 * S, 560 * S, 640 * S, 930 * S], radius=55 * S,
                        fill=(242, 96, 76))
    # latte surface
    d.ellipse([535 * S, 545 * S, 945 * S, 715 * S], fill=(250, 240, 216))
    d.ellipse([555 * S, 558 * S, 925 * S, 702 * S], fill=(122, 72, 40))
    d.ellipse([575 * S, 568 * S, 905 * S, 692 * S], fill=(146, 90, 50))
    # THE crooked heart: huge, tilted, lopsided
    d.polygon(heart_points(738 * S, 624 * S, 5.9 * S, 16, wobble=0.55),
              fill=(252, 238, 205))
    d.polygon(heart_points(726 * S, 620 * S, 4.2 * S, 16, wobble=0.55),
              fill=(238, 214, 170))
    # saucer
    d.ellipse([500 * S, 905 * S, 980 * S, 975 * S], fill=(250, 240, 216))
    d.ellipse([560 * S, 918 * S, 920 * S, 962 * S], fill=(232, 216, 188))

    # ---- milk pitcher held by wing, tilted, pouring ----
    px, py = 640, 430
    d.polygon([(px - 70) * S, (py - 60) * S, (px + 85) * S, (py - 25) * S,
               (px + 60) * S, (py + 85) * S, (px - 45) * S, (py + 70) * S],
              fill=(196, 206, 214))
    d.polygon([(px + 85) * S, (py - 25) * S, (px + 130) * S, (py + 5) * S,
               (px + 60) * S, (py + 30) * S], fill=(168, 182, 192))  # spout
    d.ellipse([(px - 72) * S, (py - 78) * S, (px + 88) * S, (py - 38) * S],
              fill=(226, 234, 240))
    d.ellipse([(px - 58) * S, (py - 70) * S, (px + 74) * S, (py - 46) * S],
              fill=(255, 252, 244))  # milk surface
    # thick milk stream spout -> latte, slight wobble (sleepy hand)
    stream = [(768, 440), (752, 500), (760, 558), (744, 612)]
    d.line([(x * S, y * S) for x, y in stream], fill=(255, 252, 244),
           width=17 * S, joint="curve")
    for x, y, r in ((742, 618, 20), (712, 600, 10), (772, 598, 9)):
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S],
                  fill=(255, 252, 244))
    # steam curls over mug
    for x0 in (620, 850):
        pts = [(x0 + 26 * math.sin(t / 38.0), 520 - t) for t in range(0, 150, 6)]
        d.line([(x * S, y * S) for x, y in pts], fill=(240, 248, 248),
               width=9 * S, joint="curve")

    # ---- big Z letters: sleepy, readable at thumbnail size ----
    for (x, y, size, col) in ((498, 168, 84, (255, 226, 150)),
                              (578, 128, 116, (255, 240, 190)),
                              (678, 92, 150, (255, 250, 225))):
        d.text(((x + 5) * S, (y + 5) * S), "Z", font=font(size),
               fill=(16, 52, 62), anchor="mm")
        d.text((x * S, y * S), "Z", font=font(size), fill=col, anchor="mm")

    # caption strip bottom-left, big and neat (the joke's deadpan payoff)
    d.rounded_rectangle([36 * S, 928 * S, 470 * S, 992 * S], radius=18 * S,
                        fill=(16, 52, 62))
    d.text((253 * S, 961 * S), "first latte. nailed it.", font=font(37),
           fill=(255, 240, 200), anchor="mm")

    img = img.resize((1024, 1024), Image.LANCZOS)
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        img.save(out, "PNG", optimize=True)
    except OSError:
        img.save("entry.png", "PNG", optimize=True)


if __name__ == "__main__":
    main()
