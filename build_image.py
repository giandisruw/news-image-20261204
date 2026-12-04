#!/usr/bin/env python3
"""Draw the front page of THE WORLD for Friday, 4 December 2026.

A self-contained newspaper front page drawn with Pillow. Every shape and
every word is fixed in this file: no clock, no randomness, no network, so
two runs produce byte-identical PNG files.

Layout (1024 x 1024, paper background):
  masthead with the paper name and the date
  lead story: Edmundo Gonzalez returns to Venezuela, with a drawn scene
  six more stories in two columns
  a ticker band along the bottom with the day's lighter news

Run:  python3 build_image.py
Out:  entry.png next to this file.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 30
CONTENT = W - 2 * MARGIN  # 964

PAPER = (247, 243, 232)
INK = (18, 18, 18)
GREY = (96, 96, 92)
DECK = (58, 58, 58)
RED = (178, 34, 34)
DARK_RED = (139, 0, 0)
NAVY = (16, 32, 64)
DUSK = (232, 178, 120)
DUSK_TOP = (250, 214, 170)
RUNWAY = (70, 70, 74)
PLANE = (240, 240, 238)
FLAG_YELLOW = (252, 209, 22)
FLAG_BLUE = (0, 56, 147)
FLAG_RED = (206, 17, 38)
GOLD = (201, 162, 39)
GREEN = (26, 94, 58)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    """Greedy word wrap; returns lines that fit max_w."""
    out = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            out.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if d.textlength(trial, font=font) <= max_w:
                line = trial
            else:
                out.append(line)
                line = word
        out.append(line)
    return out


def block(d, x, y, text, font, fill, max_w, leading):
    """Draw wrapped text; returns the y just below the last line."""
    for line in wrap(d, text, font, max_w):
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def centre(d, cx, y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text((cx - w / 2, y), text, font=font, fill=fill)
    return y + font.size


def hline(d, x0, y, x1, width=2):
    d.line([(x0, y), (x1, y)], fill=INK, width=width)


def venezuela_flag(d, x, y, w, h):
    """Venezuelan flag: yellow-blue-red bands, arc of eight stars."""
    third = h / 3
    d.rectangle([x, y, x + w, y + third], fill=FLAG_YELLOW)
    d.rectangle([x, y + third, x + w, y + 2 * third], fill=FLAG_BLUE)
    d.rectangle([x, y + 2 * third, x + w, y + h], fill=FLAG_RED)
    cy = y + third + third * 0.42
    for i in range(8):
        # stars along a shallow arc across the blue band
        sx = x + w * (0.14 + 0.72 * i / 7)
        sy = cy - 6 * abs(i - 3.5) / 3.5
        d.regular_polygon((sx, sy, 3), 5, fill=(255, 255, 255))


def draw_lead_scene(d, x, y, w, h):
    """The lead picture: a plane touching down at Caracas airport at
    dusk, the Venezuelan flag flying, crowds waiting on the tarmac.

    Vertical plan inside the scene (h = 260):
      sky y..y+150, sun low on the horizon, flag pole y+14..y+120,
      plane body y+96..y+150, runway y+150..y+190,
      crowd silhouettes y+190..bottom.
    """
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    # Dusk sky: three horizontal bands, light to warm.
    d.rectangle([x + 2, y + 2, x + w - 2, y + 60], fill=DUSK_TOP)
    d.rectangle([x + 2, y + 60, x + w - 2, y + 110], fill=(244, 196, 144))
    d.rectangle([x + 2, y + 110, x + w - 2, y + 152], fill=DUSK)
    # Low sun, clear of the plane, and a few clouds.
    sun_cx, sun_cy = x + w * 0.88, y + 92
    d.ellipse([sun_cx - 26, sun_cy - 26, sun_cx + 26, sun_cy + 26],
              fill=(255, 214, 120))
    for cx, cy, cw in ((x + w * 0.18, y + 42, 120), (x + w * 0.45, y + 70, 150)):
        d.ellipse([cx, cy, cx + cw, cy + 16], fill=(255, 240, 220))
    # Flag pole and flag on the left.
    pole_x = x + 64
    d.line([(pole_x, y + 14), (pole_x, y + 150)], fill=INK, width=3)
    venezuela_flag(d, pole_x + 3, y + 14, 92, 56)
    # Distant terminal block.
    d.rectangle([x + w * 0.60, y + 118, x + w - 2, y + 152],
                fill=(120, 108, 96))
    for i in range(6):
        wx = x + w * (0.62 + i * 0.06)
        d.rectangle([wx, y + 126, wx + 22, y + 142], fill=(255, 232, 160))
    # The plane: fuselage with a tapered nose, tall tail fin, swept
    # wing, windows, and landing gear.
    py = y + 96
    nose_x = x + w - 130
    d.rectangle([x + 170, py, nose_x, py + 34], fill=PLANE)
    d.polygon([(nose_x, py), (nose_x + 62, py + 14),
               (nose_x + 62, py + 22), (nose_x, py + 34)], fill=PLANE)
    d.polygon([(x + 170, py + 34), (x + 132, py + 34),
               (x + 148, py - 34), (x + 186, py - 34)], fill=PLANE)
    d.polygon([(x + 148, py - 34), (x + 186, py - 34),
               (x + 186, py), (x + 170, py)], fill=FLAG_BLUE)
    d.polygon([(x + w * 0.52, py + 34), (x + w * 0.44, py + 78),
               (x + w * 0.56, py + 78), (x + w * 0.62, py + 34)],
              fill=(210, 210, 208))
    d.rectangle([x + 170, py + 24, nose_x, py + 34], fill=FLAG_BLUE)
    # Cockpit windows on the tapered nose.
    d.polygon([(nose_x + 8, py + 8), (nose_x + 34, py + 10),
               (nose_x + 30, py + 18), (nose_x + 8, py + 17)],
              fill=(90, 130, 170))
    for i in range(7):
        wx = x + 210 + i * 62
        d.rectangle([wx, py + 8, wx + 26, py + 18], fill=(90, 130, 170))
    for wx in (x + 260, x + 520, x + w - 200):
        d.line([(wx, py + 34), (wx, py + 46)], fill=INK, width=4)
        d.ellipse([wx - 8, py + 44, wx + 8, py + 60], fill=(30, 30, 30))
    # Runway with centre dashes.
    d.rectangle([x + 2, y + 152, x + w - 2, y + 192], fill=RUNWAY)
    for tx in range(x + 24, x + w - 40, 64):
        d.rectangle([tx, y + 170, tx + 34, y + 174], fill=(240, 240, 240))
    # Crowd waiting on the tarmac: heads and shoulders.
    crowd_y = y + h - 4
    for i, cx in enumerate(range(x + 40, x + w - 30, 46)):
        suit = NAVY if i % 3 else (60, 60, 60)
        d.ellipse([cx - 9, crowd_y - 52, cx + 9, crowd_y - 34],
                  fill=(232, 190, 150))
        d.rectangle([cx - 12, crowd_y - 34, cx + 12, crowd_y - 4], fill=suit)
    # A small placard held up above the crowd.
    d.rectangle([x + w * 0.44, crowd_y - 94, x + w * 0.58, crowd_y - 68],
                fill=(255, 255, 255), outline=INK, width=2)
    d.text((x + w * 0.44 + 8, crowd_y - 90), "ELECTIONS NOW",
           font=fnt(SANS_BOLD, 15), fill=DARK_RED)


def story(d, x, y, w, kicker, headline, deck, accent):
    """One story cell: coloured kicker, bold headline, short deck."""
    d.rectangle([x, y, x + w, y + 4], fill=accent)
    y += 9
    y = block(d, x, y, kicker, fnt(SANS_BOLD, 14), accent, w, 18)
    y = block(d, x, y + 2, headline, fnt(SERIF_BOLD, 19), INK, w, 23)
    y = block(d, x, y + 2, deck, fnt(SANS, 15), DECK, w, 19)
    return y


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -----------------------------------------------------
    y = 20
    y = centre(d, W // 2, y, "THE WORLD", fnt(SERIF_BOLD, 72), INK)
    hline(d, MARGIN, y + 10, W - MARGIN, 4)
    y += 18
    y = centre(d, W // 2, y, "Friday, 4 December 2026",
               fnt(SERIF, 22), INK)
    y += 6
    hline(d, MARGIN, y, W - MARGIN, 2)

    # ---- Lead headline ------------------------------------------------
    y += 10
    y = centre(d, W // 2, y, "GONZÁLEZ COMES HOME",
               fnt(SERIF_BOLD, 40), DARK_RED)
    y = centre(d, W // 2, y + 2,
               "Venezuela's exiled opposition leader returns",
               fnt(SERIF, 24), INK)
    y += 8

    # ---- Lead picture -------------------------------------------------
    scene_h = 260
    draw_lead_scene(d, MARGIN, y, CONTENT, scene_h)
    y += scene_h + 8
    y = centre(d, W // 2, y,
               "Edmundo González, 77, lands in Caracas after two years "
               "in exile in Spain.",
               fnt(SANS, 16), GREY)
    y += 8
    hline(d, MARGIN, y, W - MARGIN, 2)
    y += 10

    # ---- Other stories, two columns -----------------------------------
    col_w = (CONTENT - 36) // 2
    left_x = MARGIN
    right_x = MARGIN + col_w + 36

    left = [
        ("INDIA  •  MUMBAI", "Central bank stuns with a half-point rate rise",
         "The Reserve Bank lifts its rate to 6% to fight inflation; most "
         "economists had expected half that.", RED),
        ("GAZA", "500 peacekeepers for Gaza within 60 days",
         "The US general commanding the international force names Morocco, "
         "Kosovo and Albania as the first troop contributors.", NAVY),
        ("TECHNOLOGY", "Nvidia chief admits chips were smuggled to China",
         "Jensen Huang tells a US Senate hearing that Nvidia chips reached "
         "China improperly.", DARK_RED),
    ]
    right = [
        ("UNITED STATES", "Trump signs permitting overhaul, vows Keystone XL",
         "The new law caps most project reviews at 60 days; Trump says the "
         "long-stalled pipeline will now be completed.", NAVY),
        ("UKRAINE  •  BERLIN", "Germany summons Russian envoy over embassy strike",
         "Berlin protests after a drone strike damaged its Kyiv embassy and "
         "pledges more air-defence missiles to Ukraine.", RED),
        ("EUROPE", "EU agrees a smaller migration solidarity pool",
         "States settle on 30,000 relocations or €600 million for 2027, "
         "below the Commission's original proposal.", DARK_RED),
    ]

    ly = y
    for kicker, head, deck, accent in left:
        ly = story(d, left_x, ly, col_w, kicker, head, deck, accent)
        ly += 10
    ry = y
    for kicker, head, deck, accent in right:
        ry = story(d, right_x, ry, col_w, kicker, head, deck, accent)
        ry += 10

    # ---- Ticker --------------------------------------------------------
    ticker_y = H - 96
    d.rectangle([0, ticker_y, W, H], fill=NAVY)
    d.rectangle([0, ticker_y, W, ticker_y + 3], fill=GOLD)
    centre(d, W // 2, ticker_y + 14, "THE DAY IN BRIEF",
           fnt(SANS_BOLD, 15), GOLD)
    centre(d, W // 2, ticker_y + 38,
           "Serbia's ruling party to boycott the 27 December election   •   "
           "Oil falls about $2 a barrel",
           fnt(SANS, 17), (235, 235, 235))
    centre(d, W // 2, ticker_y + 64,
           "Bitcoin in its sharpest daily sell-off in four years   •   "
           "Kim Jong Un back home by train at dawn",
           fnt(SANS, 17), (235, 235, 235))

    return img


if __name__ == "__main__":
    image = build()
    image.save("entry.png", format="PNG")
    print("wrote entry.png", image.size)
