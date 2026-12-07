"""Láminas de carrusel 1080x1350 con el estilo de marca de Nathaly Habich ("Diseño para cámara").

Uso:  python3 laminas.py spec.json carpeta_salida
Ejemplos aprobados por Nathaly (07/12/2026): contenido/herramientas/ejemplos-estilo/*.json y
contenido/herramientas/ejemplos-estilo/helpers.py (atajos T, S, P, N, A, B, G, C, L, NUM, COLS,
PAGINA_GRANDE, PAGINA_NOTAS). Léelos antes de escribir un spec nuevo y copia su forma de trabajar.

ESTILO APROBADO
  SOLO TRES COLORES (decisión de Nathaly, 07/12): violeta #3D3183, fucsia "rosa" #EE3F75 y blanco.
  Nunca rubor, amarillo, coral, crema ni grises como fondo o texto. Páginas sin foto: fondo violeta
  (texto blanco, acentos fucsia) o blanco (texto violeta, acentos fucsia). Resaltado de Notas en fucsia
  con texto blanco (color_texto "blanco"). Jost negrita + Jost fina,
  letra a mano (Caveat) SIN sombra: blanca sobre zonas oscuras, violeta sobre zonas claras
  (color "auto" lo elige midiendo la foto; si queda dudoso, ponlo a mano o mueve la nota a una
  zona limpia). Nunca sombras ni halos en la letra a mano.

PÁGINAS CREADAS APROBADAS (solo estas 5; ejemplo en ejemplos-estilo/paginas-aprobadas.json):
  1. Ficha con pinza: fondo blanco, ficha rayada (papel "ficha", kraft "rosa") con frase en Bitter cursiva,
     título arriba con franja violeta y bloque alineado a la derecha con palabras en fucsia.
  2. Hoja con cinta sobre una foto: papel "cinta" blanco, primera palabra fucsia fina y el resto violeta negrita.
  3. Carpeta con pestañas sobre foto desenfocada: papel "carpeta" violeta, título blanco en mayúsculas,
     globo blanco con letra a mano y botón "DESLIZA →" en franja fucsia. Para portadas de proceso.
  4. Foto oscurecida (0.45, SIN grano) con texto blanco grande centrado, palabra subrayada y destellos fucsia.
  5. Tarjeta de Notas sobre fondo violeta o sobre foto desenfocada y oscurecida (nunca sobre fondo blanco),
     resaltado fucsia con texto blanco.
  NO usar: hoja doblada, portapapeles, fondo de color con foto recortada, papel + foto, nota a mano con
  cinta, página violeta con estrellas, fondos rubor o amarillo, grano en fotos.

spec.json = {"slug": "2026-12-08-mcdr", "laminas": [ {...} ]}
Cada lámina:
  foto       URL https o ruta local          · o en su lugar  fondo  "violeta" | "rubor" | "#hex"
  grano      0-0.1 textura de grano (páginas sin foto) · desenfoque  radio px para desenfocar la foto
  foco       [x, y] 0-1: qué punto de la foto queda dentro del recorte 4:5
  oscurecer  0-1 · degradado "arriba" | "abajo" (oscuro) | "claro-arriba" | "claro-abajo" | "ninguno"
  elementos  lista, se dibujan en orden:
    {"t": "texto", "texto", "fuente": "jost"|"script"|"bitter", "peso", "tam", "x", "y" (0-1 o "sigue"),
     "separacion": px tras el anterior, "ancho", "align", "color", "caja": "violeta" (franja detrás de
     cada línea), "giro": grados (franjas inclinadas, p. ej. siguiendo una rampa), "interlineado"}
       En el texto: **negrita**, *cursiva*, __subrayado__, ~~tachado a mano~~, \\n salto de línea
       (en títulos de varias líneas pon ** en cada línea).
    {"t": "nota", "texto", "x", "y", "tam", "giro", "color": "auto"}       nota a mano sin sombra
    {"t": "flecha", "desde": [x, y], "hasta": [x, y], "color": "auto"}     SIEMPRE apuntando a algo real de la foto
    {"t": "burbuja", "texto", "x", "y", "tam", "giro", "cola": 0-1, "cola_arriba": bool,
     "color": "violeta", "color_texto": "blanco", "contorno": bool, "fuente": "jost", "italic": true}
    {"t": "garabato", "forma": "circulo" (rx, ry) | "subrayado" (x2) | "onda" (x2) | "brillo" | "rayas"
     | "corazon" | "carita" | "estrella" | "estrella5" (rellena), "x", "y", "tam", "color": "auto"}
    {"t": "notas", "texto", "x", "y", "ancho", "tam", "giro", "resaltado": "amarillo"}  tarjeta tipo app Notas
    {"t": "columnas", "items": ["*dato*\\nlínea", ...], "y", "tam", "color"}         2-3 datos chicos al pie
    {"t": "pildoras", "items": [...], "x", "y", "ancho"}   checklist, solo cuando la lámina explica pasos
    {"t": "firma", "x", "y", "color"}                       DISEÑO PARA CÁMARA
"""
import io, json, math, os, re, sys, urllib.request
from PIL import ImageStat, Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

W, H = 1080, 1350
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fuentes")
COL = {"violeta": "#3D3183", "rosa": "#EE3F75", "amarillo": "#FDBA4D", "coral": "#F47854",
       "rubor": "#FABBAF", "blanco": "#FFFFFF", "negro": "#111111", "verde": "#22A36D"}


def c(v):
    return COL.get(v, v or "#FFFFFF")


def fuente(fam, tam, peso=400, italic=False):
    nombre = {"jost": "Jost-Italic.ttf" if italic else "Jost.ttf", "script": "Caveat.ttf",
              "arimo": "Arimo-Italic.ttf" if italic else "Arimo.ttf",
              "bitter": "Bitter-Italic.ttf" if italic else "Bitter.ttf"}.get(fam, "Jost.ttf")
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
    if e.get("giro"):
        e2 = dict(e); g = e2.pop("giro")
        capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        r = el_texto(capa, e2)
        capa = capa.rotate(g, center=(int(e["x"] * W), int(e["y"] * H)), resample=Image.BICUBIC)
        base.alpha_composite(capa)
        return r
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


def zona_clara(base, caja):
    x1, y1, x2, y2 = [int(v) for v in caja]
    x1, y1 = max(0, x1), max(0, y1); x2, y2 = min(W, max(x2, x1 + 2)), min(H, max(y2, y1 + 2))
    reg = base.crop((x1, y1, x2, y2)).convert("L")
    return ImageStat.Stat(reg).mean[0] > 140


def el_nota(base, e):
    f = fuente("script", e.get("tam", 64), 700)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dc = ImageDraw.Draw(capa)
    x, y = int(e["x"] * W), int(e["y"] * H)
    lh = int(e.get("tam", 64) * 1.0)
    lineas = e["texto"].split("\n")
    ancho = max(dc.textlength(ln, font=f) for ln in lineas)
    col = e.get("color", "auto")
    if col in ("auto", "blanco", "rosa"):
        col = "violeta" if zona_clara(base, (x, y, x + ancho, y + lh * len(lineas))) else "blanco"
    for i, ln in enumerate(lineas):
        dc.text((x, y + i * lh), ln, font=f, fill=c(col))
    capa = capa.rotate(e.get("giro", -4), center=(x, y), resample=Image.BICUBIC)
    base.alpha_composite(capa)
    e["_color"] = col
    return y + lh * len(lineas)


def el_flecha(base, e):
    d = ImageDraw.Draw(base)
    (x1, y1), (x2, y2) = [(p[0] * W, p[1] * H) for p in (e["desde"], e["hasta"])]
    cx, cy = (x1 + x2) / 2 + (y2 - y1) * 0.3, (y1 + y2) / 2 - (x2 - x1) * 0.3
    pts = [((1 - t) ** 2 * x1 + 2 * (1 - t) * t * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * (1 - t) * t * cy + t * t * y2) for t in [i / 30 for i in range(31)]]
    col = e.get("color", "auto")
    if col in ("auto", "blanco", "rosa"):
        col = "violeta" if zona_clara(base, (min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))) else "blanco"
    col = c(col)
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


def el_burbuja(base, e):
    """globo de diálogo poligonal (como la referencia CR3) con texto adentro"""
    d = ImageDraw.Draw(base)
    x, y = int(e["x"] * W), int(e["y"] * H)
    f = fuente(e.get("fuente", "bitter"), e.get("tam", 40), e.get("peso", 500), e.get("italic", False))
    tw = d.textlength(e["texto"], font=f)
    w, h = tw + 80, f.size * 2.2
    col = c(e.get("color", "violeta"))
    k = e.get("cola", 0.5)
    if e.get("cola_arriba"):
        pts = [(x, y + 12), (x + w * (k - 0.07), y - 2), (x + w * (k + 0.02), y - 46), (x + w * (k + 0.1), y - 4), (x + w, y + 10),
               (x + w + 8, y + h * 0.7), (x + w * 0.6, y + h + 4), (x + 10, y + h - 6)]
    else:
        pts = [(x, y + 12), (x + w * 0.55, y - 8), (x + w, y + 10), (x + w + 8, y + h * 0.7), (x + w * (k + 0.1), y + h + 4),
               (x + w * k, y + h + 46), (x + w * (k - 0.07), y + h + 2), (x + 10, y + h - 6)]
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if e.get("contorno"):
        ImageDraw.Draw(capa).line(pts + [pts[0]], fill=col, width=6, joint="curve")
    else:
        ImageDraw.Draw(capa).polygon(pts, fill=col)
    capa = capa.rotate(e.get("giro", 8), center=(x + w / 2, y + h / 2), resample=Image.BICUBIC)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(txt).text((x + w / 2, y + h / 2), e["texto"], font=f, fill=c(e.get("color_texto", "blanco")), anchor="mm")
    txt = txt.rotate(e.get("giro", 8), center=(x + w / 2, y + h / 2), resample=Image.BICUBIC)
    base.alpha_composite(capa); base.alpha_composite(txt)


def el_garabato(base, e):
    """trazos a mano: 'brillo' (rayitas), 'corazon', 'carita', 'subrayado' (curva bajo una palabra)"""
    d = ImageDraw.Draw(base)
    x, y, t = e["x"] * W, e["y"] * H, e.get("tam", 60)
    col = e.get("color", "auto"); a = e.get("ancho", 5)
    if col == "auto":
        col = "violeta" if zona_clara(base, (x - t, y - t, x + t, y + t)) else "blanco"
    col = c(col)
    k = e["forma"]
    if k == "circulo":
        rx, ry = e.get("rx", 0.15) * W, e.get("ry", 0.08) * H
        pts = [(x + rx * (1 + 0.06 * u) * math.cos(u * 2 * math.pi * 1.12 - 0.4), y + ry * (1 + 0.05 * u) * math.sin(u * 2 * math.pi * 1.12 - 0.4)) for u in [i / 60 for i in range(61)]]
        d.line(pts, fill=col, width=a, joint="curve")
    elif k == "destello":
        pts = []
        for i in range(8):
            r = t if i % 2 == 0 else t * 0.28
            a2 = i * math.pi / 4
            pts.append((x + r * math.sin(a2), y - r * math.cos(a2)))
        d.polygon(pts, fill=col)
    elif k == "estrella5":
        pts = [(x + (t if i % 2 == 0 else t * 0.45) * math.sin(i * math.pi / 5), y - (t if i % 2 == 0 else t * 0.45) * math.cos(i * math.pi / 5)) for i in range(10)]
        d.polygon(pts, fill=col)
    elif k == "rayas":
        for i in range(3):
            d.line([(x + i * t * 0.35, y - i * t * 0.15), (x + i * t * 0.35 + t * 0.15, y - t * 0.55 - i * t * 0.15)], fill=col, width=a)
    elif k == "onda":
        x2 = e["x2"] * W
        pts = [(x + (x2 - x) * u, y + math.sin(u * math.pi * 6) * t * 0.12) for u in [i / 80 for i in range(81)]]
        d.line(pts, fill=col, width=a, joint="curve")
    elif k == "estrella":
        for ang in (0, 60, 120):
            r = math.radians(ang)
            d.line([(x - math.cos(r) * t / 2, y - math.sin(r) * t / 2), (x + math.cos(r) * t / 2, y + math.sin(r) * t / 2)], fill=col, width=a)
    if k == "brillo":
        for ang in (-60, -20, 20):
            r = math.radians(ang - 90)
            d.line([(x + math.cos(r) * t * 0.4, y + math.sin(r) * t * 0.4), (x + math.cos(r) * t, y + math.sin(r) * t)], fill=col, width=a)
    elif k == "corazon":
        pts = [(x + t * 16 * math.sin(u) ** 3 / 32, y - t * (13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u)) / 32) for u in [i / 40 * 2 * math.pi for i in range(41)]]
        d.line(pts, fill=col, width=a, joint="curve")
    elif k == "carita":
        d.arc([x - t / 2, y - t / 2, x + t / 2, y + t / 2], 20, 160, fill=col, width=a)
        d.line([(x - t * 0.18, y - t * 0.45), (x - t * 0.2, y - t * 0.2)], fill=col, width=a)
        d.line([(x + t * 0.18, y - t * 0.45), (x + t * 0.16, y - t * 0.2)], fill=col, width=a)
    elif k == "subrayado":
        x2 = e["x2"] * W
        pts = [(x + (x2 - x) * u, y + math.sin(u * math.pi) * t * 0.12 - u * 6) for u in [i / 30 for i in range(31)]]
        d.line(pts, fill=col, width=a, joint="curve")
        d.line([(x + (x2 - x) * 0.15, y + 14), (x2 - (x2 - x) * 0.1, y + 10)], fill=col, width=max(2, a - 2))



def _sombra(base, capa, off=(10, 18), blur=18, alpha=110):
    a = capa.split()[3].point(lambda v: int(v * alpha / 255))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(a)
    sh = Image.composite(Image.new("RGBA", (W, H), (20, 15, 30, 255)), Image.new("RGBA", (W, H), (0, 0, 0, 0)), sh)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(sh, dest=off)


def _clip_metal(dc, cx, top, w):
    """pinza tipo binder clip: cuerpo negro con brillo y asas de alambre plateado"""
    h = w * 0.42
    for k, dx in ((0, -0.28), (1, 0.28)):
        x0 = cx + dx * w
        dc.line([(x0, top + h * 0.35), (x0 + (-1 if dx < 0 else 1) * w * 0.05, top - h * 0.55), (x0 + (-1 if dx < 0 else 1) * w * 0.12, top - h * 0.55)], fill=(190, 190, 196, 255), width=7, joint="curve")
    body = [(cx - w / 2, top + h), (cx - w / 2 + w * 0.08, top + h * 0.25), (cx + w / 2 - w * 0.08, top + h * 0.25), (cx + w / 2, top + h)]
    dc.polygon(body, fill=(38, 38, 44, 255))
    dc.line([(cx - w / 2 + w * 0.1, top + h * 0.38), (cx + w / 2 - w * 0.1, top + h * 0.38)], fill=(110, 110, 120, 255), width=4)
    dc.rectangle([cx - w / 2, top + h - 8, cx + w / 2, top + h + 2], fill=(25, 25, 30, 255))


def el_mini(base, e):
    """foto chica tipo polaroid/recorte encima de la lámina"""
    w = int(e.get("ancho", 0.3) * W); h = int(e["alto"] * H) if e.get("alto") else int(w * 1.25)
    im = ImageOps.fit(abrir(e["foto"], e.get("foco")).convert("RGB"), (w, h), Image.LANCZOS, centering=tuple(e.get("foco_mini", (0.5, 0.5))))
    if e.get("oscurecer"):
        im = ImageEnhance.Brightness(im).enhance(e["oscurecer"])
    b = e.get("borde", 14)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    x, y = int(e["x"] * W), int(e["y"] * H)
    if b:
        ImageDraw.Draw(capa).rectangle([x - b, y - b, x + w + b, y + h + b], fill=(255, 255, 255, 255))
    capa.paste(im, (x, y))
    capa = capa.rotate(e.get("giro", 0), center=(x + w / 2, y + h / 2), resample=Image.BICUBIC)
    if e.get("sombra", True):
        _sombra(base, capa, off=(6, 10), blur=10, alpha=90)
    base.alpha_composite(capa)
    return y + h


def el_papel(base, e):
    """objetos de papel encima de la foto: ficha (rayada con pinza y papel kraft rasgado), cinta (hoja con cinta),
    doblada (hoja con pliegues), carpeta (con pestañas), portapapeles (tabla con pinza negra)"""
    x, y = int(e["x"] * W), int(e["y"] * H)
    w, h = int(e.get("ancho", 0.7) * W), int(e.get("alto", 0.45) * H)
    est = e.get("estilo", "cinta")
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    papel = c(e.get("color", "#FBFAF6"))
    if est == "ficha":
        import random
        rnd = random.Random(3)
        pts = [(x - 40, y + 30), (x + w + 30, y - 10), (x + w + 50, y + h * 0.7)]
        bx = x + w + 50
        while bx > x - 50:
            pts.append((bx, y + h + 40 + rnd.randint(-14, 14))); bx -= 18
        pts.append((x - 50, y + h * 0.9))
        dc.polygon(pts, fill=c(e.get("kraft", "#D9C7A6")))
        dc.rectangle([x, y, x + w, y + h], fill=papel)
        for ly in range(y + 70, y + h - 10, 56):
            dc.line([(x, ly), (x + w, ly)], fill=(170, 190, 210, 255), width=2)
        dc.line([(x + 70, y), (x + 70, y + h)], fill=c("rubor"), width=3)
        _clip_metal(dc, x + w / 2, y - w * 0.1, w * 0.3)
    elif est == "liso":
        dc.rectangle([x, y, x + w, y + h], fill=papel)
    elif est == "cinta":
        dc.rectangle([x, y, x + w, y + h], fill=papel)
        tw, th = w * 0.38, 64
        tx, ty = x + w / 2 - tw / 2, y - th / 2
        tpts = [(tx, ty + 4), (tx + tw, ty), (tx + tw - 6, ty + th / 2), (tx + tw, ty + th), (tx + 4, ty + th + 4), (tx + 8, ty + th / 2)]
        dc.polygon(tpts, fill=(235, 232, 225, 200))
    elif est == "doblada":
        dc.rectangle([x, y, x + w, y + h], fill=papel)
        pl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dp = ImageDraw.Draw(pl)
        for k in (1, 2):
            fy = y + h * k / 3
            dp.line([(x, fy), (x + w, fy)], fill=(0, 0, 0, 14), width=2); dp.line([(x, fy + 2), (x + w, fy + 2)], fill=(255, 255, 255, 120), width=2)
        fx = x + w / 2
        dp.line([(fx, y), (fx, y + h)], fill=(0, 0, 0, 12), width=2); dp.line([(fx + 2, y), (fx + 2, y + h)], fill=(255, 255, 255, 110), width=2)
        capa.alpha_composite(pl)
    elif est == "carpeta":
        tabs = e.get("pestanas", [])
        n = max(1, len(tabs)); tw = w / n; tab_h = 70
        fp = fuente("jost", 30, 500)
        for i, t in enumerate(tabs):
            tx = x + i * tw
            dc.rounded_rectangle([tx + 6, y - tab_h, tx + tw - 6, y + 20], 18, fill=papel)
            dc.text((tx + tw / 2, y - tab_h / 2), t, font=fp, fill=c(e.get("color_pestana", "blanco")), anchor="mm")
        dc.rounded_rectangle([x, y, x + w, y + h], 16, fill=papel)
    elif est == "portapapeles":
        dc.rounded_rectangle([x, y, x + w, y + h], 34, fill=c(e.get("tabla", "#EFE6D8")))
        dc.rectangle([x + 34, y + 70, x + w - 34, y + h - 34], fill=papel)
        cw = w * 0.42; cx = x + w / 2
        dc.rounded_rectangle([cx - cw / 2, y - 30, cx + cw / 2, y + 70], 14, fill=(30, 30, 34, 255))
        dc.rounded_rectangle([cx - cw * 0.3, y - 52, cx + cw * 0.3, y - 10], 20, outline=(30, 30, 34, 255), width=10)
    capa = capa.rotate(e.get("giro", 0), center=(x + w / 2, y + h / 2), resample=Image.BICUBIC)
    _sombra(base, capa)
    base.alpha_composite(capa)
    return y + h

def el_notas(base, e):
    """tarjeta tipo app de Notas del celular con texto mono resaltado"""
    x, y = int(e.get("x", 0.08) * W), int(e["y"] * H)
    w = int(e.get("ancho", 0.84) * W)
    fm = ImageFont.truetype(os.path.join(F, "Mono.ttf"), e.get("tam", 34))
    fh = fuente("jost", 38, 600)
    d0 = ImageDraw.Draw(base)
    lineas = []
    for par in e["texto"].split("\n"):
        cur = ""
        for pal in par.split(" "):
            prueba = (cur + " " + pal).strip()
            if d0.textlength(prueba, font=fm) > w - 90 and cur:
                lineas.append(cur); cur = pal
            else:
                cur = prueba
        lineas.append(cur)
    lh = int(fm.size * 1.45)
    h = 110 + lh * len(lineas) + 40
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    dc.rounded_rectangle([x, y, x + w, y + h], 26, fill=(255, 255, 255, 235))
    dc.text((x + 36, y + 34), "‹ Notas", font=fh, fill=c("negro"))
    dc.text((x + w - 90, y + 26), "•••", font=fh, fill=c("negro"))
    hl = c(e.get("resaltado", "rosa"))
    for i, ln in enumerate(lineas):
        ty = y + 110 + i * lh
        if ln:
            tw = dc.textlength(ln, font=fm)
            dc.rectangle([x + 40, ty - 4, x + 52 + tw, ty + fm.size + 8], fill=hl)
            dc.text((x + 46, ty), ln, font=fm, fill=c(e.get("color_texto", "negro")))
    capa = capa.rotate(e.get("giro", 0), center=(x + w / 2, y + h / 2), resample=Image.BICUBIC)
    base.alpha_composite(capa)
    return y + h


def el_columnas(base, e):
    """2-3 textos chiquitos en columnas al pie (como la referencia de texto apilado)"""
    d = ImageDraw.Draw(base)
    items = e["items"]; n = len(items)
    x0, x1, y = e.get("x", 0.06) * W, e.get("x2", 0.94) * W, int(e["y"] * H)
    f = fuente("jost", e.get("tam", 30), 400)
    fi = fuente("jost", e.get("tam", 30), 400, True)
    col = c(e.get("color", "blanco"))
    for i, it in enumerate(items):
        cx = x0 + (x1 - x0) * (i + 0.5) / n
        for j, ln in enumerate(it.split("\n")):
            ff = fi if ln.startswith("*") else f
            ln = ln.strip("*")
            d.text((cx, y + j * f.size * 1.15), ln, font=ff, fill=col, anchor="ma")


def lamina(sp):
    if sp.get("fondo"):
        im = Image.new("RGB", (W, H), c(sp["fondo"]))
    else:
        im = abrir(sp["foto"], sp.get("foco"))
    if sp.get("desenfoque"):
        im = im.filter(ImageFilter.GaussianBlur(sp["desenfoque"]))
    if sp.get("grano"):
        import random
        rnd = random.Random(7); g = Image.effect_noise((W, H), 40).convert("L")
        im = Image.blend(im.convert("RGB"), Image.merge("RGB", (g, g, g)), sp["grano"])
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
        fn = {"texto": el_texto, "nota": el_nota, "flecha": el_flecha, "pildoras": el_pildoras, "firma": el_firma, "burbuja": el_burbuja, "garabato": el_garabato, "notas": el_notas, "columnas": el_columnas, "papel": el_papel, "mini": el_mini}[e["t"]]
        r = fn(base, e)
        if r is not None:
            ultimo = r
    return base.convert("RGB")


def main(spec_path, salida):
    sp = json.load(open(spec_path, encoding="utf-8"))
    os.makedirs(salida, exist_ok=True)
    for i, l in enumerate(sp["laminas"], 1):
        ruta = os.path.join(salida, f"{sp['slug']}-{i:02d}.jpg")
        lamina(l).save(ruta, quality=93, optimize=True, progressive=True)
        print(ruta)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
