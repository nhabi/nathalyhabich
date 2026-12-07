"""Láminas de carrusel 1080x1350 con el estilo de marca de Nathaly Habich ("Diseño para cámara").

Uso:  python3 laminas.py spec.json carpeta_salida

MARCA
  Colores: violeta #3D3183 (principal, el del logo), rosa #EE3F75 (acento), amarillo #FDBA4D,
           coral #F47854, rubor #FABBAF, blanco. Se pueden usar por nombre: violeta, rosa, amarillo,
           coral, rubor, blanco, negro.
  Letras:  Jost (la de la web y del logo) en negrita y en fina, mezcladas; script a mano (Caveat)
           para notas, como el "Habich" del logo. Firma: DISEÑO PARA CÁMARA en mayúsculas espaciadas
           con una línea debajo, como el logo.

spec.json = {"slug": "2026-12-08-mcdr", "laminas": [ {...} ]}
Cada lámina:
  foto       URL https o ruta local
  foco       [x, y] entre 0 y 1: qué punto de la foto debe quedar dentro del recorte 4:5 (por defecto centro)
  oscurecer  número 0-1 (0.8 = oscurece 20 %) · degradado "arriba" | "abajo" (oscuro, para texto blanco) | "claro-arriba" | "claro-abajo" (blanco, para texto violeta en renders claros) | "ninguno"
  elementos  lista, se dibujan en orden:
    {"t": "texto", "texto": "...", "fuente": "jost" | "script", "peso": 300-900, "tam": px,
     "x": 0-1, "y": 0-1 o "sigue", "ancho": 0-1, "align": left|center|right|justify,
     "color": "blanco", "caja": "rosa" (fondo de color detrás de cada línea, como resaltador),
     "mayus": true, "espaciado": px entre letras, "interlineado": 1.1}
       En el texto: **negrita**, *cursiva*, __subrayado__, ~~tachado a mano~~, \\n salto de línea.
    {"t": "nota", "texto": "...", "x", "y", "tam": 60, "color": "blanco", "giro": -6}  nota a mano
    {"t": "flecha", "desde": [x, y], "hasta": [x, y], "color": "blanco"}             flecha a mano
    {"t": "pildoras", "items": ["...", "..."], "x", "y", "ancho": 0.6}                 lista tipo check
    {"t": "firma", "x", "y", "color": "blanco"}                                        DISEÑO PARA CÁMARA
"""
import io, json, math, os, re, sys, urllib.request
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

W, H = 1080, 1350
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fuentes")
COL = {"violeta": "#3D3183", "rosa": "#EE3F75", "amarillo": "#FDBA4D", "coral": "#F47854",
       "rubor": "#FABBAF", "blanco": "#FFFFFF", "negro": "#111111", "verde": "#22A36D"}


def c(v):
    return COL.get(v, v or "#FFFFFF")


def fuente(fam, tam, peso=400, italic=False):
    nombre = {"jost": "Jost-Italic.ttf" if italic else "Jost.ttf", "script": "Caveat.ttf"}.get(fam, "Jost.ttf")
    f = ImageFont.truetype(os.path.join(F, nombre), int(tam))
    try:
        f.set_variation_by_axes([peso if fam != "script" else min(700, max(400, peso))])
    except Exception:
        pass
    return f


def abrir(src, foco=None):
    data = urllib.request.urlopen(src, timeout=60).read() if src.startswith("http") else open(src, "rb").read()
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(data))).convert("RGB")
    fx, fy = foco or (0.5, 0.5)
    return ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(fx, fy))


def sombra_texto(base, xy, s, f, fill, fuerza=140):
    if isinstance(fill, str) and fill.upper() not in ("#FFFFFF", "WHITE"):
        ImageDraw.Draw(base).text(xy, s, font=f, fill=fill)
        return
    capa = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(capa).text((xy[0] + 2, xy[1] + 3), s, font=f, fill=(0, 0, 0, fuerza))
    base.alpha_composite(capa.filter(ImageFilter.GaussianBlur(5)))
    ImageDraw.Draw(base).text(xy, s, font=f, fill=fill)


def degradado(base, zona, fuerza=175):
    claro = zona.startswith("claro-")
    zona = zona.replace("claro-", "")
    if claro:
        fuerza = 225
    g = Image.new("L", (1, H))
    for y in range(H):
        v = max(0, 1 - y / (H * 0.55)) if zona == "arriba" else max(0, (y - H * 0.4) / (H * 0.6))
        g.putpixel((0, y), int(fuerza * v ** 1.4))
    capa = Image.new("RGBA", (W, H), (255, 255, 255, 255) if claro else (0, 0, 0, 255))
    capa.putalpha(g.resize((W, H)))
    base.alpha_composite(capa)


def linea_mano(d, p1, p2, color, ancho=6):
    """línea algo irregular, como hecha con plumón"""
    (x1, y1), (x2, y2) = p1, p2
    pts = []
    for i in range(21):
        t = i / 20
        pts.append((x1 + (x2 - x1) * t, y1 + (y2 - y1) * t + math.sin(t * 6.3) * 3))
    d.line(pts, fill=color, width=ancho, joint="curve")


_TOK = re.compile(r"(\*\*.+?\*\*|~~.+?~~|__.+?__|\*.+?\*)")


def runs(texto):
    out = []
    for parte in _TOK.split(texto):
        if not parte:
            continue
        st = {"b": False, "i": False, "u": False, "s": False}
        for marca, k in (("**", "b"), ("~~", "s"), ("__", "u"), ("*", "i")):
            if parte.startswith(marca) and parte.endswith(marca) and len(parte) > 2 * len(marca):
                parte, st[k] = parte[len(marca):-len(marca)], True
                break
        for w in parte.split(" "):
            if w:
                out.append((w, st))
    return out


def ancho_txt(d, s, f, esp):
    return d.textlength(s, font=f) + esp * max(0, len(s) - 1)


def dibujar_palabra(base, x, y, s, f, color, esp, sombra=True):
    if esp:
        for ch in s:
            (sombra_texto if sombra else lambda b, xy, t, ff, fill: ImageDraw.Draw(b).text(xy, t, font=ff, fill=fill))(base, (x, y), ch, f, color)
            x += ImageDraw.Draw(base).textlength(ch, font=f) + esp
    elif sombra:
        sombra_texto(base, (x, y), s, f, color)
    else:
        ImageDraw.Draw(base).text((x, y), s, font=f, fill=color)


def el_texto(base, e):
    d = ImageDraw.Draw(base)
    fam, tam, peso = e.get("fuente", "jost"), int(e.get("tam", 44)), int(e.get("peso", 400))
    x0, y0 = int(e.get("x", 0.07) * W), int(e["y"] * H)
    ancho = int(e.get("ancho", 0.86) * W)
    align, esp = e.get("align", "left"), e.get("espaciado", 0)
    color = c(e.get("color", "blanco"))
    caja = e.get("caja")
    lh = int(tam * e.get("interlineado", 1.15 if not caja else 1.3))
    texto = e["texto"].upper() if e.get("mayus") else e["texto"]
    lineas = []
    for parrafo in texto.split("\n"):
        linea, wl = [], 0
        for w, st in runs(parrafo):
            f = fuente(fam, tam, 700 if st["b"] else peso, st["i"])
            ww = ancho_txt(d, w, f, esp)
            sp = 0 if w[0] in ",.;:)!?" else d.textlength(" ", font=f) + esp
            if linea and wl + sp + ww > ancho:
                lineas.append((linea, False)); linea, wl = [], 0
            linea.append((w, f, st, ww, sp)); wl += (sp if len(linea) > 1 else 0) + ww
        lineas.append((linea, True))
    y = y0
    for linea, ultima in lineas:
        if not linea:
            y += lh; continue
        tot = sum(t[3] for t in linea); natural = tot + sum(t[4] for t in linea[1:])
        just = align == "justify" and not ultima and len(linea) > 1
        gap = (ancho - tot) / (len(linea) - 1) if just else None
        x = x0 if align in ("left", "justify") else (x0 + ancho - natural if align == "right" else x0 + (ancho - natural) / 2)
        if caja:
            pad = int(tam * 0.22)
            bb = ImageDraw.Draw(base).textbbox((x, y), "ÁHgy", font=linea[0][1])
            ImageDraw.Draw(base).rectangle([x - pad, bb[1] - pad * 0.6, x + (ancho if just else natural) + pad, bb[3] + pad * 0.4], fill=c(caja))
        for k, (w, f, st, ww, sp) in enumerate(linea):
            if k:
                x += gap if gap is not None else sp
            dibujar_palabra(base, int(x), y, w, f, color, esp, sombra=not caja)
            asc = f.getmetrics()[0]
            if st["u"]:
                linea_mano(ImageDraw.Draw(base), (x, y + asc + 8), (x + ww, y + asc + 6), color, max(3, tam // 14))
            if st["s"]:
                linea_mano(ImageDraw.Draw(base), (x - 8, y + asc * 0.66), (x + ww + 8, y + asc * 0.5), c("rosa"), max(7, tam // 6))
            x += ww
        y += lh
    return y + int(tam * 0.2)


def el_nota(base, e):
    f = fuente("script", e.get("tam", 64), 700)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dc = ImageDraw.Draw(capa)
    x, y = int(e["x"] * W), int(e["y"] * H)
    lh = int(e.get("tam", 64) * 1.0)
    for i, ln in enumerate(e["texto"].split("\n")):
        dc.text((x, y + i * lh), ln, font=f, fill=c(e.get("color", "blanco")))
    capa = capa.rotate(e.get("giro", -4), center=(x, y), resample=Image.BICUBIC)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(capa.split()[3].point(lambda v: int(v * 0.5)))
    base.alpha_composite(Image.composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)), Image.new("RGBA", (W, H), (0, 0, 0, 0)), sh).filter(ImageFilter.GaussianBlur(4)))
    base.alpha_composite(capa)
    return y + lh * len(e["texto"].split("\n"))


def el_flecha(base, e):
    d = ImageDraw.Draw(base)
    (x1, y1), (x2, y2) = [(p[0] * W, p[1] * H) for p in (e["desde"], e["hasta"])]
    cx, cy = (x1 + x2) / 2 + (y2 - y1) * 0.3, (y1 + y2) / 2 - (x2 - x1) * 0.3
    pts = [((1 - t) ** 2 * x1 + 2 * (1 - t) * t * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * (1 - t) * t * cy + t * t * y2) for t in [i / 30 for i in range(31)]]
    col = c(e.get("color", "blanco"))
    d.line(pts, fill=col, width=6, joint="curve")
    a = math.atan2(y2 - pts[-4][1], x2 - pts[-4][0])
    for s in (-0.55, 0.55):
        d.line([(x2, y2), (x2 - 36 * math.cos(a + s), y2 - 36 * math.sin(a + s))], fill=col, width=6)


def el_pildoras(base, e):
    d = ImageDraw.Draw(base)
    x, y = int(e["x"] * W), int(e["y"] * H)
    ancho = int(e.get("ancho", 0.62) * W)
    f = fuente("jost", e.get("tam", 38), 500)
    for it in e["items"]:
        h = int(f.size * 1.9)
        d.rounded_rectangle([x, y, x + ancho, y + h], radius=h // 2, fill=(255, 255, 255, 235))
        d.text((x + h * 0.5, y + h / 2), it, font=f, fill=c("violeta"), anchor="lm")
        r = int(h * 0.36); cx, cy = x + ancho - h // 2, y + h // 2
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c("rosa"))
        d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.4), (cx + r * 0.5, cy - r * 0.4)], fill="white", width=5)
        y += h + int(f.size * 0.5)
    return y


def el_firma(base, e):
    d = ImageDraw.Draw(base)
    f = fuente("jost", e.get("tam", 26), 500)
    x, y = int(e.get("x", 0.07) * W), int(e.get("y", 0.93) * H)
    col = c(e.get("color", "blanco"))
    s, esp = "DISEÑO PARA CÁMARA", 7
    dibujar_palabra(base, x, y, s, f, col, esp)
    w = ancho_txt(d, s, f, esp)
    d.line([(x, y + f.size + 10), (x + w, y + f.size + 10)], fill=col, width=3)


def lamina(sp):
    im = abrir(sp["foto"], sp.get("foco"))
    if sp.get("oscurecer"):
        im = ImageEnhance.Brightness(im).enhance(float(sp["oscurecer"]))
    base = im.convert("RGBA")
    if sp.get("degradado", "ninguno") != "ninguno":
        degradado(base, sp["degradado"])
    ultimo = None
    for e in sp.get("elementos", []):
        e = dict(e)
        if e.get("y") == "sigue":
            e["y"] = ((ultimo or 0) + e.get("separacion", 10)) / H
        fn = {"texto": el_texto, "nota": el_nota, "flecha": el_flecha, "pildoras": el_pildoras, "firma": el_firma}[e["t"]]
        r = fn(base, e)
        if r is not None:
            ultimo = r
    return base.convert("RGB")


def main(spec_path, salida):
    sp = json.load(open(spec_path, encoding="utf-8"))
    os.makedirs(salida, exist_ok=True)
    for i, l in enumerate(sp["laminas"], 1):
        ruta = os.path.join(salida, f"{sp['slug']}-{i:02d}.jpg")
        lamina(l).save(ruta, quality=88, optimize=True, progressive=True)
        print(ruta)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
