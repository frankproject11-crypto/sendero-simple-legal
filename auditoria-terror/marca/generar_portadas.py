"""Genera la portada del podcast (Spotify, 3000x3000) y el banner de YouTube (2560x1440)
de Los Ecos de la Frecuencia, según auditoria-terror/05-miniaturas-horizontales.md (secciones 3.1 y 4).

Uso: python3 generar_portadas.py <ruta a oswald-latin-700-normal.woff> <carpeta de salida>
Oswald: Google Fonts (OFL), p. ej. `npm pack @fontsource/oswald`.
"""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT, OUT = sys.argv[1], sys.argv[2]

NOCHE = (0x0B, 0x14, 0x18)
ROCA = (0x1C, 0x2E, 0x34)
NIEBLA = (0x4E, 0x68, 0x70)
NIEBLA_LUZ = (0xA9, 0xBE, 0xC2)
VERDE = (0x3D, 0xFF, 0x7A)
AMBAR = (0xF2, 0xA5, 0x41)
TEXTO = (0xF2, 0xEE, 0xE6)
CONTORNO = (0x05, 0x09, 0x0B)


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def ridge(width, base, amp, seed, rough=0.55, steps=10):
    """Línea de montes por desplazamiento de punto medio: lista de y por cada x."""
    rnd = random.Random(seed)
    n = 2 ** steps
    pts = [0.0] * (n + 1)
    pts[0], pts[n] = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
    step, scale = n, 1.0
    while step > 1:
        half = step // 2
        for i in range(half, n, step):
            pts[i] = (pts[i - half] + pts[i + half]) / 2 + rnd.uniform(-scale, scale)
        step, scale = half, scale * rough
    return [base - amp * pts[int(x / (width - 1) * n)] for x in range(width)]


def burst(ys, x0, x1, height, seed):
    """Ráfaga de picos irregulares (la onda de marca) incrustada en la cresta."""
    rnd = random.Random(seed)
    peaks = [0.35, 0.75, 0.55, 1.0, 0.6, 0.85, 0.4]
    k = len(peaks)
    w = x1 - x0
    out = ys[:]
    jitter = [rnd.uniform(-0.18, 0.18) for _ in range(k)]
    for x in range(x0, x1):
        t = (x - x0) / w
        env = math.sin(math.pi * t) ** 0.8
        seg = t * k
        i = min(int(seg), k - 1)
        f = seg - i
        tri = 1 - abs(2 * f - 1)  # dientes de sierra simétricos
        tri = tri ** (1.3 + jitter[i])  # picos desiguales
        out[x] = min(out[x], ys[x] - height * env * peaks[i] * tri)
    return out


def fill_below(img, ys, color, alpha=255):
    W, H = img.size
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.polygon([(0, H)] + [(x, ys[x]) for x in range(W)] + [(W - 1, H)], fill=color + (alpha,))
    img.alpha_composite(layer)


def fog_band(img, y, h, color, alpha, blur):
    W, H = img.size
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).rectangle((0, y - h // 2, W, y + h // 2), fill=color + (alpha,))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur)))


def scene(W, H, horizon, burst_x, burst_h, line_w, window, s):
    """s = escala (1 para 3000 px)."""
    img = Image.new('RGBA', (W, H))
    # cielo: Noche arriba → Niebla densa en el horizonte
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = max(0.0, min(1.0, (y - H * 0.05) / (horizon - H * 0.05)))
        d.line((0, y, W, y), fill=mix(NOCHE, NIEBLA, t ** 2.2) + (255,))
    # montes lejanos (más claros, se pierden en la niebla)
    far = [
        (ridge(W, horizon - 330 * s, 300 * s, 11, rough=0.6), mix(NIEBLA, ROCA, 0.5), 255),
        (ridge(W, horizon - 150 * s, 260 * s, 23, rough=0.6), mix(NIEBLA, ROCA, 0.85), 255),
    ]
    for ys, c, a in far:
        fill_below(img, ys, c, a)
        fog_band(img, int(max(ys) + 40 * s), int(220 * s), NIEBLA_LUZ, 70, 90 * s)
    # cresta principal con la ráfaga de la onda
    ys = ridge(W, horizon, 150 * s, 37, rough=0.58)
    ys = burst(ys, burst_x[0], burst_x[1], burst_h, 5)
    fill_below(img, ys, ROCA)
    # ladera más oscura hacia abajo
    grad = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    top = int(min(ys))
    for y in range(top, H):
        t = (y - top) / max(1, H - top)
        gd.line((0, y, W, y), fill=NOCHE + (int(230 * t ** 0.8),))
    mask = Image.new('L', (W, H), 0)
    ImageDraw.Draw(mask).polygon([(0, H)] + [(x, ys[x]) for x in range(W)] + [(W - 1, H)], fill=255)
    img.paste(Image.alpha_composite(img, grad), (0, 0), mask)
    # niebla baja en el valle
    fog_band(img, int(horizon + 330 * s), int(260 * s), NIEBLA, 120, 110 * s)
    # ventana ámbar con halo
    wx, wy = window
    halo = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((wx - 170 * s, wy - 150 * s, wx + 170 * s, wy + 150 * s), fill=AMBAR + (90,))
    img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(70 * s)))
    ImageDraw.Draw(img).rectangle((wx - 60 * s, wy - 45 * s, wx + 60 * s, wy + 45 * s), fill=AMBAR + (255,))
    ImageDraw.Draw(img).line((wx, wy - 45 * s, wx, wy + 45 * s), fill=mix(AMBAR, NOCHE, 0.55) + (255,), width=max(2, int(10 * s)))
    # la cresta como onda verde: resplandor + trazo
    line = [(x, ys[x]) for x in range(0, W, 2)] + [(W - 1, ys[W - 1])]
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).line(line, fill=VERDE + (170,), width=int(line_w * 2.6))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(line_w * 1.4)))
    ImageDraw.Draw(img).line(line, fill=VERDE + (255,), width=int(line_w), joint='curve')
    return img


def text(img, xy, s, size, color, anchor, shadow=True):
    f = ImageFont.truetype(FONT, size)
    if shadow:
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((xy[0], xy[1] + size * 0.05), s, font=f, fill=CONTORNO + (180,), anchor=anchor)
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(size * 0.12)))
    ImageDraw.Draw(img).text(xy, s, font=f, fill=color, anchor=anchor,
                             stroke_width=max(2, size // 40), stroke_fill=CONTORNO)


# ---------- Portada Spotify 3000x3000 ----------
S = 3000
cover = scene(S, S, horizon=1950, burst_x=(1000, 2000), burst_h=500, line_w=70, window=(2050, 2250), s=1.0)
f1 = ImageFont.truetype(FONT, 520)
size1 = 520
while f1.getlength('LOS ECOS') > S - 600:
    size1 -= 10; f1 = ImageFont.truetype(FONT, size1)
size2 = 250
f2 = ImageFont.truetype(FONT, size2)
while f2.getlength('DE LA FRECUENCIA') > S - 600:
    size2 -= 10; f2 = ImageFont.truetype(FONT, size2)
text(cover, (S // 2, 420), 'LOS ECOS', size1, TEXTO, 'mt')
text(cover, (S // 2, 420 + int(size1 * 1.12)), 'DE LA FRECUENCIA', size2, TEXTO, 'mt')
cover = cover.convert('RGB')
cover.save(OUT + '/portada_spotify_3000.jpg', quality=93)
cover.resize((300, 300), Image.LANCZOS).save(OUT + '/prueba_portada_300.png')
cover.resize((60, 60), Image.LANCZOS).save(OUT + '/prueba_portada_60.png')

# ---------- Banner YouTube 2560x1440 (zona segura x 507-2053, y 508-931) ----------
BW, BH = 2560, 1440
banner = scene(BW, BH, horizon=885, burst_x=(1480, 2000), burst_h=210, line_w=14, window=(1860, 918), s=0.42)
text(banner, (560, 535), 'LOS ECOS', 110, TEXTO, 'lt')
text(banner, (560, 655), 'DE LA FRECUENCIA', 110, TEXTO, 'lt')
text(banner, (564, 795), 'Relatos de terror y leyendas de Hidalgo y Puebla', 44, NIEBLA_LUZ, 'lt')
banner = banner.convert('RGB')
banner.save(OUT + '/banner_youtube_2560x1440.jpg', quality=93)
# vista de la zona segura (lo que se ve en móvil) con guía
banner.crop((507, 508, 2053, 931)).save(OUT + '/banner_zona_segura_movil.png')
guia = banner.copy()
ImageDraw.Draw(guia).rectangle((507, 508, 2053, 931), outline=(255, 80, 80), width=6)
guia.resize((1280, 720), Image.LANCZOS).save(OUT + '/banner_guia_zona_segura.png')
print('ok')

# ---------- Avatar (YouTube, Facebook, otros) 2000x2000, se exporta también a 800 ----------
A = 2000
av = scene(A, A, horizon=1180, burst_x=(560, 1440), burst_h=560, line_w=64, window=(1230, 1400), s=0.75)
av = av.convert('RGB')
av.save(OUT + '/avatar_2000.jpg', quality=94)
av.resize((800, 800), Image.LANCZOS).save(OUT + '/avatar_800.png')
# vista previa en círculo a los tamaños reales del feed, sobre fondo claro y oscuro
prev = Image.new('RGB', (560, 260), (255, 255, 255))
ImageDraw.Draw(prev).rectangle((0, 130, 560, 260), fill=(15, 15, 15))
x = 20
for size in (98, 48, 36, 24):
    small = av.resize((size, size), Image.LANCZOS)
    m = Image.new('L', (size * 4, size * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    m = m.resize((size, size), Image.LANCZOS)
    for y0 in (16, 146):
        prev.paste(small, (x, y0 + (98 - size) // 2), m)
    x += size + 40
prev.save(OUT + '/prueba_avatar_circular.png')
print('avatar ok')
