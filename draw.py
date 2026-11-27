"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

Run: python3 draw.py  -> writes entry.png next to this file.
Only Pillow + DejaVu fonts are used at build time; the shipped main.py
just copies entry.png, so the entry itself needs no third-party code.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 24, 24)
RED = (178, 34, 28)
BLUE = (28, 68, 128)
GREY = (110, 108, 100)
LINE = (180, 174, 160)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines fitting width px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_panel(d, x, y, w, h, kicker, color, headline, summary, icon):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, outline=LINE, width=2)
    d.rounded_rectangle([x, y, x + w, y + 34], radius=10, fill=color)
    d.rectangle([x, y + 24, x + w, y + 34], fill=color)
    d.text((x + 12, y + 8), kicker, font=font(SANS_B, 17), fill=(255, 255, 255))
    # Headline across the full panel width (up to 3 lines).
    hf = font(SERIF_B, 25)
    lines = wrap(d, headline, hf, w - 24)
    ty = y + 46
    for ln in lines[:3]:
        d.text((x + 12, ty), ln, font=hf, fill=INK)
        ty += 30
    # Summary on the left, icon on the right, bottom-aligned.
    sf = font(SANS, 18)
    slines = wrap(d, summary, sf, w - 24 - 76)
    sy = y + h - 12 - 22 * len(slines[:2])
    for ln in slines[:2]:
        d.text((x + 12, sy), ln, font=sf, fill=(70, 68, 62))
        sy += 22
    icon(d, x + w - 76, y + h - 76, 64, color)


def icon_atom(d, x, y, s, color):
    cx, cy = x + s // 2, y + s // 2
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color)
    for ang in (0, 60, 120):
        d.arc([x + 4, y + 4, x + s - 4, y + s - 4], 0, 360, fill=color, width=4)
    d.ellipse([x + 4, y + s // 2 - 14, x + s - 4, y + s // 2 + 14], outline=color, width=4)
    d.ellipse([x + s // 2 - 14, y + 4, x + s // 2 + 14, y + s - 4], outline=color, width=4)


def icon_truck(d, x, y, s, color):
    d.rounded_rectangle([x, y + 18, x + s - 22, y + 44], radius=4, fill=color)
    d.polygon([(x + s - 22, y + 24), (x + s - 6, y + 24), (x + s, y + 44),
               (x + s - 22, y + 44)], fill=color)
    for wx in (x + 12, x + 34, x + s - 12):
        d.ellipse([wx - 7, y + 44, wx + 7, y + 58], fill=INK)
    d.polygon([(x + 16, y + 2), (x + 24, y + 14), (x + 32, y + 2),
               (x + 40, y + 16), (x + 26, y + 20)], fill=(224, 122, 26))


def icon_flame(d, x, y, s, color):
    d.polygon([(x + s // 2, y + 2), (x + s - 6, y + 30), (x + s - 2, y + 46),
               (x + s // 2 + 8, y + 58), (x + 8, y + 58), (x + 2, y + 40),
               (x + 10, y + 26)], fill=(224, 122, 26))
    d.polygon([(x + s // 2, y + 26), (x + s - 14, y + 44), (x + s // 2 + 4, y + 56),
               (x + 16, y + 56), (x + 14, y + 42)], fill=(240, 196, 40))
    d.rectangle([x + 4, y + 58, x + s - 4, y + 62], fill=INK)


def icon_storm(d, x, y, s, color):
    d.ellipse([x + 4, y + 10, x + 34, y + 34], fill=color)
    d.ellipse([x + 22, y + 2, x + 54, y + 32], fill=color)
    d.ellipse([x + 40, y + 12, x + s - 2, y + 34], fill=color)
    d.rectangle([x + 4, y + 24, x + s - 2, y + 36], fill=color)
    d.polygon([(x + 30, y + 36), (x + 20, y + 58), (x + 30, y + 58),
               (x + 40, y + 38), (x + 32, y + 38)], fill=(240, 196, 40))
    for rx in (x + 8, x + 52):
        d.line([(rx, y + 44), (rx - 4, y + 58)], fill=color, width=4)


def icon_percent(d, x, y, s, color):
    d.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], outline=color, width=5)
    d.text((x + 12, y + 8), "%", font=font(SANS_B, 40), fill=color)


def icon_rocket(d, x, y, s, color):
    d.polygon([(x + s // 2, y + 2), (x + s // 2 + 12, y + 24), (x + s // 2 - 12, y + 24)],
              fill=color)
    d.rounded_rectangle([x + s // 2 - 12, y + 22, x + s // 2 + 12, y + 46],
                        radius=6, fill=color)
    d.polygon([(x + s // 2 - 12, y + 34), (x + s // 2 - 24, y + 50),
               (x + s // 2 - 12, y + 46)], fill=(224, 122, 26))
    d.polygon([(x + s // 2 + 12, y + 34), (x + s // 2 + 24, y + 50),
               (x + s // 2 + 12, y + 46)], fill=(224, 122, 26))
    d.polygon([(x + s // 2 - 7, y + 48), (x + s // 2, y + 62),
               (x + s // 2 + 7, y + 48)], fill=(240, 196, 40))
    for sx, sy in ((x + 2, y + 8), (x + s - 6, y + 16), (x + 6, y + 52)):
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28  # margin

    # ---- Masthead ----
    d.text((m, 30), "THE WORLD TODAY", font=font(SERIF_B, 74), fill=INK)
    d.line([(m, 122), (W - m, 122)], fill=RED, width=5)
    d.text((m, 132), "FRIDAY 27 NOVEMBER 2026  •  ONE DAY, ONE PAGE",
           font=font(SANS_B, 24), fill=RED)
    d.text((W - m - d.textlength("ALL THE NEWS THAT FITS", font=font(SANS, 20)),
            134), "ALL THE NEWS THAT FITS", font=font(SANS, 20), fill=GREY)

    # ---- Lead story: Ukraine ----
    lx, ly, lw, lh = m, 172, W - 2 * m, 218
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=10, fill=(232, 228, 216))
    d.line([(lx, ly), (lx + lw, ly)], fill=RED, width=4)
    d.text((lx + 16, ly + 12), "UKRAINE  •  LEAD STORY", font=font(SANS_B, 19), fill=RED)
    hf = font(SERIF_B, 34)
    lead = "Zelenskyy warns Russia may hit the power grid again"
    for i, ln in enumerate(wrap(d, lead, hf, 560)):
        d.text((lx + 16, ly + 44 + i * 40), ln, font=hf, fill=INK)
    sf = font(SANS, 21)
    for i, ln in enumerate(wrap(d, "Russian strikes kill five and cut power; EU leaders split over a €45bn loan to Kyiv.",
                                 sf, 560)):
        d.text((lx + 16, ly + 132 + i * 26), ln, font=sf, fill=(70, 68, 62))
    # Pylon + lightning illustration, right side
    px, py = lx + 640, ly + 20
    d.rectangle([px, py, px + 300, py + 178], fill=(38, 52, 84))
    d.line([(px + 150, py + 178), (px + 150, py + 40)], fill=(210, 208, 200), width=6)
    d.line([(px + 96, py + 60), (px + 204, py + 60)], fill=(210, 208, 200), width=5)
    d.line([(px + 112, py + 92), (px + 188, py + 92)], fill=(210, 208, 200), width=5)
    d.line([(px + 150, py + 40), (px + 96, py + 60)], fill=(210, 208, 200), width=4)
    d.line([(px + 150, py + 40), (px + 204, py + 60)], fill=(210, 208, 200), width=4)
    d.polygon([(px + 250, py + 18), (px + 228, py + 78), (px + 246, py + 78),
               (px + 224, py + 132), (px + 262, py + 66), (px + 244, py + 66)],
              fill=(240, 196, 40))
    d.text((px + 12, py + 148), "KYIV BRACES", font=font(SANS_B, 18), fill=(255, 255, 255))

    # ---- Six story panels, 3 x 2 ----
    pw, ph = 310, 246
    gap = 19
    panels = [
        ("NORTH KOREA", (122, 28, 28), "Kim orders nuclear arsenal expansion",
         "More warheads vowed despite US overture.", icon_atom),
        ("EGYPT", (150, 80, 20), "Cairo tanker crash kills at least 31",
         "Tanker overturns and erupts in flames.", icon_truck),
        ("THAILAND", (168, 96, 10), "Bangkok refinery blast injures seven",
         "Bangchak shuts all units after blast.", icon_flame),
        ("UNITED STATES", (28, 68, 128), "Thanksgiving storm postpones Macy's parade",
         "First postponement in 100 years; flights hit.", icon_storm),
        ("TRADE", (20, 90, 60), "Trump plans 25% tariff on India",
         "Cites overcapacity and forced labour.", icon_percent),
        ("SPACE", (90, 40, 110), "Musk: SpaceX shares for every US child",
         "US clears 1m SpaceX data-centre satellites.", icon_rocket),
    ]
    for i, (kick, color, head, summ, icon) in enumerate(panels):
        x = m + (i % 3) * (pw + gap)
        y = 410 + (i // 3) * (ph + gap)
        draw_panel(d, x, y, pw, ph, kick, color, head, summ, icon)

    # ---- Footer strip ----
    fy = 948
    d.line([(m, fy), (W - m, fy)], fill=LINE, width=2)
    ff = font(SANS, 19)
    foot = ("ALSO:  Ibiza tanker capsizes, one dead  •  Ebola in DR Congo passes 12,000 cases  •  "
            "Steelers release Rodgers  •  Gukesh–Sindarov draw, Game 3  •  Black Friday")
    for i, ln in enumerate(wrap(d, foot, ff, W - 2 * m)):
        d.text((m, fy + 10 + i * 24), ln, font=ff, fill=(70, 68, 62))

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
