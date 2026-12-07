import json
from helpers import *
R = "https://raw.githubusercontent.com/nhabi/nathalyhabich/main/images/direccion-de-arte/mecaigoderisa-peru-2026/"
def L(t, x, y, tam=150, peso=300, color="blanco", sep=0):
    return {"t": "texto", "texto": t, "fuente": "jost", "peso": peso, "tam": tam, "x": x, "y": y, "color": color, "separacion": sep, "ancho": 0.95, "interlineado": 0.9}
def NUM(n, x, y, tam=70, color="blanco"): return S(f"**{n}**", x, y, tam, giro=-4, peso=700)
lam = [
 {"foto": R+"IMG_20260624_203403.webp", "oscurecer": 0.78, "degradado": "abajo", "elementos": [
   L("lo que aprendí", 0.05, 0.05, 118), L("haciendo", 0.32, "sigue", 118, sep=-24), L("65 sets", 0.05, "sigue", 150, peso=600, sep=-24), L("en una temporada", 0.12, "sigue", 96, sep=-14),
   {"t": "columnas", "items": ["Me Caigo\nde Risa", "*un set*\npor episodio", "*guárdalo*\npara después"], "y": 0.87, "tam": 36}]},
 {"fondo": "violeta", "grano": 0.07, "elementos": [
   G("estrella5", 0.2, 0.12, 50, color="amarillo"), G("estrella5", 0.86, 0.2, 36, color="amarillo"), G("estrella5", 0.12, 0.84, 34, color="amarillo"), G("estrella5", 0.84, 0.9, 56, color="amarillo"),
   T("lo que ves\nen la tele\ndura\n15 minutos", 0.05, 0.22, 128, color="amarillo", align="center", ancho=0.9),
   {"t": "texto", "texto": "*(armarlo toma dos días)*", "fuente": "jost", "peso": 400, "tam": 46, "x": 0.05, "y": "sigue", "align": "center", "ancho": 0.9, "color": "amarillo", "separacion": 30},
   B("esto es lo que hago en esos dos días", 0.12, 0.7, 34, giro=-4, cola=0.3, color="blanco", ct="violeta")]},
 {"foto": R+"IMG_20260610_173121.webp", "degradado": "abajo", "elementos": [
   N("así empieza: vacío", 0.05, 0.2, 58, -4), A([0.16, 0.27], [0.3, 0.5]),
   NUM("01", 0.06, 0.57), T("Primero decido\nqué ve la cámara", 0.06, "sigue", 84, sep=16),
   P("El brief trae tema, paleta e idea. Antes de dibujar, marco qué entra en cuadro: **lo que la cámara no ve, no se construye.** Así 48 horas alcanzan.", 0.06, "sigue", 37, 0.86, sep=16)]},
 {"foto": R+"IMG_8347.webp", "degradado": "abajo", "elementos": [
   B("¿y el set de mañana?", 0.3, 0.06, 40, giro=-5, cola=0.12),
   NUM("02", 0.72, 0.6), T("Una fila por set", 0.06, 0.68, 96),
   P("Con un set por episodio, siempre hay más de uno en marcha. Mi tracker tiene **una fila por set y una columna por etapa**, de los planos a la grabación. Si algo se atrasa, lo veo antes de que sea tarde.", 0.06, "sigue", 35, 0.88, sep=12)]},
 {"foto": R+"IMG_20260518_175512.webp", "elementos": [
   NUM("03", 0.06, 0.05), S("**sí, todo inclinado**", 0.04, 0.5, 46, giro=-16), G("rayas", 0.86, 0.36, 60),
   {"t": "notas", "texto": "En una rampa nada se queda quieto. Muebles, puertas y utilería se fijan, o se deslizan. El peso se piensa desde el plano, no el día del montaje.", "x": 0.07, "y": 0.64, "ancho": 0.86, "tam": 32, "giro": 2}]},
 {"foto": R+"IMG_20260601_094119.webp", "degradado": "arriba", "elementos": [
   NUM("04", 0.78, 0.04), L("fotografía", 0.05, 0.12, 120), L("tu set vacío", 0.16, "sigue", 120, sep=-24), G("brillo", 0.7, 0.4, 60),
   S("Es tu mejor material de portafolio: el set completo,", 0.07, 0.82, 34, giro=2), S("justo antes de que entre el elenco.", 0.07, "sigue", 34, giro=2, sep=4)]},
 {"foto": R+"IMG_9684.webp", "degradado": "abajo", "elementos": [
   N("lo que tomó dos días…", 0.42, 0.06, 64, -4), G("rayas", 0.08, 0.2, 70),
   NUM("05", 0.06, 0.55), T("Si se destruye,\nla seguridad\nse diseña", 0.06, "sigue", 86, sep=14),
   P("El set se rompe en vivo en 15 minutos. **Qué cae, hacia dónde y quién está cerca** se define desde el plano.", 0.06, "sigue", 36, 0.86, sep=14)]},
 {"fondo": "rubor", "grano": 0.05, "elementos": [
   N("cómo empezó todo", 0.07, 0.1, 66, -4, color="violeta"),
   T("Cuando llegué,\nno había\nárea de arte.", 0.07, 0.2, 118, color="violeta"), G("subrayado", 0.08, 0.51, 80, x2=0.72, color="violeta"),
   P("Armé el flujo desde cero: **brief, tracker y protocolo de seguridad.**", 0.07, 0.58, 42, 0.84, color="violeta"),
   P("Si entras a un lugar sin proceso, empieza por ahí. El flujo es lo que te devuelve tiempo para diseñar.", 0.07, "sigue", 42, 0.84, color="violeta", sep=24),
   G("corazon", 0.86, 0.9, 70, color="violeta")]},
 {"foto": R+"IMG_1390.webp", "degradado": "abajo", "elementos": [
   B("¿cuál te hubiera gustado ver caer?", 0.18, 0.05, 38, giro=4, cola=0.6, color="blanco", ct="violeta"),
   T("Gracias", 0.05, 0.66, 170, align="center", ancho=0.9), S("al equipo de **arte y construcción**", 0.25, "sigue", 38, giro=-2, sep=6),
   N("guárdalo si diseñas para tele", 0.2, "sigue", 54, -2), G("corazon", 0.86, 0.66, 70), {"t": "firma"}]},
]
json.dump({"slug": "2026-12-08-mcdr", "laminas": lam}, open("2026-12-08-mcdr.json", "w"), ensure_ascii=False, indent=1)
