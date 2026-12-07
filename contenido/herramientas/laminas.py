"""Genera láminas de carrusel (1080x1350) con el estilo de la Guía visual de Nathaly.

Uso:  python3 laminas.py spec.json carpeta_salida
spec.json = {"slug": "2026-12-08-mcdr", "laminas": [ {...}, ... ]}
Cada lámina:
  foto     : URL https o ruta local de la imagen
  tipo     : "portada" (A), "susurro" (B) o "diario" (F)
  titulo   : texto grande (portada) o título en mayúsculas (diario)
  sub      : texto chico bajo el título de portada, ej. "[set real]" o "(65 sets...)"
  texto    : 1-3 líneas en minúscula (susurro) o explicación corta (diario)
  hora     : solo diario, ej. "11 am" o "día 1"
  zona     : dónde va el texto: "arriba", "centro" o "abajo" (elige el espacio vacío de la foto)
  flecha   : opcional {"texto": "dato", "a": [x, y]}  x,y entre 0 y 1 = punto de la foto al que apunta

ESTILO REFERENCIA (el que prefiere Nathaly): tipo "libre" + "bloques", mezclando tamaños y estilos.
  degradado: "arriba" / "abajo" (sombra suave detrás del texto) · oscurecer: true (portadas)
  bloques: [{"texto": "...", "fuente": "oswald" (condensada, títulos) o "arimo" (tipo Helvetica, textos),
             "tam": px, "x": 0-1, "y": 0-1 o "sigue" (debajo del bloque anterior), "ancho": 0-1,
             "align": left/right/center/justify, "bold": true, "italic": true, "mayus": true}]
  Dentro del texto: **negrita**, *cursiva*, __subrayado__ y \n para salto de línea.
  Receta: 1 frase grande en Oswald bold MAYÚSCULAS + 1-2 frases chicas en Oswald minúscula repartidas
  + bloque en Arimo justificado con preguntas en *CURSIVA MAYÚSCULA* y palabras clave en **negrita** o __subrayadas__.
"""
import io, json, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageEnhance

W, H = 1080, 1350
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fuentes")


def fuente(nombre, tam, peso=None):
    f = ImageFont.truetype(os.path.join(F, nombre), tam)
    if peso:
        try:
            f.set_variation_by_axes([peso] if nombre != "Inter.ttf" else [14, peso])
        except Exception:
            try:
                f.set_variation_by_axes([peso])
            except Exception:
                pass
    return f


def abrir(src):
    if src.startswith("http"):
        data = urllib.request.urlopen(src, timeout=60).read()
        im = Image.open(io.BytesIO(data))
    else:
        im = Image.open(src)
    im = ImageOps.exif_transpose(im).convert("RGB")
    im = ImageOps.fit(im, (W, H), Image.LANCZOS)
    # color: un poco más cálido y sombras levantadas (mismo ajuste en todo el carrusel)
    r, g, b = im.split()
    r = r.point(lambda v: min(255, int(v * 1.04)))
    b = b.point(lambda v: int(v * 0.97))
    im = Image.merge("RGB", (r, g, b))
    return im


def envolver(d, texto, f, ancho):
    lineas = []
    for parrafo in texto.split("\n"):
        pal, linea = parrafo.split(), ""
        for p in pal:
            prueba = (linea + " " + p).strip()
            if d.textlength(prueba, font=f) <= ancho:
                linea = prueba
            else:
                if linea:
                    lineas.append(linea)
                linea = p
        lineas.append(linea)
    return lineas


def texto_sombra(base, xy, s, f, fill="white", ancla="la"):
    capa = Image.new("RGBA", base.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(capa)
    dc.text((xy[0] + 2, xy[1] + 3), s, font=f, fill=(0, 0, 0, 150), anchor=ancla)
    capa = capa.filter(ImageFilter.GaussianBlur(4))
    base.alpha_composite(capa)
    ImageDraw.Draw(base).text(xy, s, font=f, fill=fill, anchor=ancla)


def oscurecer(im, cuanto=0.85):
    return ImageEnhance.Brightness(im).enhance(cuanto)


def y_zona(zona, alto):
    return {"arriba": 120, "centro": (H - alto) // 2, "abajo": H - alto - 140}.get(zona, (H - alto) // 2)


def flecha(base, desde, hasta, ancho=5):
    d = ImageDraw.Draw(base)
    (x1, y1), (x2, y2) = desde, hasta
    # curva simple a mano alzada: punto de control desplazado
    cx, cy = (x1 + x2) / 2 + (y2 - y1) * 0.25, (y1 + y2) / 2 - (x2 - x1) * 0.25
    pts = []
    for i in range(31):
        t = i / 30
        pts.append(((1 - t) ** 2 * x1 + 2 * (1 - t) * t * cx + t * t * x2,
                    (1 - t) ** 2 * y1 + 2 * (1 - t) * t * cy + t * t * y2))
    d.line(pts, fill="white", width=ancho, joint="curve")
    import math
    ang = math.atan2(y2 - pts[-4][1], x2 - pts[-4][0])
    for s in (-0.5, 0.5):
        d.line([(x2, y2), (x2 - 34 * math.cos(ang + s), y2 - 34 * math.sin(ang + s))], fill="white", width=ancho)



# ---------- texto enriquecido estilo referencia (rochihp / vlog) ----------
import re
_TOK = re.compile(r"(\*\*.+?\*\*|__.+?__|\*.+?\*)")


def _fuente_estilo(familia, tam, bold=False, italic=False):
    if familia == "oswald":
        return fuente("Oswald.ttf", tam, 700 if bold else 500)
    nombre = "Arimo-Italic.ttf" if italic else "Arimo.ttf"
    return fuente(nombre, tam, 700 if bold else 400)


def _runs(texto):
    """'hola **negrita** y __subrayado__ *cursiva*' -> [(palabra, bold, italic, underline)]"""
    out = []
    for parte in _TOK.split(texto):
        if not parte:
            continue
        b = i = u = False
        if parte.startswith("**") and parte.endswith("**"):
            parte, b = parte[2:-2], True
        elif parte.startswith("__") and parte.endswith("__"):
            parte, u = parte[2:-2], True
        elif parte.startswith("*") and parte.endswith("*"):
            parte, i = parte[1:-1], True
        for w in parte.split(" "):
            if w:
                out.append((w, b, i, u))
    return out


def bloque(base, bl):
    """Dibuja un bloque de texto: x, y, ancho en fracción (0-1); tam en px; align left/right/center/justify."""
    d = ImageDraw.Draw(base)
    fam = bl.get("fuente", "arimo")
    tam = int(bl.get("tam", 40))
    x0, y0 = int(bl.get("x", 0.07) * W), int(bl.get("y", 0.1) * H)
    ancho = int(bl.get("ancho", 0.86) * W)
    align = bl.get("align", "left")
    lh = int(tam * bl.get("interlineado", 1.18))
    texto = bl["texto"].upper() if bl.get("mayus") else bl["texto"]
    lineas_total = []
    for parrafo in texto.split("\n"):
        palabras = _runs(parrafo)
        linea, w_linea = [], 0
        for (w, b, i, u) in palabras:
            f = _fuente_estilo(fam, tam, b or bl.get("bold", False), i or bl.get("italic", False))
            ww = d.textlength(w, font=f)
            esp = 0 if w[0] in ",.;:)!?" else d.textlength(" ", font=f)
            if linea and w_linea + esp + ww > ancho:
                lineas_total.append((linea, False))
                linea, w_linea = [], 0
            linea.append((w, f, u, ww, esp))
            w_linea += (esp if len(linea) > 1 else 0) + ww
        lineas_total.append((linea, True))
    y = y0
    for linea, ultima in lineas_total:
        if not linea:
            y += lh
            continue
        tot = sum(t[3] for t in linea)
        esp_nat = sum(t[4] for t in linea[1:])
        if align == "justify" and not ultima and len(linea) > 1:
            gap = (ancho - tot) / (len(linea) - 1)
            x = x0
        else:
            gap = None
            ancho_l = tot + esp_nat
            x = x0 if align in ("left", "justify") else (x0 + ancho - ancho_l if align == "right" else x0 + (ancho - ancho_l) / 2)
        for k, (w, f, u, ww, esp) in enumerate(linea):
            if k:
                x += gap if gap is not None else esp
            texto_sombra(base, (int(x), y), w, f)
            if u:
                yy = y + int(tam * 1.02)
                d.line([(x, yy), (x + ww + (gap or esp) * (0 if k == len(linea) - 1 else 1), yy)], fill="white", width=max(2, tam // 18))
            x += ww
        y += lh
    return y + int(tam * (0.25 if fam == 'oswald' else 0.05))


def lamina(sp):
    im = abrir(sp["foto"])
    tipo = sp.get("tipo", "susurro")
    if tipo == "portada" or sp.get("oscurecer"):
        im = oscurecer(im, 0.82)
    base = im.convert("RGBA")
    zona = sp.get("zona", "centro")
    if tipo in ("diario", "susurro") or sp.get("degradado"):
        zona = sp.get("degradado", zona)
        # degradado oscuro suave detrás del texto para que se lea sobre cualquier foto
        g = Image.new("L", (1, H), 0)
        for yy in range(H):
            if zona == "arriba":
                v = max(0, 1 - yy / (H * 0.5))
            elif zona == "abajo":
                v = max(0, (yy - H * 0.5) / (H * 0.5))
            else:
                v = max(0, 1 - abs(yy - H / 2) / (H * 0.3))
            g.putpixel((0, yy), int(170 * v ** 1.3))
        sombra = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        sombra.putalpha(g.resize((W, H)))
        base.alpha_composite(sombra)
    d = ImageDraw.Draw(base)

    if tipo == "portada":
        f = fuente("Oswald.ttf", 150, 700)
        lineas = envolver(d, sp.get("titulo", "").upper(), f, W - 160)
        while len(lineas) > 5 and f.size > 90:
            f = fuente("Oswald.ttf", f.size - 10, 700)
            lineas = envolver(d, sp["titulo"].upper(), f, W - 160)
        lh = int(f.size * 1.05)
        alto = lh * len(lineas) + (70 if sp.get("sub") else 0)
        y = y_zona(zona, alto)
        for ln in lineas:
            texto_sombra(base, (W // 2, y), ln, f, ancla="ma")
            y += lh
        if sp.get("sub"):
            texto_sombra(base, (W // 2, y + 25), sp["sub"], fuente("Inter.ttf", 34, 400), ancla="ma")

    elif tipo == "susurro":
        f = fuente("Arimo.ttf", 40, 400)
        lineas = envolver(d, sp.get("texto", "").lower(), f, W - 260)
        lh = 54
        y = y_zona(zona, lh * len(lineas))
        for ln in lineas:
            texto_sombra(base, (W // 2, y), ln, f, ancla="ma")
            y += lh

    elif tipo == "diario":
        x0 = 80
        y = y_zona(zona, 300)
        if sp.get("hora"):
            texto_sombra(base, (x0, y), sp["hora"], fuente("Inter.ttf", 44, 700))
            y += 70
        if sp.get("titulo"):
            ft = fuente("Oswald.ttf", 92, 700)
            for ln in envolver(d, sp["titulo"].upper(), ft, W - 160):
                texto_sombra(base, (x0, y), ln, ft)
                y += 100
            y += 10
        if sp.get("texto"):
            fx = fuente("Inter.ttf", 40, 500)
            for ln in envolver(d, sp["texto"], fx, W - 180):
                texto_sombra(base, (x0, y), ln, fx)
                y += 54
        y_fin = y

    ultimo = None
    for bl in sp.get("bloques", []):
        bl = dict(bl)
        if bl.get("y") == "sigue" and ultimo is not None:
            bl["y"] = (ultimo + bl.get("separacion", 12)) / H
        ultimo = bloque(base, bl)

    fl = sp.get("flecha")
    if fl:
        fc = fuente("Caveat.ttf", 58, 600)
        ax, ay = int(fl["a"][0] * W), int(fl["a"][1] * H)
        # etiqueta arriba o abajo del punto, lejos del borde
        ly = ay - 260 if ay > H / 2 else ay + 200
        lx = min(max(ax - 220, 60), W - 520)
        lineas = envolver(d, fl["texto"], fc, 460)
        yy = ly
        for ln in lineas:
            texto_sombra(base, (lx, yy), ln, fc)
            yy += 60
        inicio = (lx + 180, (yy + 10) if ay > ly else (ly - 15))
        flecha(base, inicio, (ax, ay - 20 if ay > ly else ay + 20))

    return base.convert("RGB")


def main(spec_path, salida):
    sp = json.load(open(spec_path, encoding="utf-8"))
    os.makedirs(salida, exist_ok=True)
    rutas = []
    for i, l in enumerate(sp["laminas"], 1):
        ruta = os.path.join(salida, f"{sp['slug']}-{i:02d}.jpg")
        lamina(l).save(ruta, quality=88, optimize=True, progressive=True)
        rutas.append(ruta)
    print("\n".join(rutas))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
