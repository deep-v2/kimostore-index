#!/usr/bin/env python3
"""Draws the Store icons that don't have an official file yet, in the same style as youtube.png / netflix.png:
512x512 rounded square in the brand colour, the mark centred. Hand-drawn shapes (no logo files downloaded).

Usage: python tools/make-icons.py [id ...]     (no ids = radio-garden and puzzle-box)
Needs Pillow; uses fonts from C:/Windows/Fonts (or /usr/share/fonts on Linux).
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageChops

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
N, S = 512, 4                    # final size, supersampling
Z = N * S
RADIUS = 46                      # corner radius, like the YouTube/Netflix icons


def font(names, size):
    for d in ('C:/Windows/Fonts', '/usr/share/fonts/truetype/msttcorefonts', '/usr/share/fonts/truetype/dejavu'):
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size * S)
    return ImageFont.load_default()


def hexc(h, a=255):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (a,)


def base(top, bottom):
    """Rounded square with a soft vertical gradient (lighter at the top, like the uploaded icons)."""
    g = Image.new('RGBA', (1, Z))
    t, b = hexc(top), hexc(bottom)
    for y in range(Z):
        k = y / (Z - 1)
        g.putpixel((0, y), tuple(round(t[i] + (b[i] - t[i]) * k) for i in range(4)))
    g = g.resize((Z, Z))
    m = Image.new('L', (Z, Z), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, Z - 1, Z - 1), RADIUS * S, fill=255)
    im = Image.new('RGBA', (Z, Z), (0, 0, 0, 0))
    im.paste(g, (0, 0), m)
    return im


def P(*pts):
    return [(x * S, y * S) for x, y in pts]


def text_c(d, xy, txt, f, fill):
    d.text((xy[0] * S, xy[1] * S), txt, font=f, fill=fill, anchor='mm')


def finish(im, name):
    im = im.resize((N, N), Image.LANCZOS)
    im.save(os.path.join(ROOT, name + '.png'))
    print('wrote', name + '.png')


def spotify():
    im = base('#232323', '#121212')
    d = ImageDraw.Draw(im)
    c, r = 256, 158
    d.ellipse(P((c - r, c - r), (c + r, c + r)), fill=hexc('#1ED760'))
    # three bars: arcs of big circles, thinner and shorter towards the bottom
    for cy, rad, w, a0, a1 in ((424, 232, 32, 242, 298), (454, 196, 26, 243, 297), (480, 160, 21, 245, 295)):
        d.arc(P((c - rad, cy - rad), (c + rad, cy + rad)), a0, a1, fill=hexc('#121212'), width=w * S)
        mid = rad - w / 2        # PIL draws the stroke inwards from the ellipse edge
        for ang in (a0, a1):     # round caps
            x, y = c + mid * math.cos(math.radians(ang)), cy + mid * math.sin(math.radians(ang))
            d.ellipse(P((x - w / 2, y - w / 2), (x + w / 2, y + w / 2)), fill=hexc('#121212'))
    finish(im, 'spotify')


def twitch():
    im = base('#a06bff', '#7c3aed')
    d = ImageDraw.Draw(im)
    W = hexc('#ffffff')
    # speech-bubble "glitch": chamfered top-left, stepped bottom-right, tail bottom-left
    d.polygon(P((166, 110), (370, 110), (370, 268), (296, 342), (246, 342), (204, 384), (204, 342), (142, 342), (142, 134)), fill=W)
    d.polygon(P((172, 136), (344, 136), (344, 256), (286, 314), (238, 314), (204, 348), (204, 314), (172, 314)), fill=hexc('#8b4dff'))
    d.rectangle(P((236, 178), (260, 254)), fill=W)
    d.rectangle(P((296, 178), (320, 254)), fill=W)
    finish(im, 'twitch')


def tubi():
    im = base('#7f1aff', '#5a00d6')
    d = ImageDraw.Draw(im)
    text_c(d, (256, 248), 'tubi', font(['ARLRDBD.TTF', 'ariblk.ttf', 'arialbd.ttf'], 168), hexc('#fff200'))
    finish(im, 'tubi')


def prime_video():
    im = base('#1a2b3c', '#0b151f')
    d = ImageDraw.Draw(im)
    text_c(d, (256, 200), 'prime', font(['arialbd.ttf', 'segoeuib.ttf'], 118), hexc('#ffffff'))
    text_c(d, (256, 352), 'video', font(['arial.ttf', 'segoeui.ttf'], 84), hexc('#ffffff'))
    blue = hexc('#00a8e1')
    # the smile under "prime", ending in an arrow head
    d.arc(P((120, 150), (392, 292)), 28, 152, fill=blue, width=15 * S)
    d.polygon(P((368, 254), (404, 240), (392, 278)), fill=blue)
    finish(im, 'prime-video')


def crunchyroll():
    im = base('#ff8a33', '#f26a10')
    d = ImageDraw.Draw(im)
    W, O = hexc('#ffffff'), hexc('#f47521')
    # white disc, an orange "bite" towards the top-right, a white dot inside the bite
    d.ellipse(P((106, 106), (406, 406)), fill=W)
    d.ellipse(P((206, 128), (392, 314)), fill=O)
    d.ellipse(P((262, 170), (346, 254)), fill=W)
    finish(im, 'crunchyroll')


def pluto_tv():
    im = base('#1c1c1c', '#050505')
    d = ImageDraw.Draw(im)
    Y = hexc('#fff200')
    text_c(d, (256, 218), 'pluto', font(['arialbd.ttf', 'segoeuib.ttf'], 132), Y)
    d.rounded_rectangle(P((196, 292), (316, 372)), 16 * S, fill=Y)
    text_c(d, (256, 330), 'tv', font(['arialbd.ttf', 'segoeuib.ttf'], 74), hexc('#111111'))
    finish(im, 'pluto-tv')


def radio_garden():
    im = base('#1f1f1f', '#0c0c0c')
    d = ImageDraw.Draw(im)
    G = hexc('#3ddc84')
    c, r = 256, 150
    d.ellipse(P((c - r, c - r), (c + r, c + r)), outline=G, width=14 * S)
    d.ellipse(P((c - 62, c - r), (c + 62, c + r)), outline=G, width=10 * S)
    for y, half in ((c - 72, 132), (c, r), (c + 72, 132)):
        d.line(P((c - half, y), (c + half, y)), fill=G, width=10 * S)
    for k, (x, y) in enumerate(((180, 196), (318, 222), (232, 318), (334, 300), (204, 262))):   # stations
        rr = 15 if k == 1 else 11
        d.ellipse(P((x - rr, y - rr), (x + rr, y + rr)), fill=hexc('#ffffff') if k == 1 else G)
    finish(im, 'radio-garden')


def puzzle_box():
    im = base('#5b6169', '#1d2024')
    d = ImageDraw.Draw(im)
    tile = Image.new('RGBA', (88 * S, 88 * S))
    g = ImageDraw.Draw(tile)
    for y in range(88 * S):
        k = y / (88 * S)
        v = 245 - int(60 * k) if k < .5 else 160 + int(40 * (k - .5))
        g.line([(0, y), (88 * S, y)], fill=(v, v + 3, v + 7, 255))
    tm = Image.new('L', tile.size, 0)
    ImageDraw.Draw(tm).rounded_rectangle((0, 0, 88 * S - 1, 88 * S - 1), 14 * S, fill=255)
    f = font(['trebucbd.ttf', 'arialbd.ttf'], 46)
    n = 0
    for row in range(4):
        for col in range(4):
            if (row, col) == (3, 3):
                continue
            n += 1
            x, y = 64 + col * 98, 64 + row * 98
            im.paste(tile, (x * S, y * S), tm)
            text_c(d, (x + 44, y + 46), str(n), f, hexc('#15171a'))
    finish(im, 'puzzle-box')


ALL = {'spotify': spotify, 'twitch': twitch, 'tubi': tubi, 'prime-video': prime_video, 'crunchyroll': crunchyroll,
       'pluto-tv': pluto_tv, 'radio-garden': radio_garden, 'puzzle-box': puzzle_box}
# Spotify, Twitch, Tubi, Prime Video, Crunchyroll and Pluto TV come from their official logos (compose-icons.py);
# by default only the two icons with no official file are drawn here.
for k in (sys.argv[1:] or ["radio-garden", "puzzle-box"]):
    ALL[k]()
