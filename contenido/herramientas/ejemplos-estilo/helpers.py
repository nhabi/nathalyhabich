import json, copy
S3 = "contenido/specs/2026-12/"  # specs base para fotos()
def T(t, x, y, tam=110, color="blanco", align="left", ancho=0.88, giro=0, caja=None, sep=0):
    e = {"t": "texto", "texto": "\n".join(f"**{l}**" for l in t.split("\n")), "fuente": "jost", "peso": 700, "tam": tam, "x": x, "y": y, "color": color, "align": align, "ancho": ancho, "interlineado": 0.95, "separacion": sep}
    if giro: e["giro"] = giro
    if caja: e["caja"] = caja
    return e
def S(t, x, y, tam=40, giro=0, sep=10, color="blanco", caja="violeta", peso=500, ancho=0.86, align="left"):
    e = {"t": "texto", "texto": t, "fuente": "jost", "peso": peso, "tam": tam, "x": x, "y": y, "caja": caja, "color": color, "separacion": sep, "ancho": ancho, "align": align}
    if giro: e["giro"] = giro
    return e
def P(t, x, y, tam=40, ancho=0.62, color="blanco", sep=14, align="left"):
    return {"t": "texto", "texto": t, "fuente": "jost", "peso": 400, "tam": tam, "x": x, "y": y, "ancho": ancho, "align": align, "color": color, "separacion": sep}
def N(t, x, y, tam=64, giro=-3, color="auto"):
    return {"t": "nota", "texto": t, "x": x, "y": y, "tam": tam, "giro": giro, "color": color}
def A(a, b, color="auto"): return {"t": "flecha", "desde": a, "hasta": b, "color": color}
def B(t, x, y, tam=40, giro=6, cola=0.5, arriba=False, color="violeta", ct="blanco", contorno=False, fuente="jost"):
    e = {"t": "burbuja", "texto": t, "x": x, "y": y, "tam": tam, "giro": giro, "cola": cola, "color": color, "color_texto": ct, "fuente": fuente, "italic": True}
    if arriba: e["cola_arriba"] = True
    if contorno: e["contorno"] = True
    return e
def G(forma, x, y, tam=60, color="auto", **k): return dict({"t": "garabato", "forma": forma, "x": x, "y": y, "tam": tam, "color": color}, **k)
def C(x, y, rx, ry, color="auto"): return G("circulo", x, y, rx=rx, ry=ry, color=color, ancho=6)

def base(slug):
    return json.load(open(S3 + slug + ".json"))
def armar(slug, capas):
    d = base(slug)
    for i, c in enumerate(capas):
        if c is None: continue
        el, extra = c if isinstance(c, tuple) else (c, {})
        d["laminas"][i]["elementos"] = el
        for k in ("degradado", "oscurecer"): d["laminas"][i].pop(k, None)
        d["laminas"][i].update(extra)
    json.dump(d, open(slug + ".json", "w"), ensure_ascii=False, indent=1)


def L(t, x, y, tam=150, peso=300, color="blanco", sep=0):
    return {"t": "texto", "texto": t, "fuente": "jost", "peso": peso, "tam": tam, "x": x, "y": y, "color": color, "separacion": sep, "ancho": 0.95, "interlineado": 0.9}
def NUM(n, x, y, tam=70): return S(f"**{n}**", x, y, tam, giro=-4, peso=700)
def COLS(items, y=0.87, color="blanco", tam=36): return {"t": "columnas", "items": items, "y": y, "tam": tam, "color": color}
def fotos(slug): return [l["foto"] for l in base(slug)["laminas"]]
def guardar(slug, lam): json.dump({"slug": slug, "laminas": lam}, open(slug + ".json", "w"), ensure_ascii=False, indent=1)
def ESTRELLAS(col="rosa"):
    return [G("estrella5", 0.2, 0.1, 50, color=col), G("estrella5", 0.86, 0.18, 36, color=col), G("estrella5", 0.1, 0.86, 34, color=col), G("estrella5", 0.84, 0.9, 56, color=col)]
def PAGINA_GRANDE(t, sub, y=0.24, tam=120, fondo="violeta", col="blanco", extra=()):
    return {"fondo": fondo, "grano": 0.07, "elementos": ESTRELLAS("rosa") + [T(t, 0.05, y, tam, color=col, align="center", ancho=0.9),
        {"t": "texto", "texto": f"*{sub}*", "fuente": "jost", "peso": 400, "tam": 44, "x": 0.08, "y": "sigue", "align": "center", "ancho": 0.84, "color": col, "separacion": 30}] + list(extra)}
def PAGINA_NOTAS(titulo, nota, notas, fondo="violeta", col="blanco", tam=40):
    return {"fondo": fondo, "grano": 0.06, "elementos": [N(nota, 0.08, 0.1, 64, -4, color=col), T(titulo, 0.07, "sigue", 96, color=col, sep=6),
        {"t": "notas", "texto": notas, "x": 0.07, "y": 0.44, "ancho": 0.86, "tam": tam, "giro": -2}, G("brillo", 0.88, 0.4, 60, color=col)]}


# ---------------------------------------------------------------------------
# LAS 5 PÁGINAS CREADAS APROBADAS POR NATHALY (07/12/2026). Úsalas tal cual:
# solo cambia textos y fotos. Solo fucsia, violeta y blanco.
# ---------------------------------------------------------------------------
def _TX(t, x, y, tam, color="violeta", peso=400, fuente="jost", align="left", ancho=0.86, sep=0, inter=0.95, caja=None):
    e = {"t": "texto", "texto": t, "fuente": fuente, "peso": peso, "tam": tam, "x": x, "y": y, "color": color,
         "align": align, "ancho": ancho, "separacion": sep, "interlineado": inter}
    if caja: e["caja"] = caja
    return e

def FICHA(linea_fina, linea_franja, frase_cursiva, cierre_lineas):
    """1 · Ficha con pinza sobre fondo blanco. cierre_lineas: 2-3 líneas alineadas a la derecha (usa **negrita**; la última sale fucsia)."""
    el = [_TX(linea_fina, 0.09, 0.08, 74), _TX(f"**{linea_franja}**", 0.09, "sigue", 74, "blanco", caja="violeta", sep=6),
          {"t": "papel", "estilo": "ficha", "x": 0.16, "y": 0.36, "ancho": 0.68, "alto": 0.27, "giro": 3, "color": "blanco", "kraft": "rosa"},
          {"t": "texto", "texto": f"*{frase_cursiva}*", "fuente": "bitter", "peso": 400, "tam": 42, "x": 0.27, "y": 0.425, "ancho": 0.52, "color": "violeta", "interlineado": 1.25}]
    for i, ln in enumerate(cierre_lineas):
        el.append(_TX(ln, 0.3, 0.74 if i == 0 else "sigue", 54, "rosa" if i == len(cierre_lineas) - 1 else "violeta", align="right", ancho=0.62, sep=4))
    return {"fondo": "blanco", "grano": 0.04, "elementos": el}

def CINTA(foto, palabra_fina, lineas_negrita, firma="@nathalyhabich"):
    """2 · Hoja con cinta sobre una foto. lineas_negrita: 2-4 líneas cortas en violeta."""
    return {"foto": foto, "elementos": [
        {"t": "papel", "estilo": "cinta", "x": 0.18, "y": 0.3, "ancho": 0.64, "alto": 0.46, "giro": -2, "color": "blanco"},
        _TX(palabra_fina, 0.25, 0.4, 96, "rosa"), _TX("\n".join(f"**{l}**" for l in lineas_negrita), 0.25, "sigue", 92, sep=-6),
        _TX(firma, 0.25, 0.71, 30, align="center", ancho=0.5)]}

def CARPETA(foto, pestanas, titulo_mayus, globo, boton="DESLIZA  →"):
    """3 · Carpeta violeta con pestañas sobre foto desenfocada. Ideal portada de carruseles de proceso."""
    return {"foto": foto, "desenfoque": 3, "elementos": [
        {"t": "papel", "estilo": "carpeta", "x": 0.1, "y": 0.4, "ancho": 0.8, "alto": 0.36, "color": "violeta", "pestanas": pestanas},
        _TX(titulo_mayus, 0.15, 0.46, 70, "blanco", 700, ancho=0.6),
        {"t": "burbuja", "texto": globo, "x": 0.5, "y": 0.27, "tam": 36, "giro": -8, "cola": 0.2, "color": "blanco", "color_texto": "violeta", "fuente": "script", "italic": False},
        S(boton, 0.62, 0.68, 30, color="blanco", caja="rosa", peso=600)]}

def FOTO_OSCURA(foto, titulo, sub_con_subrayado, cierre=""):
    """4 · Foto oscurecida sin grano, texto blanco grande centrado y destellos fucsia. En sub usa __palabra__ para subrayar."""
    el = [G("destello", 0.84, 0.2, 44, color="rosa"), G("destello", 0.12, 0.84, 40, color="rosa"),
          _TX(titulo, 0.05, 0.3, 120, "blanco", 500, align="center", ancho=0.9, inter=0.92),
          _TX(sub_con_subrayado, 0.05, "sigue", 76, "blanco", align="center", ancho=0.9, sep=20, inter=1.05)]
    if cierre: el.append(_TX(cierre, 0.05, "sigue", 40, "blanco", align="center", ancho=0.9, sep=40))
    return {"foto": foto, "oscurecer": 0.45, "elementos": el}

def NOTAS(nota_mano, titulo, texto_notas, foto=None):
    """5 · Tarjeta de Notas sobre fondo violeta (o sobre foto desenfocada y oscurecida si das foto). Nunca sobre blanco."""
    el = [N(nota_mano, 0.08, 0.1, 64, -4, color="blanco"), T(titulo, 0.07, "sigue", 96, color="blanco", sep=6),
          {"t": "notas", "texto": texto_notas, "x": 0.07, "y": 0.44, "ancho": 0.86, "tam": 38, "giro": -2, "resaltado": "rosa", "color_texto": "blanco"},
          G("brillo", 0.88, 0.4, 60, color="rosa")]
    if foto: return {"foto": foto, "desenfoque": 6, "oscurecer": 0.55, "elementos": el}
    return {"fondo": "violeta", "elementos": el}
