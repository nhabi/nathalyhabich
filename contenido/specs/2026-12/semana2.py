import json
from helpers import *
BASE = "https://raw.githubusercontent.com/nhabi/nathalyhabich/main/images/direccion-de-arte/"
M = BASE + "mecaigoderisa-peru-2026/"; W_ = BASE + "pgl-wallachia-season-1/"; BB = BASE + "betboom-dacha/"
V = "violeta"
def g(slug, lam): json.dump({"slug": slug, "laminas": lam}, open(slug + ".json", "w"), ensure_ascii=False, indent=1)

# IG 15/12 · set donde la gente se resbala
g("2026-12-15-set-resbala", [
 {"foto": M+"IMG_4804.webp", "oscurecer": 0.8, "degradado": "abajo", "elementos": [
   L("cómo diseño", 0.05, 0.56, 104), L("un set donde", 0.2, "sigue", 104, sep=-20), L("todos se resbalan", 0.05, "sigue", 100, peso=600, sep=-20),
   COLS(["*escenario*\ninclinado", "Me Caigo\nde Risa", "*guárdalo*\npara después"], 0.89)]},
 {"foto": M+"IMG_20260716_090042.webp", "degradado": "abajo", "elementos": [
   N("parece madera,\nes foam", 0.56, 0.06, 60, -6), A([0.62, 0.17], [0.5, 0.3]),
   NUM("01", 0.06, 0.62), T("Nada que corte,\nnada que pese", 0.06, "sigue", 84, sep=8),
   P("Ni vidrio, ni metal, ni clavos. Todo en foam, para que si algo cae o alguien se agarra, nadie salga lastimado.", 0.06, "sigue", 34, 0.86, sep=10)]},
 {"foto": M+"IMG_20260625_171844.webp", "oscurecer": 0.6, "degradado": "arriba", "elementos": [
   NUM("02", 0.06, 0.04), T("El guion decide\ndónde va el sofá", 0.06, "sigue", 84, sep=8),
   P("Había tres entradas: arriba, al centro y abajo. Si alguien entraba por arriba y tenía que sentarse, el sofá iba arriba. Fijarlo en plena rampa era casi un parto.", 0.06, "sigue", 33, 0.86, sep=10),
   G("rayas", 0.86, 0.62, 60)]},
 {"foto": M+"IMG_20260518_093411.webp", "degradado": "abajo", "elementos": [
   NUM("03", 0.72, 0.6), T("Pruébalo\nun día antes", 0.06, 0.68, 92),
   P("Cada mueble nuevo lo probábamos con montaje la víspera: ¿se pueden sentar?, ¿aguanta? Si no funcionaba, se cambiaba por algo más seguro.", 0.06, "sigue", 34, 0.86, sep=10)]},
 FICHA("04 · la sala", "de embarque",
   "Las sillas de metal se veían perfectas, pero no alcanzaba el tiempo para forrarlas. Las cambié por cintas de fila.",
   ["felizmente: en la grabación", "los chicos se resbalaron", "**un montón**."]),
 NOTAS("05 · lo más difícil", "Utilería\nque no rompe",
   "Botellas de cerveza, champán y vino que parezcan de verdad, pero sin vidrio y sin peso. Encontrarlas fue todo un reto creativo.",
   foto=M+"IMG_6169.webp"),
 {"foto": M+"IMG_6978.webp", "degradado": "abajo", "elementos": [
   B("¡agárrense de aquí!", 0.02, 0.12, 40, giro=-6, cola=0.2),
   T("Siempre con el\ncorazón en la boca", 0.06, 0.7, 80), N("guárdalo si diseñas para tele", 0.06, "sigue", 54, -2, color="blanco")]},
])

# LinkedIn 16/12 · imagen editada
g("2026-12-16-li-esports-viniles", [
 FOTO_OSCURA(W_+"Wallachia1-poster.webp", "Ser genérico\ntambién\nsale caro", "un set plano te deja\n__en el montón__.")])

# IG 17/12 · de la libreta al set
g("2026-12-17-libreta-al-set", [
 CARPETA(W_+"5.webp", ["libreta", "moodboard", "diseño"], "¿CÓMO EMPIEZO\nUN SET?", "de la libreta al set"),
 NOTAS("01 · la libreta", "Todo empieza\nen papel",
   "En la primera reunión anoto todo: lo que escucho, las medidas, un dibujo básico de alturas y las ideas que se me van ocurriendo. Libreta y lapicero, siempre."),
 {"foto": "https://raw.githubusercontent.com/nhabi/nathalyhabich/main/images/direccion-de-arte/viejamoralidad/1-moodboard-nathaly-vieja-moralidad.webp", "degradado": "abajo", "elementos": [
   NUM("02", 0.06, 0.64), T("El moodboard\ndefine el mundo", 0.06, "sigue", 84, sep=8),
   P("Temática, concepto, emociones y adónde quiere llegar el proyecto. Si esto no está claro, nada de lo que viene después lo va a estar.", 0.06, "sigue", 33, 0.86, sep=10)]},
 {"foto": M+"IMG_20260715_200023.webp", "degradado": "arriba", "elementos": [
   NUM("03", 0.06, 0.04), T("Tele, streaming\no evento", 0.06, "sigue", 84, sep=8),
   P("En la tele, la luz y el espacio tienen que hablar el mismo idioma. En un podcast donde todos están sentados no necesitas tanto movimiento. Me Caigo era teatral: otra mecánica.", 0.06, "sigue", 32, 0.86, sep=10)]},
 {"foto": BASE+"esl-one-birmingham-2024/1.webp", "degradado": "abajo", "elementos": [
   NUM("04", 0.06, 0.62), T("El objetivo manda", 0.06, "sigue", 84, sep=8),
   P("¿A qué público le habla? ¿Qué personalidad tiene? Si hay manual de marca, el set va de la mano con él. Si no, lo defino yo con el equipo.", 0.06, "sigue", 33, 0.86, sep=10)]},
 {"foto": W_+"34.webp", "elementos": [
   NUM("05", 0.06, 0.03), T("Del boceto al 3D", 0.06, "sigue", 70, color=V, ancho=0.5, sep=6),
   N("cada medida, al centímetro", 0.4, 0.89, 52, -3, color=V), A([0.5, 0.88], [0.6, 0.72], color=V)]},
 {"foto": W_+"35.webp", "degradado": "abajo", "elementos": [
   NUM("06", 0.06, 0.62), T("Sin presupuesto\nno hay diseño", 0.06, "sigue", 84, sep=8),
   P("Necesito al menos un rango. Si no, termino diseñando algo hermoso que nadie puede construir.", 0.06, "sigue", 34, 0.86, sep=10)]},
])

# IG 19/12 · qué tomo y qué dejo del manual de marca
g("2026-12-19-manual-de-marca", [
 CINTA(BB+"2.webp", "lo que tomo", ["y lo que dejo", "del manual", "de marca"]),
 {"foto": BASE+"pgl-major-copenhagen-2024/11.webp", "degradado": "arriba", "elementos": [
   NUM("01", 0.06, 0.04), T("Tomo paleta,\ntexturas y luz", 0.06, "sigue", 80, sep=8),
   S("Colores, logo y key art, sí. Pero lo que más me sirve", 0.05, 0.84, 30, giro=-2), S("es lo que no se ve a primera vista: sus texturas", 0.05, "sigue", 30, giro=-2, sep=2), S("y las emociones que transmite la marca.", 0.05, "sigue", 30, giro=-2, sep=2)]},
 {"foto": BASE+"dreamleague-season-22/1.webp", "desenfoque": 9, "oscurecer": 0.45, "elementos": [
   NUM("02", 0.06, 0.06), T("¿Y si no me\nmandan nada?", 0.06, "sigue", 92, sep=8),
   P("Busco referencias y me pregunto qué tiene que sentir el espectador y en qué mundo quiere estar. De ahí salen la paleta, las texturas y la luz.", 0.06, "sigue", 36, 0.86, sep=14),
   G("brillo", 0.86, 0.06, 60, color="rosa")]},
 FICHA("03 · lo literal", "se queda fuera",
   "Si en el manual hay un pajarito, no pongo el pajarito tal cual.",
   ["y si el cliente lo pide,", "lo adapto,", "**sin copiar y pegar**."]),
 {"foto": BB+"front1.webp", "elementos": [
   NUM("04", 0.06, 0.03), T("La decisión que\ncambió el set", 0.22, 0.02, 60, color=V, ancho=0.7, sep=0),
   C(0.37, 0.32, 0.16, 0.11, color="violeta"),
   N("cortamos el drywall", 0.05, 0.84, 58, -3, color=V), A([0.22, 0.83], [0.28, 0.46], color=V),
   S("Esas paredes se iban a reutilizar.", 0.5, 0.62, 30, giro=-2), S("Las cortamos para que algo", 0.5, "sigue", 30, giro=-2, sep=2), S("pareciera entrar al cuarto.", 0.5, "sigue", 30, giro=-2, sep=2), S("**Fue la mejor decisión.**", 0.5, "sigue", 30, giro=-2, sep=2)]},
 {"foto": W_+"Wallachia1-poster.webp", "degradado": "abajo", "elementos": [
   B("medieval y moderno a la vez", 0.3, 0.06, 36, giro=4, cola=0.4),
   T("Un mundo propio,\nno un stand", 0.06, 0.7, 84), N("guárdalo si diseñas para marcas", 0.06, "sigue", 52, -2, color="blanco")]},
])
