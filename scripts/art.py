import math as m
from functools import lru_cache
from io import BytesIO

from PIL import Image, ImageColor, ImageDraw

TAU = m.tau
W = 480
H = 160
INK = "0c1020"
TEAL = "5ce6d5"
HI = "fff4cb"
GOLD = "f6b559"
COPPER = "a24f32"
NIGHT = "121527"


@lru_cache(None)
def rgb(c):
    return ImageColor.getrgb("#" + c) if type(c) == str else c


def mix(a, b, t):
    t = min(1, max(0, t))
    return tuple(round(i + t * (j - i)) for i, j in zip(rgb(a), rgb(b)))


def use(im):
    global img, draw
    img = im
    draw = ImageDraw.Draw(im)


def dot(x, y, c):
    draw.point((round(x), round(y)), rgb(c))


def box(x, y, w, h, c):
    if w > 0 and h > 0:
        draw.rectangle((round(x), round(y), round(x + w - 1), round(y + h - 1)), rgb(c))


def line(x, y, u, v, c, w=1):
    draw.line((round(x), round(y), round(u), round(v)), rgb(c), w)


def chain(c, *args, w=1):
    draw.line([round(n) for n in args], fill=rgb(c), width=w, joint="curve")


def poly(c, *args):
    draw.polygon([round(n) for n in args], fill=rgb(c))


def oval(x, y, r, s, c, edge=False):
    b = (round(x - r), round(y - s), round(x + r), round(y + s))
    draw.ellipse(b, outline=rgb(c)) if edge else draw.ellipse(b, fill=rgb(c))


def disc(x, y, r, c, edge=False):
    oval(x, y, r, r, c, edge)


def glow(x, y, r, c, amt=1):
    px = img.load()
    w, h = img.size
    for j in range(max(0, round(y - r)), min(h, round(y + r + 1))):
        for i in range(max(0, round(x - r)), min(w, round(x + r + 1))):
            f = ((x - i) ** 2 + (y - j) ** 2) / r**2
            if f < 1:
                px[i, j] = mix(px[i, j], c, amt * (1 - f**0.5) ** 2)


def spark(x, y, r, c):
    if r > 1:
        line(x - r + 1, y, x + r - 1, y, c)
        line(x, y - r, x, y + r, c)
        if r > 3:
            box(x - 1, y - 1, 3, 3, c)
    dot(x, y, HI)


def gear(x, y, r, a=0, n=10, mid="c2793e", lite="f9ca72", dark="633d37", inner=NIGHT):
    for size, color in [(r + 1, INK), (r, mid)]:
        pts = []
        for i in range(n):
            for off, d in ((0, 0.81), (0.09, 1), (0.53, 1), (0.61, 0.81)):
                t = (i + off) / n * TAU + a
                pts.extend([x + size * d * m.cos(t), y + size * d * m.sin(t)])
        poly(color, *pts)
    disc(x, y, r * 0.77, lite)
    disc(x, y, r * 0.67, dark)
    disc(x, y, r * 0.56, inner)
    for i in range(6):
        t = i / 6 * TAU + a
        line(
            x,
            y,
            x + 0.61 * r * m.cos(t),
            y + 0.61 * r * m.sin(t),
            mid,
            2 if r > 10 else 1,
        )
    disc(x, y, max(1, r * 0.29), dark)
    disc(x, y, max(1, r * 0.21), lite)
    dot(x, y, mid)


def crystal(x, y, s, angle=0, style=0):
    ink, lo, md, hi, bri = [
        ("102137", "11607b", "1badbc", "60f7e7", "e0fff0"),
        ("39223c", "983947", "e97335", "ffbf54", "fff6b4"),
        ("231933", "5f3d90", "9065c6", "e09df5", "fff0ff"),
    ][style]

    def p(*coords):
        out = []
        for a, b in zip(coords[::2], coords[1::2]):
            out.extend(
                [
                    x + s * (a * m.cos(angle) - b * m.sin(angle)),
                    y + s * (a * m.sin(angle) + b * m.cos(angle)),
                ]
            )
        return out

    poly(ink, *p(-0.16, 0, -0.24, -0.68, 0, -1.07, 0.21, -0.71, 0.2, 0))
    poly(md, *p(-0.12, 0, -0.19, -0.68, 0, -1, 0.18, -0.7, 0.13, 0))
    poly(lo, *p(-0.12, 0, -0.04, -0.57, 0.18, -0.7, 0.13, 0))
    poly(hi, *p(-0.19, -0.68, 0, -1, -0.04, -0.57))
    poly(bri, *p(0, -1, 0.18, -0.7, -0.04, -0.57))
    chain(hi, *p(-0.16, -0.11, -0.19, -0.68, 0, -1))


def encode(frames, speed):
    sheet = Image.new("RGB", (frames[0].width, frames[0].height * 6))
    for j in range(6):
        sheet.paste(frames[len(frames) * j // 6], (0, j * frames[0].height))
    pal = sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    ims = [
        frame.quantize(palette=pal, dither=Image.Dither.NONE).resize(
            (2 * frame.width, 2 * frame.height), Image.Resampling.NEAREST
        )
        for frame in frames
    ]
    stream = BytesIO()
    ims[0].save(
        stream,
        format="GIF",
        save_all=True,
        append_images=ims[1:],
        duration=speed,
        disposal=1,
        loop=0,
        optimize=True,
    )
    return stream.getvalue()
