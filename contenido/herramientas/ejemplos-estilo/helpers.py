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
def ESTRELLAS(col="amarillo"):
    return [G("estrella5", 0.2, 0.1, 50, color=col), G("estrella5", 0.86, 0.18, 36, color=col), G("estrella5", 0.1, 0.86, 34, color=col), G("estrella5", 0.84, 0.9, 56, color=col)]
def PAGINA_GRANDE(t, sub, y=0.24, tam=120, fondo="violeta", col="amarillo", extra=()):
    return {"fondo": fondo, "grano": 0.07, "elementos": ESTRELLAS(col) + [T(t, 0.05, y, tam, color=col, align="center", ancho=0.9),
        {"t": "texto", "texto": f"*{sub}*", "fuente": "jost", "peso": 400, "tam": 44, "x": 0.08, "y": "sigue", "align": "center", "ancho": 0.84, "color": col, "separacion": 30}] + list(extra)}
def PAGINA_NOTAS(titulo, nota, notas, fondo="violeta", col="blanco", tam=40):
    return {"fondo": fondo, "grano": 0.06, "elementos": [N(nota, 0.08, 0.1, 64, -4, color=col), T(titulo, 0.07, "sigue", 96, color=col, sep=6),
        {"t": "notas", "texto": notas, "x": 0.07, "y": 0.44, "ancho": 0.86, "tam": tam, "giro": -2}, G("brillo", 0.88, 0.4, 60, color=col)]}
