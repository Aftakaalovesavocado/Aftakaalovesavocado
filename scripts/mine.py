"""Render the 20-column mine from a validated, Sunday-aligned calendar."""

import math as m
import random

import art
from art import (
    GOLD,
    HI,
    INK,
    TAU,
    TEAL,
    W,
    box,
    chain,
    crystal,
    disc,
    dot,
    encode,
    gear,
    glow,
    line,
    mix,
    poly,
    rgb,
    spark,
    use,
)
from PIL import Image

X = 17
Y = 10
CELL = 10
STEEL = "34405a"
EDGE = "080e1b"
RUST = "864133"
METAL = "f69a27"
YEL = "ffc537"


def ease(i, a, b):
    z = max(0, min(1, (i - a) / (b - a)))
    return z * z * (3 - 2 * z)


def bolt(x, y):
    disc(x, y, 2, INK)
    disc(x, y, 1, "a69078")
    dot(x, y - 1, HI)


def cavern():
    use(Image.new("RGB", (W, 90), rgb("0a1221")))
    rr = random.Random(248)
    r = rr.randint
    pick = rr.choice
    glow(335, 50, 140, "29627b", 0.73)
    for x in range(0, 480, 4):
        y = r(2, 17)
        box(x, 0, 4, y, pick(["111d2f", "1f2941", "162438"]))
        box(x, y, 2, 3, "0a1221")
    for x in range(208, 480, 18):
        t = r(1, 25)
        w = r(2, 7)
        poly("0a1220", x - w, 0, x, t, x + w, 0)
        line(x, t, x + w, 0, "263249")
    for x in range(240, 465, 27):
        box(x, 54, 6, 23, "0b1526")
        line(x, 54, x + 24, 74, "0b1526", 3)
        line(x + 24, 54, x, 74, "0c1627", 2)
        box(x, 50, 27, 3, "132335")
        box(x, 50, 27, 1, "6c4443")
        box(x, 43, 1, 8, "091220")
        box(x, 44, 27, 1, "091220")
    for i in range(6):
        x = 235 + i * 33
        for j in range(34):
            dot(x + j, 7 + 6 * m.sin(m.pi * j / 33), EDGE)
        if i % 2 == 1:
            line(x + 16, 13, x + 16, 22, EDGE)
            box(x + 14, 22, 5, 4, "ec752c")
            box(x + 15, 22, 3, 3, "ffe55e")
            box(x + 13, 20, 7, 2, "412838")
            glow(x + 16, 23, 17, "ff963d", 0.67)
            dot(x + 16, 23, HI)
    for i in range(130):
        x = r(212, 472)
        y = r(65, 80)
        s = r(1, 8)
        poly(
            pick(["0a1120", "0b1929", "163147"]),
            x - s,
            y + 1,
            x - 1,
            y - s,
            x + s,
            y + 1,
        )
    box(0, 76, 480, 14, "0d1422")
    box(208, 76, 272, 2, "91604b")
    box(217, 77, 266, 1, "ea9645")
    box(209, 79, 270, 1, "462c33")
    for i in range(180):
        x = r(0, 479)
        y = r(81, 89)
        box(x, y, r(1, 6), 1, pick(["1a2536", "40303c", "233043", "323244"]))
    for x, y, h in [
        (3, 78, 17),
        (10, 83, 9),
        (228, 81, 10),
        (243, 88, 7),
        (401, 87, 8),
        (468, 84, 21),
        (478, 86, 15),
    ]:
        for k in range(4):
            crystal(x, y, r(5, h), rr.uniform(-0.9, 0.9))
        glow(x, y - h * 0.48, h, "23eada", 0.3)
    # Recessed wall with a gemstone shard only on days with contributions
    for (x, y), (_, lev, n) in zip(positions, DAYS):
        box(x - 5, y - 5, 10, 10, "070f1c")
        box(x - 4, y - 4, 9, 9, "152337")
        box(x - 4, y - 4, 8, 8, "203147")
        box(x - 4, y - 4, 8, 1, "2a3b53")
        box(x - 4, y - 3, 1, 7, "26394c")
        dot(x + 3, y + 3, "2d4050")
        dot(x + 3, y - 3, "19293d")
        if lev:
            c = ["", "227885", "219f9b", "32d3b2", "89ffe0"][lev]
            d = ["", "32afae", "48dcc3", "80ffca", "edffe0"][lev]
            box(x - 4, y - 4, 9, 9, "0b2c3c")
            box(x - 4, y - 4, 8, 8, c)
            poly(d, x - 4, y - 4, x + 3, y - 4, x, y - 1, x - 3, y + 1)
            poly(
                mix(c, INK, 0.34),
                x + 4,
                y - 3,
                x + 4,
                y + 4,
                x - 3,
                y + 4,
                x + 2,
                y + 1,
            )
            line(x - 4, y - 4, x - 4, y + 2, d)
            dot(x - 2, y - 3, HI)
            if lev >= 3:
                glow(x, y, 12, TEAL, 0.34)
                spark(x, y, 2, HI)
    if not choices:
        crystal(*TARGET, 11)
    for x in (12, 220, 455):
        box(x - 1, 1, 3, 4, RUST)
        dot(x, 2, GOLD)
    # Furnace body and elevated hopper
    box(427, 11, 47, 63, EDGE)
    box(429, 12, 42, 60, "382537")
    box(432, 23, 29, 46, "7c3e32")
    for y in range(13, 72, 5):
        for x in range(429 + (y % 2) * 5, 463, 10):
            box(x, y, 9, 4, pick(["5f3031", "3a2430", "683339", "492334"]))
    for x, h in [(438, 2), (453, 0), (475, 6)]:
        box(x - 4, h, 8, 27, "311f2c")
        box(x - 3, h, 2, 27, "a05743")
        box(x - 3, h, 1, 26, "e1934b")
        box(x, h, 2, 27, "6f3433")
        for y in range(h, 27, 7):
            box(x - 5, y, 10, 2, "5c3032")
            box(x - 5, y, 6, 1, "e48c40")
    for x in (423, 459, 465):
        box(x, 32, 5, 43, "6e3032")
        box(x + 1, 32, 2, 43, "e27c32")
        box(x + 2, 32, 1, 43, "fbb25b")
        for j in range(34, 72, 7):
            box(x - 1, j, 7, 2, "41232a")
            box(x, j, 3, 1, "ae5132")
    for c, k in [(EDGE, 8), ("824632", 5), ("c37642", 3), ("e99c56", 1)]:
        chain(c, 445, 23, 428, 23, 420, 30, 420, 48, w=k)
    box(418, 36, 49, 5, INK)
    box(418, 37, 49, 1, "d07737")
    box(423, 71, 43, 6, "241c2d")
    box(423, 71, 43, 1, "c96931")
    poly(INK, 404, 50, 426, 50, 436, 68, 412, 68)
    poly("a85a3b", 405, 52, 427, 52, 433, 66, 414, 66)
    box(404, 50, 25, 2, "ffb94c")
    box(406, 54, 21, 2, "422532")
    return art.img


def forge(a, power):
    gear(462, 27, 12, a * 0.5, 12, "a45e39", "f4ad57", "563338")
    gear(441, 28, 8, -a * 0.75, 8)
    disc(445, 55, 16, "201827")
    disc(445, 55, 15, "bd6c3c")
    disc(445, 55, 14, "5c2a30")
    disc(445, 55, 12, "130f1b")
    for j in range(10):
        dot(445 + 14 * m.cos(j * TAU / 10), 55 + 14 * m.sin(j * TAU / 10), "fac066")
    for i in range(-10, 11):
        h = round(
            (10 + m.sin(a * 8 + i) * 2 + 2 * m.cos(a * 9 - i * 2) + 6 * power)
            * (1 - (abs(i) / 12) ** 2)
        )
        x = 445 + i
        box(x, 63 - h, 1, h, "ce4130")
        box(x, 63 - h * 0.7, 1, int(0.7 * h) + 1, "ff8d25")
        box(x, 63 - h * 0.4, 1, int(h * 0.4) + 1, "ffd66e")
    for x in range(437, 455, 4):
        box(x, 56, 1, 9, "30172b")
    glow(445, 56, 22, "ff7320", 0.38 + power * 0.46)
    for x in (430, 449, 467):
        box(x - 1, 12, 5, 7, "1b1629")
        box(x, 13, 3, 5, mix("6a3a36", TEAL, power))
        glow(x + 1, 15, 10, "2cffe8", 0.66 * power)
    glow(442, 28, 15, TEAL, power * 0.66)
    disc(441, 28, 2, mix("642d33", HI, power))
    for j in range(15):
        x = 445 + round(20 * m.sin(j * 31 + a * 2))
        y = (j * 17 - round(a * 12)) % 54 + 12
        if power > 0.15:
            dot(x, y, GOLD if j % 2 else TEAL)


def truck(x, loaded, t):
    # The bed rolls towards a receiving hopper on the right
    box(x - 22, 61, 45, 7, INK)
    box(x - 21, 62, 44, 2, "aa532c")
    box(x - 20, 64, 40, 2, "364257")
    box(x + 7, 49, 14, 14, INK)
    box(x + 9, 48, 10, 13, METAL)
    box(x + 10, 50, 8, 6, "154258")
    box(x + 11, 51, 6, 2, "5cd4d6")
    box(x + 14, 50, 1, 6, INK)
    box(x + 7, 47, 14, 2, YEL)
    box(x + 13, 58, 11, 5, "b04b27")
    box(x + 14, 58, 10, 3, YEL)
    box(x + 22, 59, 2, 2, HI)
    line(x + 5, 44, x + 5, 58, "261b2d", 2)
    box(x + 4, 44, 3, 1, "b5775b")
    box(x + 10, 45, 3, 2, "fe8230")
    for j in [-15, -3, 15]:
        disc(x + j, 70, 6, EDGE)
        disc(x + j, 70, 4, "24304a")
        disc(x + j, 70, 3, INK)
        disc(x + j, 70, 2, "e89f42")
        dot(x + j, 70, "5c3427")
        dot(x + j + 4 * m.sin(x), 70 + 4 * m.cos(x), "888781")
    if loaded:
        for k in range(9):
            u = x - 18 + (k * 7 % 23)
            v = 51 - round(4 * m.sin(k * 14))
            crystal(u, v, 6 + (k % 3), m.sin(k) * 0.45)
    poly(EDGE, x - 26, 47, x + 7, 47, x + 4, 61, x - 19, 61)
    poly(METAL, x - 24, 49, x + 6, 49, x + 3, 59, x - 19, 59)
    line(x - 26, 47, x + 7, 47, YEL, 2)
    line(x - 19, 59, x + 3, 59, "9c4027", 2)
    for k in range(-20, 5, 5):
        line(x + k, 50, x + k + 2, 57, "aa4e21", 2)
        line(x + k + 1, 50, x + k + 3, 57, "ffe065")
    if t:
        box(x - 18, 48, 20, 2, TEAL)
        glow(x - 8, 47, 13, "37fff0", t * 0.35)


def excavator(a, i):
    # Slew the deck. The boom and dipper follow the moving load in projection.
    for u in (258, 302):
        disc(u, 70, 6, EDGE)
        disc(u, 70, 5, "4e5060")
    box(258, 64, 45, 13, EDGE)
    box(258, 65, 45, 11, "3e3d50")
    box(256, 68, 50, 7, INK)
    for u in range(258, 304, 8):
        disc(u, 71, 3, "495164")
        disc(u, 71, 2, "1b2035")
        dot(u, 70, "aaa7a1")
    for u in range(256, 306, 4):
        box(u, 65, 3, 1, "ac8b68")
        box(u, 75, 2, 1, "7e6449")
    box(265, 59, 30, 6, "111524")
    box(266, 61, 29, 1, "855748")
    start = TARGET
    down = ease(i, 0, 10) - ease(i, 13, 25)
    turn = ease(i, 24, 36) - ease(i, 54, 69)
    drop = ease(i, 36, 41) - ease(i, 43, 49)
    d = m.cos(turn * m.pi)
    h = round(249 - 41 * down)
    k = round(33 + (start[1] - 39) * down)
    bx = round(280 + (h - 280) * d - 19 * turn)
    by = round(k - 11 * turn - 13 * m.sin(TAU * turn / 2) + 5 * drop)
    if down > 0.99:
        bx, by = start[0] + 3, start[1] - 8
    if turn > 0.98:
        bx = 329
        by = 23 + round(drop * 3)
    # Force a continuous, high swing between the digging and unloading sides
    if turn > 0:
        bx = round(249 + 80 * turn)
        by = round(33 - 10 * turn - 15 * m.sin(m.pi * turn) + drop * 3)
    ex = round(280 - 34 * d - 14 * down + 6 * turn)
    ey = round(10 + 20 * down + 4 * turn)
    pivot = round(280 - 13 * d)

    def side(z):
        return round(280 + z * (1 if turn < 0.5 else -1))

    def rect(z, j, w, h, c):
        box(min(side(z), side(z + w - 1)), j, w, h, c)

    rect(-29, 52, 61, 10, EDGE)
    rect(-28, 53, 59, 6, "b65a24")
    rect(-27, 52, 57, 5, METAL)
    rect(-23, 57, 52, 2, "f8b433")
    rect(5, 41, 24, 14, INK)
    rect(6, 43, 22, 12, METAL)
    rect(5, 42, 22, 2, YEL)
    rect(10, 46, 13, 6, "442d32")
    rect(21, 34, 3, 9, "302331")
    rect(20, 33, 4, 2, "b07e59")
    for j in range(10, 23, 3):
        rect(j, 46, 1, 6, "ba6029")
    rect(-13, 33, 20, 22, INK)
    rect(-12, 34, 18, 20, YEL)
    rect(-11, 35, 16, 15, "123047")
    rect(-10, 36, 13, 11, "205470")
    rect(-10, 36, 13, 3, "70dedb")
    rect(-10, 39, 3, 6, "57afc6")
    rect(-4, 35, 2, 15, INK)
    rect(-10, 51, 14, 2, "b75126")
    rect(-15, 32, 23, 2, METAL)
    rect(-13, 31, 20, 1, HI)
    rect(0, 28, 4, 3, "ed6c27")
    rect(0, 28, 3, 1, "ffda51")
    for k in range(-25, -5, 5):
        line(side(k), 54, side(k + 3), 58, "322130", 2)
    if i % 9 < 5:
        glow(side(0), 29, 6, "ffa438", 0.8)
    midx = round((pivot + ex) * 0.5 - 5 * d)
    midy = round((51 + ey) * 0.5 - 6)
    for w, c in [(10, EDGE), (8, "ac4b22"), (6, METAL), (4, YEL)]:
        chain(c, pivot, 52, midx, midy, ex, ey, w=w)
    for w, c in [(7, EDGE), (5, "b3461e"), (4, METAL), (2, YEL)]:
        line(ex, ey, bx, by, c, w)
    line(pivot - 7 * d, 51, ex + 5 * d, ey + 3, "573b37", 3)
    line(pivot - 7 * d, 51, ex + 5 * d, ey + 3, "f8e2c0")
    line(pivot - 7 * d, 51, midx - 3 * d, midy + 7, "ac4a2a", 3)
    chain(
        "332032",
        pivot + 1,
        43,
        midx + 5 * d,
        midy - 4,
        ex + 2 * d,
        ey - 5,
        ex - 4 * d,
        ey - 4,
        bx - 4 * d,
        by - 2,
        w=2,
    )
    line(ex - 4 * d, ey - 2, bx - 4 * d, by - 2, "f2d28e")
    line(ex - 4 * d, ey - 2, (ex + bx) / 2 - 4 * d, (ey + by) / 2, "934325", 3)
    # Bucket
    sign = 1 if turn < 0.5 else -1

    def xy(u, v):
        return [bx + sign * u, by + v]

    poly(
        "101423",
        *xy(-5, -2),
        *xy(1, -2),
        *xy(4, 4),
        *xy(12, 7),
        *xy(7, 11),
        *xy(-4, 10),
        *xy(-7, 6),
    )
    poly(
        "664333",
        *xy(-4, 0),
        *xy(0, 0),
        *xy(2, 5),
        *xy(9, 7),
        *xy(4, 9),
        *xy(-4, 8),
        *xy(-6, 6),
    )
    chain("b78951", *xy(-4, 0), *xy(-5, 6), *xy(-3, 9), *xy(6, 9))
    line(*xy(-3, 3), *xy(-1, 7), "d18435")
    for pt in [(pivot, 52), (ex, ey), (bx, by)]:
        bolt(*pt)
    if 11 <= i < 37:
        crystal(bx + 4 * sign, by + 7, 10, -0.2)
        crystal(bx + 7 * sign, by + 7, 7, 0.6)
        glow(bx + 4 * sign, by + 2, 11, TEAL, 0.48)
    if 37 <= i <= 44:
        for j in range(7):
            t = ease(i - j * 0.5, 36, 41)
            crystal(
                round(325 + t * (j * 3 - 9)), round(30 + 20 * t), 8, 0.4 * m.sin(j + i)
            )
    if 9 <= i <= 18:
        for j in range(6):
            spark(start[0] + (i - 8) * m.cos(j), start[1] + (i - 8) * m.sin(j), 1, TEAL)


def render(rows):
    global DAYS, positions, choices, TARGET
    DAYS = rows
    positions = [
        (X + j // 7 * CELL + 4, Y + j % 7 * CELL + 4) for j in range(len(DAYS))
    ]
    choices = [
        positions[j]
        for j, (date_string, lev, n) in enumerate(DAYS)
        if lev and positions[j][1] >= 54 and positions[j][0] >= 187
    ]
    TARGET = choices[-1] if choices else (218, 73)

    base = cavern()
    frames = []
    for i in range(88):
        use(base.copy())
        a = i * TAU / 88
        power = ease(i, 61, 66) - ease(i, 78, 87)
        forge(a, power)
        x = 338 + round(47 * (ease(i, 45, 58) - ease(i, 69, 85)))
        truck(x, 39 <= i < 59, ease(i, 39, 43) - ease(i, 57, 61))
        excavator(a, i)
        if 57 <= i <= 66:
            for j in range(9):
                t = ease(i - 0.25 * j, 57, 64)
                sx = 368 + j * 2
                bx = round(sx + (417 - sx) * t)
                by = round(47 + 6 * t - 21 * m.sin(m.pi * t))
                crystal(bx, by, 7, m.sin(6 * t + j))
                glow(bx, by - 4, 7, TEAL, 0.33)
        for j, (x, y) in enumerate(positions):
            if DAYS[j][1] and (i + j * 9) % 44 < 5:
                spark(x - 2, y - 3, 3, HI)
        frames.append(art.img)
    return encode(frames, 90)
