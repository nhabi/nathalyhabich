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


def lamina(sp):
    im = abrir(sp["foto"])
    tipo = sp.get("tipo", "susurro")
    if tipo == "portada":
        im = oscurecer(im, 0.82)
    base = im.convert("RGBA")
    zona = sp.get("zona", "centro")
    if tipo in ("diario", "susurro"):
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
        f = fuente("Anton-Regular.ttf", 150)
        lineas = envolver(d, sp.get("titulo", "").upper(), f, W - 160)
        while len(lineas) > 5 and f.size > 90:
            f = fuente("Anton-Regular.ttf", f.size - 10)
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
        f = fuente("Inter.ttf", 40, 400)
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
            ft = fuente("Anton-Regular.ttf", 92)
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
