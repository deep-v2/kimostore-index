#!/usr/bin/env python3
"""Turns official logo files (PNG renders from Wikimedia Commons, see SOURCES) into Store icons in the same
style as youtube.png / netflix.png: 512x512 rounded square in the brand colour, the mark centred.

Usage: python tools/compose-icons.py <folder with spotify.png, twitch.png, ...>
"""
import os, sys
from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SOURCES = {   # Wikimedia Commons file pages (all marked public domain there)
    'spotify': 'File:Spotify_icon.svg', 'twitch': 'File:Twitch_Glitch_Logo_Purple.svg', 'tubi': 'File:Tubi_logo.svg',
    'prime-video': 'File:Prime_Video_logo_(2024).svg', 'crunchyroll': 'File:Crunchyroll_Logo.svg', 'pluto-tv': 'File:Pluto_TV_logo.svg'}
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


def solid(logo, colour):
    """Same shape, one colour (keeps the edges' transparency)."""
    c = Image.new('RGBA', logo.size, hexc(colour) + (255,))
    c.putalpha(logo.getchannel('A'))
    return c


def swap_twitch(logo, bubble, inside):
    """The purple glitch with a white inside -> white glitch with a purple inside (like Twitch's app icon)."""
    out = Image.new('RGBA', logo.size)
    bp, ip = hexc(bubble), hexc(inside)
    src, dst = logo.load(), out.load()
    for y in range(logo.size[1]):
        for x in range(logo.size[0]):
            r, g, b, a = src[x, y]
            w = max(0.0, min(1.0, (g - 70) / 185))   # green: 70 in Twitch purple, 255 in the white inside
            dst[x, y] = tuple(round(ip[i] * w + bp[i] * (1 - w)) for i in range(3)) + (a,)
    return out


def place(bg, logo, box):
    """Fit logo inside box (fraction of the icon), centred, onto bg."""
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

save(place(base('#232323', '#121212'), L('spotify'), (.66, .66)), 'spotify')
save(place(base('#9f5cff', '#7b2ff7'), swap_twitch(L('twitch'), '#ffffff', '#8c45ff'), (.52, .6)), 'twitch')
save(place(base('#8a2bff', '#6a00e8'), solid(L('tubi'), '#fff200'), (.68, .5)), 'tubi')
save(place(base('#2aa3ff', '#0f7ce8'), solid(L('prime-video'), '#ffffff'), (.74, .5)), 'prime-video')
cr = L('crunchyroll')
cr = cr.crop((0, 0, cr.width, int(cr.height * .8)))          # the symbol only, without the "crunchyroll" word
save(place(base('#ff8a33', '#f26a10'), solid(cr, '#ffffff'), (.62, .62)), 'crunchyroll')
save(place(base('#1c1c1c', '#050505'), solid(L('pluto-tv'), '#fff200'), (.74, .5)), 'pluto-tv')
