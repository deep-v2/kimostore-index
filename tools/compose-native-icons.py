#!/usr/bin/env python3
"""Store icons for the native apps, from each project's own logo file:

  retroarch  github.com/libretro/RetroArch  media/invader_light.png
  ppsspp     github.com/hrydgard/ppsspp     icons/hicolor/512x512/apps/ppsspp.png
  dolphin    github.com/dolphin-emu/dolphin Data/Sys/Resources/dolphin_logo@2x.png

Usage: python tools/compose-native-icons.py <folder with ra_light.png, ppsspp.png, dolphin2x.png>
Same 512x512 rounded-square style as the other Store icons (see compose-icons.py).
"""
import os, sys
from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
N, S, RADIUS = 512, 2, 46


def hexc(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def base(top, bottom):
    Z = N * S
    t, b = hexc(top), hexc(bottom)
    g = Image.new('RGBA', (1, Z))
    for y in range(Z):
        k = y / (Z - 1)
        g.putpixel((0, y), tuple(round(t[i] + (b[i] - t[i]) * k) for i in range(3)) + (255,))
    g = g.resize((Z, Z))
    m = Image.new('L', (Z, Z), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, Z - 1, Z - 1), RADIUS * S, fill=255)
    im = Image.new('RGBA', (Z, Z), (0, 0, 0, 0))
    im.paste(g, (0, 0), m)
    return im


def place(bg, logo, box):
    logo = logo.crop(logo.getbbox())
    Z = N * S
    k = min(box[0] * Z / logo.width, box[1] * Z / logo.height)
    logo = logo.resize((round(logo.width * k), round(logo.height * k)), Image.LANCZOS)
    bg.alpha_composite(logo, ((Z - logo.width) // 2, (Z - logo.height) // 2))
    return bg


def save(im, name):
    im.resize((N, N), Image.LANCZOS).save(os.path.join(ROOT, name + '.png'))
    print('wrote', name + '.png')


src = sys.argv[1]
L = lambda n: Image.open(os.path.join(src, n + '.png')).convert('RGBA')
save(place(base('#40454d', '#15171a'), L('ra_light'), (.72, .5)), 'retroarch')
save(place(base('#25313d', '#0e141a'), L('ppsspp'), (.7, .7)), 'ppsspp')
save(place(base('#ffffff', '#d8e6f2'), L('dolphin2x'), (.76, .6)), 'dolphin')
