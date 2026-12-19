"""Typing Park classroom printables, made from the lessons course (Claude, 2026-12-20).

  assets/downloads/typingpark-certificate-grade-N.pdf     a certificate for finishing Grade N's lessons
                                                          (US Letter, landscape; name, date and teacher lines)
  assets/downloads/typingpark-progress-chart-grade-N.pdf  every lesson of Grade N with three stars to color
                                                          and a date (US Letter, portrait)
  assets/images/cert-grade-N.jpg, chart-grade-N.jpg       small previews for the website

Run from anywhere: python make_printables.py   (needs Pillow). Lesson names and goals come from
lessons/lessons-data.js (made by make_course.py), so run this again after changing the course.
Fonts: the site's Ranchers and Poppins (free Google fonts), kept in the Marketing folder.
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", ".."))
FONTS = r"C:\Users\mecha\OneDrive\Documents\Typing Park\Marketing\fonts"
FUN = os.path.join(FONTS, "Ranchers-Regular.ttf")
BODY = os.path.join(FONTS, "Poppins-SemiBold.ttf")
NAVY, INK, MUTED = (28, 36, 75), (50, 74, 109), (106, 120, 145)
PINK, SKY, GREEN, YELLOW, SOFT, LINE = (255, 42, 122), (47, 189, 242), (140, 194, 15), (252, 199, 18), (234, 247, 255), (205, 220, 235)
DPI = 300


def font(path, size):
    return ImageFont.truetype(path, size)


def centred(d, cx, y, text, f, fill):
    w = d.textbbox((0, 0), text, font=f)[2]
    d.text((cx - w / 2, y), text, font=f, fill=fill)


def course():
    s = open(os.path.join(SITE, "lessons", "lessons-data.js"), encoding="utf-8").read()
    return json.loads(s[s.index("{"):s.rindex("}") + 1])


def animals(scale):
    """The ten finger animals (left hand pinky..thumb, right hand thumb..pinky), happy faces."""
    art = os.path.join(SITE, "lessons", "art")
    order = [("L", f) for f in ["pinky", "ring", "middle", "pointer", "thumb"]] + \
            [("R", f) for f in ["thumb", "pointer", "middle", "ring", "pinky"]]
    out = []
    for side, f in order:
        body = Image.open(os.path.join(art, "animal-%s-%s.webp" % (side, f))).convert("RGBA")
        face = Image.open(os.path.join(art, "animal-%s-%s-happy.webp" % (side, f))).convert("RGBA")
        body.alpha_composite(face)
        out.append(body.resize((round(body.width * scale), round(body.height * scale)), Image.LANCZOS))
    return out


def logo(width):
    im = Image.open(os.path.join(SITE, "assets", "images", "logo.png")).convert("RGBA")
    return im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)


# ---------------------------------------------------------------- certificate
def certificate(grade):
    W, H = 3300, 2550
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((90, 90, W - 90, H - 90), radius=90, outline=SKY, width=36)
    d.rounded_rectangle((170, 170, W - 170, H - 170), radius=60, outline=NAVY, width=8)
    for i, (x, y) in enumerate([(300, 300), (W - 300, 300), (300, H - 300), (W - 300, H - 300)]):
        c = [PINK, GREEN, YELLOW, SKY][i]
        d.ellipse((x - 46, y - 46, x + 46, y + 46), fill=c)
    lg = logo(1000)
    img.paste(lg, ((W - lg.width) // 2, 250), lg)
    cx = W // 2
    centred(d, cx, 600, "Certificate of Achievement", font(FUN, 230), NAVY)
    centred(d, cx, 930, "This certificate is proudly presented to", font(BODY, 78), MUTED)
    d.line((700, 1330, W - 700, 1330), fill=NAVY, width=7)
    centred(d, cx, 1400, "for completing the %s typing lessons on Typing Park" % grade["name"], font(BODY, 86), NAVY)
    goal = grade["target"].split(",")[0]
    centred(d, cx, 1530, "Typing speed goal: %s" % goal, font(BODY, 64), INK)
    for x0, x1, label in [(520, 1320, "Date"), (W - 1320, W - 520, "Teacher")]:
        d.line((x0, 1860, x1, 1860), fill=NAVY, width=6)
        centred(d, (x0 + x1) / 2, 1885, label, font(BODY, 56), MUTED)
    row = animals(0.62)
    total = sum(a.width for a in row) + 40 * (len(row) - 1) + 120
    x = (W - total) // 2
    for i, a in enumerate(row):
        img.paste(a, (x, 2330 - a.height), a)
        x += a.width + (160 if i == 4 else 40)
    return img


# ---------------------------------------------------------------- progress chart
ROWS_PER_PAGE = 32


def star(d, cx, cy, r, width=6):
    import math
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, outline=NAVY, width=width)


def chart_pages(grade, units, lessons):
    W, H = 2550, 3300
    rows = []
    for u in units:
        rows.append(("unit", u["title"]))
        rows += [("lesson", l) for l in lessons if l["unit"] == u["id"]]
    pages = [rows[i:i + ROWS_PER_PAGE] for i in range(0, len(rows), ROWS_PER_PAGE)]
    out = []
    for p, page in enumerate(pages):
        img = Image.new("RGB", (W, H), "white")
        d = ImageDraw.Draw(img)
        lg = logo(560)
        img.paste(lg, (150, 120), lg)
        d.text((800, 120), "%s Typing Lessons" % grade["name"], font=font(FUN, 150), fill=NAVY)
        d.text((805, 300), "My progress  \u00b7  color a star for each one you earn", font=font(BODY, 52), fill=INK)
        d.text((150, 440), "Name", font=font(BODY, 56), fill=MUTED)
        d.line((330, 500, 1450, 500), fill=NAVY, width=5)
        d.text((1560, 440), "Class", font=font(BODY, 56), fill=MUTED)
        d.line((1730, 500, W - 150, 500), fill=NAVY, width=5)
        # table
        x0, x1 = 150, W - 150
        cols = [x0, x0 + 170, x0 + 1450, x0 + 1900, x1]
        y = 600
        d.rounded_rectangle((x0, y, x1, y + 100), radius=24, fill=NAVY)
        for i, t in enumerate(["#", "Lesson", "Stars", "Date"]):
            d.text((cols[i] + 30, y + 18), t, font=font(BODY, 52), fill="white")
        y += 110
        rh = 72
        for kind, item in page:
            if kind == "unit":
                d.rectangle((x0, y, x1, y + rh), fill=SOFT)
                d.text((x0 + 30, y + 10), item, font=font(BODY, 44), fill=NAVY)
            else:
                d.text((cols[0] + 30, y + 10), str(item["num"]), font=font(BODY, 44), fill=INK)
                d.text((cols[1] + 30, y + 10), item["title"], font=font(BODY, 44), fill=INK)
                for k in range(3):
                    star(d, cols[2] + 90 + k * 120, y + rh / 2 + 3, 30)
                d.line((cols[3] + 30, y + rh - 14, x1 - 30, y + rh - 14), fill=LINE, width=4)
            d.line((x0, y + rh, x1, y + rh), fill=LINE, width=3)
            y += rh
        foot = "typingpark.com/lessons"
        if len(pages) > 1:
            foot += "   \u00b7   page %d of %d" % (p + 1, len(pages))
        centred(d, W / 2, H - 150, foot, font(BODY, 42), MUTED)
        out.append(img)
    return out


def main():
    c = course()
    dl = os.path.join(SITE, "assets", "downloads")
    im_dir = os.path.join(SITE, "assets", "images")
    for i, g in enumerate(c["grades"], 1):
        cert = certificate(g)
        cert.save(os.path.join(dl, "typingpark-certificate-grade-%d.pdf" % i), resolution=DPI)
        prev = cert.resize((900, round(900 * cert.height / cert.width)), Image.LANCZOS)
        prev.save(os.path.join(im_dir, "cert-grade-%d.jpg" % i), quality=85)
        units = [u for u in c["units"] if u["grade"] == g["id"]]
        lessons = [l for l in c["lessons"] if l["grade"] == g["id"]]
        pages = chart_pages(g, units, lessons)
        pages[0].save(os.path.join(dl, "typingpark-progress-chart-grade-%d.pdf" % i), resolution=DPI,
                      save_all=True, append_images=pages[1:])
        prev = pages[0].resize((600, round(600 * pages[0].height / pages[0].width)), Image.LANCZOS)
        prev.save(os.path.join(im_dir, "chart-grade-%d.jpg" % i), quality=85)
        print(g["name"], "lessons", len(lessons), "chart pages", len(pages))


if __name__ == "__main__":
    main()
