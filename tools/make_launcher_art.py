"""The Hogwarts launcher's typeface and paper, made from scratch on a Mac.
make_launcher_art.py <profile folder>
launcher_font_bold.otf: the Fraktur letters of STIX Two Math (SIL Open Font License 1.1, https://github.com/stipub/stixfonts) put on the plain letters' code points,
with its digits and punctuation, under another name. launcher_paper.jpg: aged paper, generated here."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from fontTools.ttLib import TTFont
from fontTools import subset
OUT = sys.argv[1]
SRC = '/System/Library/Fonts/Supplemental/STIXTwoMath.otf'

def font(out, name, U, L, D, weight):
    t = TTFont(SRC); cm = t.getBestCmap()
    holes = {'C': 0x212D, 'H': 0x210C, 'I': 0x2111, 'R': 0x211C, 'Z': 0x2128}   # Unicode keeps these five regular Fraktur capitals in the letterlike block
    m = {}
    for i in range(26):
        u = U + i if U + i in cm else holes[chr(65 + i)]
        m[65 + i] = cm[u]; m[97 + i] = cm[L + i]
    for i in range(10): m[48 + i] = cm[D + i]
    for c in ' .,:;!?\'"()+-%/&*=<>[]#@_|~·–—’‘“”…×→°': 
        if ord(c) in cm: m[ord(c)] = cm[ord(c)]
    m[0xA0] = cm[32]
    o = subset.Options(); o.layout_features = []; o.drop_tables += ['MATH', 'GSUB', 'GPOS', 'GDEF', 'BASE', 'DSIG']; o.name_IDs = ['*']; o.notdef_outline = True; o.hinting = False
    s = subset.Subsetter(o); s.populate(glyphs=sorted(set(m.values()))); s.subset(t)
    from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
    subs = []
    for pid, eid in ((0, 3), (3, 1)):
        c = CmapSubtable.newSubtable(4); c.platformID, c.platEncID, c.language, c.cmap = pid, eid, 0, dict(m); subs.append(c)
    t['cmap'].tables = subs
    asc, desc = 800, -240   # a text face's line, not a formula's
    h, w = t['hhea'], t['OS/2']; h.ascent, h.descent, h.lineGap = asc, desc, 0
    w.sTypoAscender, w.sTypoDescender, w.sTypoLineGap, w.usWinAscent, w.usWinDescent, w.usWeightClass = asc, desc, 0, asc, -desc, weight
    ps = name.replace(' ', ''); style = 'Bold' if weight > 400 else 'Regular'; old = t['name']
    keep = {i: str(old.getName(i, 3, 1, 1033)) for i in (0, 13, 14)}
    old.names = []
    for i, v in {0: keep[0] + '. Modified: Fraktur letters on the plain code points.', 1: name, 2: style, 3: ps + '-' + style + ';1.0', 4: f'{name} {style}', 5: 'Version 1.000', 6: ps + '-' + style, 13: keep[13], 14: keep[14]}.items():
        old.setName(v, i, 3, 1, 1033)
    cff = t['CFF '].cff; cff.fontNames = [ps + '-' + style]; top = cff.topDictIndex[0]; top.FullName, top.FamilyName, top.Weight = f'{name} {style}', name, style
    if hasattr(top, 'Notice'): top.Notice = keep[0]
    p = os.path.join(OUT, out); t.save(p); print(p, os.path.getsize(p), len(m), 'characters')

font('launcher_font_bold.otf', 'Castle Blackletter', 0x1D56C, 0x1D586, 0x1D7CE, 700)

rng = np.random.default_rng(1890); W, H = 1400, 900
def noise(cell):   # smooth noise of one scale, -1…1
    a = rng.random((H // cell + 3, W // cell + 3)).astype(np.float32)
    im = Image.fromarray((a * 255).astype(np.uint8)).resize(((W // cell + 3) * cell, (H // cell + 3) * cell), Image.BICUBIC)
    return np.asarray(im, np.float32)[:H, :W] / 127.5 - 1
clouds = sum(noise(c) * g for c, g in ((300, .42), (140, .3), (64, .2), (28, .13), (12, .08)))
grain = rng.normal(0, 1, (H, W)).astype(np.float32)
fib = Image.new('L', (W, H), 128); d = ImageDraw.Draw(fib)
for _ in range(2600):   # fibres
    x, y, a, l = rng.random() * W, rng.random() * H, rng.random() * np.pi, 6 + rng.random() * 26
    d.line([(x, y), (x + np.cos(a) * l / 2, y + np.sin(a) * l / 2 + rng.normal(0, 2)), (x + np.cos(a) * l, y + np.sin(a) * l)], fill=int(128 + rng.choice([-1, 1]) * (14 + rng.random() * 26)))
fib = (np.asarray(fib.filter(ImageFilter.GaussianBlur(.6)), np.float32) - 128) / 128
stain = np.zeros((H, W), np.float32); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); wob = noise(80) * 26 + noise(30) * 9
for _ in range(9):   # damp stains with a darker tide line
    r = 50 + rng.random() * 170; q = (np.hypot(xx - rng.random() * W, (yy - rng.random() * H) * (0.8 + rng.random() * .5)) + wob) / r
    stain += (np.clip(1 - q, 0, 1) ** .5 * .05 + np.exp(-((q - 1) / .035) ** 2) * .09) * (0.5 + rng.random() * .7)
spots = Image.new('L', (W, H), 0); d = ImageDraw.Draw(spots)
for _ in range(240):   # foxing
    x, y, r = rng.random() * W, rng.random() * H, rng.exponential(1.9) + .5; d.ellipse([x - r, y - r, x + r, y + r], fill=int(60 + rng.random() * 150))
spots = np.asarray(spots.filter(ImageFilter.GaussianBlur(1.3)), np.float32) / 255
crease = np.zeros((H, W), np.float32)
for p, v in ((.34, 1), (.69, 1), (.5, 0)):   # old folds: a light ridge beside a dark one
    q = (xx - p * W if v else yy - p * H) + noise(50) * 3; crease += np.exp(-(q / 1.6) ** 2) * .10 - np.exp(-((q - 4) / 3.2) ** 2) * .08
light = 1 + clouds * .15 + grain * .017 + fib * .22 + crease - stain
rgb = np.stack([222 * light, 196 * light ** 1.1, 148 * light ** 1.28], -1) * (1 - spots[..., None] * np.array([.28, .42, .55], np.float32))
Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).save(os.path.join(OUT, 'launcher_paper.jpg'), quality=86)
