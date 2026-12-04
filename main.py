"""News Front Page 4 December - "THE DAILY GLOBE".

Renders a one-page newspaper front page (1024x1024 PNG) using ONLY the
Python standard library: os, struct, zlib. No Pillow, no other imports.
Own pixel buffer, own 5x7 bitmap font, own PNG encoder.
"""

import os
import struct
import zlib

W = 1024
H = 1024

PAPER = (246, 241, 226)
INK = (20, 20, 20)
RED = (178, 34, 34)
SKY = (224, 198, 158)
SAND = (210, 178, 124)
SUN = (240, 180, 60)
NAVY = (30, 52, 96)
WHITE = (255, 255, 255)
GRAY_D = (72, 72, 72)
GRAY_L = (128, 128, 128)
ORANGE = (235, 120, 30)
FIRE = (210, 45, 25)
BLDG = (96, 84, 66)
BLDG2 = (120, 106, 84)
TOWER = (70, 62, 50)
DARK = (16, 16, 16)
SMOKE = (96, 96, 96)

canvas = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        canvas[i], canvas[i + 1], canvas[i + 2] = c


def fill(x, y, w, h, c):
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(W, x + w)
    y1 = min(H, y + h)
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        for xx in range(x0, x1):
            i = base + (xx - x0) * 3
            canvas[i], canvas[i + 1], canvas[i + 2] = c


def border(x, y, w, h, c, t=1):
    fill(x, y, w, t, c)
    fill(x, y + h - t, w, t, c)
    fill(x, y, t, h, c)
    fill(x + w - t, y, t, h, c)


def rule(x, y, w, c, t=1):
    fill(x, y, w, t, c)


def isqrt(n):
    if n <= 0:
        return 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def blob(cx, cy, r, c):
    for dy in range(-r, r + 1):
        dx = isqrt(r * r - dy * dy)
        fill(cx - dx, cy + dy, dx * 2 + 1, 1, c)


# 5x7 bitmap font, drawn from scratch for this page. Each glyph is 7 rows;
# bit 4 is the leftmost column, bit 0 the rightmost.
GLYPHS = {
    "A": (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "B": (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    "C": (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    "D": (0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E),
    "E": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    "F": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    "G": (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    "H": (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "I": (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "J": (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    "K": (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    "L": (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    "M": (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    "N": (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    "O": (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "P": (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    "Q": (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    "R": (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    "S": (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    "T": (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    "U": (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "V": (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    "W": (0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    "X": (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    "Y": (0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    "Z": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    "0": (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    "1": (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "2": (0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F),
    "3": (0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E),
    "4": (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    "5": (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    "6": (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    "7": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    "8": (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    "9": (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    " ": (0, 0, 0, 0, 0, 0, 0),
    ".": (0, 0, 0, 0, 0, 0x0C, 0x0C),
    ",": (0, 0, 0, 0, 0x0C, 0x04, 0x08),
    ":": (0, 0x0C, 0x0C, 0, 0x0C, 0x0C, 0),
    ";": (0, 0x0C, 0x0C, 0, 0x0C, 0x04, 0x08),
    "'": (0x04, 0x04, 0x08, 0, 0, 0, 0),
    "!": (0x04, 0x04, 0x04, 0x04, 0x04, 0, 0x04),
    "?": (0x0E, 0x11, 0x01, 0x02, 0x04, 0, 0x04),
    "-": (0, 0, 0, 0x0E, 0, 0, 0),
    "$": (0x04, 0x0F, 0x14, 0x0E, 0x05, 0x1E, 0x04),
    "%": (0x19, 0x19, 0x02, 0x04, 0x08, 0x13, 0x13),
    "/": (0x01, 0x01, 0x02, 0x04, 0x08, 0x10, 0x10),
    "(": (0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
    ")": (0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
    "&": (0x0C, 0x12, 0x14, 0x08, 0x15, 0x12, 0x0D),
    "+": (0, 0x04, 0x04, 0x0E, 0x04, 0x04, 0),
    "=": (0, 0, 0x1F, 0, 0x1F, 0, 0),
    "*": (0, 0x04, 0x15, 0x0E, 0x15, 0x04, 0),
    '"': (0x0A, 0x0A, 0x0A, 0, 0, 0, 0),
    "#": (0x0A, 0x0A, 0x1F, 0x0A, 0x1F, 0x0A, 0x0A),
    "@": (0x0E, 0x11, 0x17, 0x15, 0x16, 0x10, 0x0E),
    "_": (0, 0, 0, 0, 0, 0, 0x1F),
}


def text_width(s, sc):
    s = s.upper()
    return len(s) * 6 * sc - sc if s else 0


def draw_text(x, y, s, sc, c):
    s = s.upper()
    cx = x
    for ch in s:
        g = GLYPHS.get(ch, GLYPHS["?"])
        for row in range(7):
            bits = g[row]
            for col in range(5):
                if bits & (1 << (4 - col)):
                    fill(cx + col * sc, y + row * sc, sc, sc, c)
        cx += 6 * sc
    return cx


def draw_centered(x, y, w, s, sc, c):
    tw = text_width(s, sc)
    draw_text(x + (w - tw) // 2, y, s, sc, c)


def wrap_lines(text, max_w, sc):
    words = text.upper().split(" ")
    lines = []
    cur = ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if text_width(trial, sc) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def paragraph(x, y, text, sc, c, max_w, lh):
    for ln in wrap_lines(text, max_w, sc):
        draw_text(x, y, ln, sc, c)
        y += lh
    return y


def chunk(typ, data):
    return (struct.pack(">I", len(data)) + typ + data +
            struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF))


def png_bytes():
    raw = bytearray()
    for yy in range(H):
        raw.append(0)
        raw += canvas[yy * W * 3:(yy + 1) * W * 3]
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) +
            chunk(b"IDAT", zlib.compress(bytes(raw), 9)) +
            chunk(b"IEND", b""))


def draw_market_icons():
    # An oil drop on the left of the markets band, a coin on the right.
    blob(52, 980, 9, ORANGE)
    fill(49, 966, 6, 8, ORANGE)
    blob(972, 978, 10, SUN)
    draw_text(968, 972, "$", 2, NAVY)


def draw_lead_image():
    # A Saudi military base in the desert after a strike: hazy sky, low
    # sun, sand, barracks, a watchtower, smoke and fire.
    border(28, 144, 452, 288, INK, 2)
    fill(30, 146, 448, 150, SKY)
    blob(408, 190, 24, SUN)
    # Distant city skyline on the horizon, behind the smoke.
    for bx, bh in ((36, 22), (74, 30), (118, 18), (150, 26), (196, 20),
                   (240, 32), (288, 24), (330, 28), (380, 18), (420, 26)):
        fill(30 + bx, 296 - bh, 26, bh, (150, 128, 96))
    # Low sun with short rays.
    for rx, ry, rw, rh in ((408, 152, 3, 10), (408, 218, 3, 10),
                           (370, 190, 10, 3), (436, 190, 10, 3),
                           (380, 162, 8, 3), (428, 162, 8, 3),
                           (380, 210, 8, 3), (428, 210, 8, 3)):
        fill(rx, ry, rw, rh, SUN)
    # Birds over the desert, far from the smoke.
    for bx, by in ((250, 170), (272, 160), (292, 172), (330, 158), (352, 170)):
        fill(bx, by, 7, 2, DARK)
        fill(bx + 7, by - 2, 7, 2, DARK)
    # A second flock, higher up.
    for bx, by in ((420, 158), (442, 150), (462, 160)):
        fill(bx, by, 6, 2, DARK)
        fill(bx + 6, by - 2, 6, 2, DARK)
    # A helicopter circling above the base.
    fill(300, 210, 26, 10, DARK)
    fill(326, 213, 16, 4, DARK)
    fill(296, 208, 6, 6, DARK)
    fill(288, 206, 40, 2, DARK)
    fill(306, 222, 4, 6, DARK)
    # Smoke rising over the base.
    blob(140, 196, 18, GRAY_D)
    blob(168, 176, 22, SMOKE)
    blob(196, 196, 16, GRAY_D)
    blob(152, 224, 15, GRAY_L)
    # Fire at the foot of the smoke.
    blob(150, 252, 14, ORANGE)
    blob(172, 258, 12, FIRE)
    blob(188, 248, 10, ORANGE)
    # Sand.
    fill(30, 296, 448, 134, SAND)
    # Dunes rolling across the sand.
    blob(120, 330, 40, (196, 164, 110))
    blob(330, 350, 52, (196, 164, 110))
    blob(430, 320, 34, (202, 170, 116))
    # A track across the sand to the gate.
    for tx in range(40, 460, 24):
        fill(tx, 408, 12, 3, (170, 140, 96))
    for tx in range(52, 460, 24):
        fill(tx, 418, 12, 2, (170, 140, 96))
    # Barracks and stores.
    fill(52, 332, 130, 62, BLDG)
    fill(52, 332, 130, 6, DARK)
    fill(206, 322, 96, 72, BLDG2)
    fill(206, 322, 96, 6, DARK)
    fill(326, 342, 120, 52, BLDG)
    fill(326, 342, 120, 6, DARK)
    # Windows.
    for wx in (66, 92, 118, 144):
        fill(wx, 352, 12, 14, WHITE)
    for wx in (220, 250, 278):
        fill(wx, 344, 12, 14, WHITE)
    for wx in (340, 372, 404):
        fill(wx, 358, 12, 12, WHITE)
    # Watchtower on the right.
    fill(452, 268, 18, 128, TOWER)
    fill(440, 252, 42, 18, TOWER)
    fill(446, 256, 30, 10, DARK)
    # Fence posts along the front.
    for fx in range(40, 470, 36):
        fill(fx, 404, 4, 24, DARK)
    rule(30, 404, 448, DARK, 2)
    # Missile trail in the sky, top right.
    for i, (tx, ty) in enumerate(((300, 168), (318, 180), (336, 192),
                                  (354, 204), (372, 216))):
        blob(tx, ty, 5 - i // 2, WHITE)
    # A DEVELOPING flag on the lead picture, painted last so it sits on top.
    fill(36, 152, 130, 20, RED)
    draw_text(42, 156, "DEVELOPING", 2, WHITE)


def column_story(x, ky, hy, by, kicker, head, body):
    draw_text(x, ky, kicker, 2, RED)
    paragraph(x, hy, head, 3, INK, 304, 26)
    paragraph(x, by, body, 2, INK, 304, 17)


def main():
    fill(0, 0, W, H, PAPER)
    border(8, 8, W - 16, H - 16, INK, 2)
    border(16, 16, W - 32, H - 32, INK, 1)

    # Masthead.
    draw_centered(0, 24, W, "THE DAILY GLOBE", 9, INK)
    rule(28, 100, W - 56, INK, 2)
    draw_text(28, 110, "FRIDAY, 4 DECEMBER 2026", 2, INK)
    tag = "ONE PAGE, ALL THE NEWS"
    draw_text(W - 28 - text_width(tag, 2), 110, tag, 2, INK)
    rule(28, 132, W - 56, INK, 2)

    # Lead image + caption.
    draw_lead_image()
    paragraph(28, 442, "SMOKE RISES OVER A SAUDI MILITARY BASE "
              "AFTER A HOUTHI STRIKE.", 2, INK, 452, 18)

    # Lead story, right column.
    draw_text(496, 144, "SAUDI ARABIA", 2, RED)
    paragraph(496, 166, "HOUTHI STRIKE KILLS SYRIA'S NAVY CHIEF",
              4, INK, 500, 34)
    paragraph(496, 242, "A HOUTHI STRIKE ON A SAUDI MILITARY BASE "
              "KILLED SYRIA'S NAVY COMMANDER AND THREE SYRIAN "
              "OFFICERS, SAUDI AND SYRIAN OFFICIALS SAID, IN AN "
              "ATTACK REPORTED BY THE ASSOCIATED PRESS.", 2, INK,
              500, 18)
    draw_text(496, 344, "NAVY COMMANDER AMONG FOUR DEAD", 2, RED)
    border(496, 372, 500, 106, INK, 2)
    draw_centered(496, 392, 500, "FOUR KILLED IN", 3, INK)
    draw_centered(496, 424, 500, "THE BASE STRIKE", 3, INK)

    rule(28, 490, 968, INK, 2)

    # Stories, row 1.
    column_story(28, 502, 524, 582, "VENEZUELA",
                 "GONZALEZ RETURNS HOME",
                 "EXILED LEADER EDMUNDO GONZALEZ RETURNS HOME AFTER "
                 "TWO YEARS IN SPAIN, GREETED BY CROWDS AND NOBEL "
                 "LAUREATE MACHADO AFTER MADURO'S REMOVAL.")
    column_story(360, 502, 524, 582, "EUROPE",
                 "KREMLIN READS OUT FAKE CALL",
                 "THE KREMLIN READS OUT A BOGUS TRANSCRIPT OF A "
                 "PURPORTED CALL BETWEEN BRITAIN'S ANDY BURNHAM AND "
                 "FRANCE'S EMMANUEL MACRON. LONDON AND PARIS DENOUNCE "
                 "IT AS FAKE.")
    column_story(692, 502, 524, 582, "BERLIN",
                 "GERMANY SUMMONS ENVOY",
                 "GERMANY SUMMONS RUSSIA'S AMBASSADOR AFTER A DRONE "
                 "STRIKE DAMAGED ITS KYIV EMBASSY AND PLEDGES MORE "
                 "IRIS-T AIR-DEFENCE MISSILES TO UKRAINE.")

    rule(28, 710, 968, INK, 2)

    # Stories, row 2.
    column_story(28, 722, 744, 802, "TECH",
                 "NVIDIA CHIEF FACES SENATE",
                 "JENSEN HUANG TESTIFIES AT A SENATE HEARING ON "
                 "ALLEGED CHIP SMUGGLING TO CHINA. TECH FIRMS URGE "
                 "ENCRYPTION UPGRADES.")
    column_story(360, 722, 744, 802, "GAZA",
                 "500 TROOPS EYED FOR GAZA",
                 "ABOUT 500 TROOPS COULD DEPLOY TO GAZA WITHIN TWO "
                 "MONTHS AS PART OF A STABILIZATION FORCE, AL "
                 "JAZEERA REPORTS.")
    column_story(692, 722, 744, 802, "SAROV",
                 "FIVE KILLED AT NUCLEAR SITE",
                 "FIVE STAFF ARE KILLED IN A FIRE AT THE FEDERAL "
                 "NUCLEAR CENTER IN SAROV. OFFICIALS SAY RADIATION "
                 "IS NORMAL.")

    rule(28, 896, 968, INK, 2)

    # Also today strip.
    paragraph(28, 904, "ALSO TODAY: EU AGREES 30,000-RELOCATION "
              "SOLIDARITY POOL -- SERBIA'S RULING PARTY TO BOYCOTT "
              "THE 27 DECEMBER PRESIDENTIAL ELECTION -- TRUMP SIGNS "
              "A PERMITTING OVERHAUL, TOUTS KEYSTONE XL -- GAIA "
              "TELESCOPE MAPS THE MILKY WAY.",
              2, INK, 968, 16)

    # Markets band.
    fill(28, 958, 968, 40, NAVY)
    draw_market_icons()
    draw_centered(28, 971, 968,
                  "MARKETS: BRENT $92.94 (-2.5%) - WTI $84.36 (-3%) "
                  "- BITCOIN AT TWO-YEAR LOW", 2, WHITE)

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out, "entry.png")
    with open(path, "wb") as f:
        f.write(png_bytes())
    os.chmod(path, 0o644)


main()
