import math, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

BASE = sys.argv[1]
FONT = BASE + '/font/package/files/oswald-latin-700-normal.woff'
ART = BASE + '/mk/art/'
OUT = sys.argv[2]

TEXT = (0xF2, 0xEE, 0xE6)
OUTLINE = (0x05, 0x09, 0x0B)
GREEN = (0x3D, 0xFF, 0x7A)
BG = (0x0B, 0x14, 0x18)
W, H = 1280, 720

# id, texto, lado del texto (A=izq, B=der), x del panel nítido (borde izq), recorte vertical del panel (y0 en arte 405x720), zoom del panel
SPECS = [
    ('cCizAX2N8W4', 'SEGUÍA AHÍ', 'A', 0.50, 1.65),
    ('Sc6RaqVSwOY', 'NO ERA NIEBLA', 'B', 0.38, 1.65),
    ('OJhRzDZDd1U', '3:13 A.M.', 'A', 0.45, 1.55),
    ('AwSub9txEWU', '¿DÓNDE ESTUVE?', 'A', 0.45, 1.55),
    ('vRLEpruKnqw', 'NO FUI YO', 'B', 0.70, 1.65),
]

def panel(img, fy, z):
    art = img.crop((6, 0, 399, 720))
    w, h = int(393 * z), int(720 * z)
    art = art.resize((w, h), Image.LANCZOS)
    top = int((h - 720) * fy)
    return art.crop((0, top, w, top + 720))

def background(art):
    # lienzo extendido: el mismo arte escalado, desenfocado y oscurecido
    cover = art.resize((W, int(720 * W / 405)))
    top = (cover.height - H) // 2
    cover = cover.crop((0, top, W, top + H)).filter(ImageFilter.GaussianBlur(28))
    cover = ImageEnhance.Brightness(cover).enhance(0.8)
    tint = Image.new('RGB', (W, H), BG)
    return Image.blend(cover, tint, 0.2)

def feather_mask(w, h, f=110):
    m = Image.new('L', (w, h), 255)
    d = ImageDraw.Draw(m)
    for i in range(f):
        a = int(255 * i / f)
        d.rectangle((i, 0, w - 1 - i, h - 1), outline=None)
        d.line((i, 0, i, h), fill=a)
        d.line((w - 1 - i, 0, w - 1 - i, h), fill=a)
    return m

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if font.getlength(t) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = wd
    lines.append(cur)
    return lines

def draw_text(canvas, text, side):
    size = 132
    font = ImageFont.truetype(FONT, size)
    x0, x1 = (64, 620) if side == 'A' else (660, 1216)
    lines = wrap(text, font, x1 - x0)
    lh = int(size * 1.08)
    block_h = lh * len(lines)
    y = 96 if len(lines) == 1 else 72
    # sombra
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    widths = [font.getlength(l) for l in lines]
    for i, l in enumerate(lines):
        lx = x0 if side == 'A' else x1 - widths[i]
        sd.text((lx, y + i * lh + 8), l, font=font, fill=(5, 9, 11, 180))
    sh = sh.filter(ImageFilter.GaussianBlur(12))
    canvas.alpha_composite(sh)
    d = ImageDraw.Draw(canvas)
    for i, l in enumerate(lines):
        lx = x0 if side == 'A' else x1 - widths[i]
        d.text((lx, y + i * lh), l, font=font, fill=TEXT, stroke_width=3, stroke_fill=OUTLINE)
    # onda de marca: 70 % del ancho del texto, 36 px de alto, trazo 8 px
    tw = max(widths)
    ww = max(240, min(420, int(tw * 0.7)))
    wy = y + block_h + 34
    wx = x0 if side == 'A' else x1 - ww
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    pts = []
    for k in range(ww + 1):
        t = k / ww
        env = math.sin(math.pi * t) ** 1.5
        pts.append((wx + k, wy + 18 - 18 * env * math.sin(2 * math.pi * 5 * t)))
    gd.line(pts, fill=GREEN + (200,), width=14)
    glow = glow.filter(ImageFilter.GaussianBlur(8))
    canvas.alpha_composite(glow)
    ImageDraw.Draw(canvas).line(pts, fill=GREEN + (255,), width=8, joint='curve')

def mark(canvas):
    f = ImageFont.truetype(FONT, 20)
    ImageDraw.Draw(canvas).text((16, 692), 'BOCETO · ARTE PROVISIONAL', font=f, fill=(242, 238, 230, 110))

for vid, text, side, fy, z in SPECS:
    src = Image.open(ART + vid + '.jpg').convert('RGB')
    art = panel(src, fy, z)
    px = W - art.width + 40 if side == 'A' else -40
    canvas = background(src.crop((6, 0, 399, 720))).convert('RGBA')
    m = feather_mask(art.width, 720)
    canvas.paste(art, (px, 0), m)
    # viñeta para dar profundidad y separar el texto
    vg = Image.new('L', (W, H), 0)
    vd = ImageDraw.Draw(vg)
    vd.ellipse((-200, -260, W + 200, H + 260), fill=255)
    vg = vg.filter(ImageFilter.GaussianBlur(160))
    dark = Image.new('RGBA', (W, H), BG + (255,))
    canvas = Image.composite(canvas, dark, vg)
    draw_text(canvas, text, side)
    mark(canvas)
    canvas.convert('RGB').save(OUT + '/' + vid + '.jpg', quality=92)
    canvas.convert('RGB').resize((168, 94), Image.LANCZOS).save(OUT + '/movil_' + vid + '.png')
print('ok')
