#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026 as entry.png (1024x1024).

All artwork is drawn in code with Pillow: a masthead, a big headline story
about the U.S. disabling a ship running the Iran blockade, a drawn sea scene,
and four smaller stories from the same day.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

INK = (18, 18, 18)
PAPER = (250, 247, 238)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GREY = (90, 88, 82)
LIGHT = (232, 228, 218)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left"):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        if align == "center":
            lx = x - draw.textlength(line, font=fnt) // 2
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_ship_scene(draw, x0, y0, x1, y1):
    """A flat-style sea scene: sky, sun, jet, cargo ship, waves."""
    sky = (214, 231, 240)
    sea = (64, 110, 150)
    sea_dark = (38, 78, 118)
    draw.rectangle([x0, y0, x1, y1], fill=sky)
    horizon = y0 + int((y1 - y0) * 0.48)
    # sun
    cx, cy, r = x0 + 84, y0 + 58, 40
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 196, 90))
    # clouds
    for bx, by, s in [(x0 + 330, y0 + 40, 1.0), (x0 + 560, y0 + 26, 0.8)]:
        for dx, dy, rr in [(-38, 0, 22), (0, -10, 26), (38, 0, 22), (0, 6, 24)]:
            draw.ellipse([bx + dx * s - rr * s, by + dy * s - rr * s,
                          bx + dx * s + rr * s, by + dy * s + rr * s],
                         fill=(255, 255, 255))
    # jet (simple silhouette, upper right sky)
    jx, jy = x0 + 640, y0 + 66
    draw.polygon([(jx, jy), (jx + 110, jy + 12), (jx + 110, jy + 20),
                  (jx + 34, jy + 20), (jx + 10, jy + 36), (jx, jy + 36),
                  (jx + 16, jy + 20)], fill=(40, 40, 48))
    draw.line([(jx - 70, jy + 26), (jx - 8, jy + 22)], fill=(255, 255, 255), width=5)
    # sea
    draw.rectangle([x0, horizon, x1, y1], fill=sea)
    for wx in range(x0 + 30, x1 - 20, 90):
        draw.arc([wx, horizon + 18, wx + 56, horizon + 34], 200, 340,
                 fill=(255, 255, 255), width=3)
    # cargo ship
    sx, sy = x0 + 210, horizon + 18
    hull = [(sx, sy), (sx + 430, sy), (sx + 402, sy + 44), (sx + 24, sy + 44)]
    draw.polygon(hull, fill=(150, 44, 36))
    draw.rectangle([sx + 8, sy - 20, sx + 422, sy], fill=(96, 30, 26))
    # containers
    cols = [(214, 90, 40), (40, 110, 70), (220, 170, 60), (60, 90, 150)]
    for i in range(6):
        c = cols[i % len(cols)]
        draw.rectangle([sx + 46 + i * 60, sy - 56, sx + 100 + i * 60, sy - 22],
                       fill=c, outline=(30, 30, 30), width=2)
    # bridge tower
    draw.rectangle([sx + 396, sy - 84, sx + 424, sy - 20], fill=(240, 240, 240),
                   outline=(30, 30, 30), width=2)
    draw.rectangle([sx + 400, sy - 76, sx + 420, sy - 62], fill=(28, 68, 128))
    # impact burst at the stern, clear of the containers
    bx, by = sx - 2, sy - 28
    for dx, dy, rr in [(0, 0, 18), (-15, -9, 12), (13, -13, 12), (-4, -22, 10)]:
        draw.ellipse([bx + dx - rr, by + dy - rr, bx + dx + rr, by + dy + rr],
                     fill=(245, 222, 120), outline=(200, 120, 20), width=2)
    # reflection
    draw.rectangle([x0, y1 - 4, x1, y1], fill=sea_dark)


def draw_chart_icon(draw, x, y, s):
    """Declining bar chart for the France recession story."""
    draw.rectangle([x, y, x + s, y + s], fill=(238, 234, 224))
    vals = [0.78, 0.62, 0.5, 0.34]
    bw = s // 6
    for i, v in enumerate(vals):
        bh = int(s * 0.62 * v)
        bx = x + 10 + i * (bw + 6)
        draw.rectangle([bx, y + s - 14 - bh, bx + bw, y + s - 14],
                       fill=RED if i == 3 else BLUE)
    draw.line([(x + 8, y + s - 14), (x + s - 8, y + s - 14)], fill=INK, width=2)


def draw_stars_icon(draw, x, y, s):
    """Circle of stars for the EU summit story."""
    import math
    draw.rectangle([x, y, x + s, y + s], fill=(28, 68, 128))
    cx, cy, r = x + s // 2, y + s // 2, s // 3
    for i in range(12):
        a = math.radians(i * 30 - 90)
        px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(240, 196, 90))
    draw.line([(x + s // 2 - 16, y + s // 2), (x + s // 2 + 16, y + s // 2)],
              fill=(240, 196, 90), width=4)


def draw_flags_icon(draw, x, y, s):
    """Two small flags side by side for the Zelensky / Trump story."""
    draw.rectangle([x, y, x + s, y + s], fill=(238, 234, 224))
    # Ukraine flag on the left pole
    draw.rectangle([x + 10, y + 16, x + 46, y + 30], fill=(0, 87, 184))
    draw.rectangle([x + 10, y + 30, x + 46, y + 44], fill=(255, 215, 0))
    draw.line([(x + 10, y + 16), (x + 10, y + 84)], fill=INK, width=3)
    # US flag on the right pole: red/white stripes, blue canton
    for i in range(4):
        col = (178, 34, 34) if i % 2 == 0 else (255, 255, 255)
        draw.rectangle([x + 50, y + 44 + i * 8, x + 86, y + 52 + i * 8],
                       fill=col)
    draw.rectangle([x + 50, y + 44, x + 64, y + 60], fill=(28, 68, 128))
    draw.line([(x + 86, y + 44), (x + 86, y + 84)], fill=INK, width=3)


def draw_storm_icon(draw, x, y, s):
    """Storm cloud with rain and lightning for the storm story."""
    draw.rectangle([x, y, x + s, y + s], fill=(238, 234, 224))
    cx, cy = x + s // 2, y + s // 2 - 12
    for dx, dy, rr in [(-26, 0, 20), (0, -12, 24), (26, 0, 20), (0, 6, 22)]:
        draw.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr, cy + dy + rr],
                     fill=(70, 76, 88))
    for i, rx in enumerate([-22, 0, 22]):
        draw.line([(x + s // 2 + rx, y + s - 30), (x + s // 2 + rx, y + s - 16)],
                  fill=(28, 68, 128), width=4)
    draw.polygon([(x + s // 2 + 4, y + s - 34), (x + s // 2 - 6, y + s - 12),
                  (x + s // 2 + 2, y + s - 12), (x + s // 2 - 8, y + s - 2),
                  (x + s // 2 + 10, y + s - 14), (x + s // 2 + 2, y + s - 14)],
                 fill=(240, 196, 90), outline=(180, 120, 20))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 40  # margin
    cx = W // 2

    # ---- Masthead ----
    f_name = font(SERIF_B, 74)
    name = "THE WORLD TODAY"
    d.text((cx - d.textlength(name, font=f_name) // 2, 26), name,
           font=f_name, fill=INK)
    rule(d, mx, 112, W - mx, 3)
    f_date = font(SANS_B, 30)
    date = "FRIDAY 27 NOVEMBER 2026"
    d.text((cx - d.textlength(date, font=f_date) // 2, 122), date,
           font=f_date, fill=RED)
    f_tag = font(SERIF_I, 22)
    tag = "One day's world news, in one page"
    d.text((cx - d.textlength(tag, font=f_tag) // 2, 160), tag,
           font=f_tag, fill=GREY)
    rule(d, mx, 192, W - mx, 2)

    # ---- Headline ----
    f_kick = font(SANS_B, 22)
    d.text((mx, 204), "GULF OF OMAN  ·  U.S.–IRAN", font=f_kick, fill=BLUE)
    f_head = font(SERIF_B, 52)
    head_lines = wrap(d, "U.S. jet disables ship running Iran blockade",
                      f_head, W - 2 * mx)
    y = 232
    y = text_block(d, mx, y, head_lines, f_head, leading=58)
    f_sub = font(SERIF_I, 25)
    sub = ("A U.S. aircraft fired on the Palau-flagged Pacific Archer as it "
           "tried to leave Bandar Abbas; its crew was unharmed. Iran says "
           "its commandos retook two seized tankers.")
    y = text_block(d, mx, y + 6, wrap(d, sub, f_sub, W - 2 * mx), f_sub,
                   leading=30)
    rule(d, mx, y + 10, W - mx, 2)

    # ---- Main picture ----
    pic_y0 = y + 20
    pic_y1 = pic_y0 + 176
    draw_ship_scene(d, mx, pic_y0, W - mx, pic_y1)
    f_cap = font(SERIF_I, 19)
    cap = ("The Pacific Archer, disabled in the Gulf of Oman — the 15th ship "
           "stopped since the blockade began.")
    text_block(d, mx, pic_y1 + 8,
               wrap(d, cap, f_cap, W - 2 * mx), f_cap, fill=GREY, leading=24)

    # ---- Secondary stories, 2 x 2 ----
    grid_y = pic_y1 + 46
    col_w = (W - 2 * mx - 24) // 2
    row_h = 126
    stories = [
        ("FRANCE", "France slips into recession",
         "GDP fell 0.2% in the third quarter, revised official data show.",
         draw_chart_icon),
        ("BRUSSELS", "EU summit ends with no deal",
         "No budget agreement and no \u20ac45bn loan for Ukraine; "
         "talks move to December.",
         draw_stars_icon),
        ("KYIV · WASHINGTON", "Zelensky calls Trump's Putin \u2018friend\u2019 label \u2018strange\u2019",
         "In a BBC interview, he questions the U.S. leader's warmth "
         "toward Moscow.",
         draw_flags_icon),
        ("UNITED STATES", "Thanksgiving storm cuts power to 800,000",
         "High winds and flooding hit the East Coast, leaving homes "
         "dark on the holiday.",
         draw_storm_icon),
    ]
    for i, (kicker, head, body, icon_fn) in enumerate(stories):
        x = mx + (i % 2) * (col_w + 24)
        yy = grid_y + (i // 2) * (row_h + 12)
        if i in (0, 2):
            rule(d, x, yy - 8, x + col_w, 1, fill=GREY)
        icon_fn(d, x, yy, 92)
        tx = x + 104
        d.text((tx, yy), kicker, font=font(SANS_B, 17), fill=BLUE)
        f_sh = font(SERIF_B, 23)
        hy = text_block(d, tx, yy + 24,
                        wrap(d, head, f_sh, col_w - 104), f_sh, leading=27)
        f_sb = font(SERIF, 18)
        text_block(d, tx, hy + 4,
                   wrap(d, body, f_sb, col_w - 104), f_sb, leading=22)

    # ---- Bottom strip ----
    by = grid_y + 2 * row_h + 22
    rule(d, mx, by, W - mx, 2)
    f_bot = font(SERIF_B, 21)
    bot = ("ALSO: U.S. trade deficit widens to $149.5bn in October "
           "as imports hit a record.")
    d.text((cx - d.textlength(bot, font=f_bot) // 2, by + 9), bot,
           font=f_bot, fill=INK)
    rule(d, mx, by + 42, W - mx, 2)

    img.save(OUT, optimize=True)
    print("saved", OUT, img.size)


if __name__ == "__main__":
    main()
