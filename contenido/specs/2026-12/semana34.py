import json
from helpers import *
BASE = "https://raw.githubusercontent.com/nhabi/nathalyhabich/main/images/direccion-de-arte/"
M = BASE + "mecaigoderisa-peru-2026/"; W_ = BASE + "pgl-wallachia-season-1/"; LS = BASE + "love-simon/"; VM = BASE + "viejamoralidad/"
V = "violeta"
def g(slug, lam): json.dump({"slug": slug, "laminas": lam}, open(slug + ".json", "w"), ensure_ascii=False, indent=1)

# LinkedIn 21/12 · llegar a un lugar sin proceso
g("2026-12-21-li-sin-proceso", [CINTA(M+"IMG_1501.webp", "lo primero:", ["ordenar", "roles"])])

# IG 22/12 · trucos de un set que se destruye en vivo
g("2026-12-22-trucos-destruccion", [
 {"foto": M+"IMG_9684.webp", "oscurecer": 0.8, "degradado": "abajo", "elementos": [
   L("los trucos", 0.05, 0.54, 110), L("detrás de un set", 0.18, "sigue", 104, sep=-20), L("que se destruye", 0.05, "sigue", 104, peso=600, sep=-20), L("en vivo", 0.3, "sigue", 104, sep=-20),
   COLS(["*15 minutos*\nal aire", "Me Caigo\nde Risa", "*guárdalo*\npara después"], 0.9)]},
 {"foto": M+"IMG_20260528_132543.webp", "degradado": "arriba", "elementos": [
   NUM("01", 0.06, 0.04), T("Todo se decide\nen la reunión", 0.06, "sigue", 84, sep=8),
   P("Leíamos los guiones de la semana con anticipación. Los guionistas deciden qué se rompe; yo pregunto qué mueble, en qué momento y cuánto tiene que aguantar antes de caer.", 0.06, "sigue", 33, 0.86, sep=10)]},
 {"foto": M+"IMG_20260602_092114.webp", "degradado": "abajo", "elementos": [
   NUM("02", 0.72, 0.6), T("Muebles con\ntruco", 0.06, 0.66, 92),
   P("¿Abren el repostero y les cae pintura? ¿Del microondas sale humo? Ese mueble se diseña con su ranura desde el plano, coordinado con el encargado de efectos.", 0.06, "sigue", 33, 0.88, sep=10)]},
 NOTAS("03 · lo que escondía la rampa", "Ranuras para\nlos efectos",
   "En el escenario inclinado dejábamos ranuras abiertas para la máquina de espuma, la de humo, la de puaj y la manguera de agua. El diseño y el efecto se piensan juntos."),
 {"foto": M+"IMG_3106.webp", "degradado": "abajo", "elementos": [
   NUM("04", 0.72, 0.6), T("No les contábamos\ntodo", 0.06, 0.68, 84),
   P("Al elenco solo le decíamos por dónde salían los efectos. Si sabían todo, no iban a reaccionar igual de natural. Mi única indicación: agárrense de aquí.", 0.06, "sigue", 33, 0.88, sep=10)]},
 FOTO_OSCURA(M+"IMG_9556.webp", "Ojos más\nabiertos", "después de un __susto__,\ncuidamos cada detalle.",
   "menos efectos resbalosos, la puerta de abajo abierta hacia los colchones y una soga para agarrarse."),
])

# LinkedIn 23/12 · Love, Simon y el libro de arte
g("2026-12-23-li-love-simon", [
 {"foto": LS+"concept-sala.webp", "elementos": [
   N("proyecto de autor · UNAM", 0.32, 0.44, 54, -3, color=V),
   S("**mi libro de arte**", 0.06, 0.58, 74, giro=-2), S("**vs. la película**", 0.12, "sigue", 74, giro=-2, sep=4),
   S("Love, Simon · diseño de producción", 0.07, "sigue", 32, sep=14)]}])

# IG 26/12 · cómo empiezo el diseño de producción de una película
g("2026-12-26-diseno-pelicula", [
 {"foto": LS+"concept-sala.webp", "degradado": "claro-arriba", "elementos": [
   L("cómo empiezo", 0.05, 0.05, 104, peso=450, color=V), L("el diseño de", 0.2, "sigue", 104, peso=450, color=V, sep=-20), L("una película", 0.05, "sigue", 116, peso=650, color=V, sep=-20),
   COLS(["*proyectos*\nde autor", "especialidad\nUNAM", "*guárdalo*\npara después"], 0.89, V)]},
 NOTAS("01 · el guion", "Primero se lee,\nluego se marca",
   "Leo el guion completo y lo marco por categorías: props, utilería, personajes. Es un trabajo arduo, pero ahí está todo lo que la historia necesita."),
 {"foto": VM+"planos-escenografia-dorm-alberto-nathaly-habich.png", "elementos": [
   S("**02 · Desglosar todo**", 0.05, 0.03, 54, giro=-2),
   N("las molduras,\nuna por una", 0.33, 0.47, 54, -4, color=V), A([0.33, 0.52], [0.22, 0.6], color=V),
   S("Cada objeto, cada muro, cada detalle anotado.", 0.06, 0.88, 30, giro=2), S("Si no está en el desglose, se te pierde.", 0.06, "sigue", 30, giro=2, sep=2)]},
 {"foto": VM+"2-set.webp", "elementos": [
   S("**03 · Todo cuenta la historia**", 0.04, 0.04, 52, giro=-3),
   S("El color, la época, cada mueble: todo tiene", 0.05, 0.78, 30, giro=2), S("que hacer que el espectador sienta que vivió", 0.05, "sigue", 30, giro=2, sep=2), S("en otro mundo que tú le creaste.", 0.05, "sigue", 30, giro=2, sep=2)]},
 {"foto": LS+"love-simon-sala-cocina.webp", "elementos": [
   NUM("04", 0.06, 0.04), T("La prueba final", 0.06, "sigue", 84, color=V, sep=8),
   P("Al terminar Love, Simon comparé mi libro de arte con la película: estaba muy cerca de lo que pensó su diseñador de producción.", 0.06, "sigue", 34, 0.62, color=V, sep=10),
   N("la casa completa", 0.08, 0.8, 58, -4, color=V), A([0.24, 0.78], [0.38, 0.65], color=V)]},
 CINTA(LS+"moodboard.webp", "felices fiestas", ["desde mi", "mesa de", "dibujo"]),
])

# LinkedIn 28/12 · soy malísima tomando fotos
g("2026-12-28-li-fotos", [FOTO_OSCURA(M+"IMG_1390.webp", "Tómale foto\na tu trabajo", "eso también es\n__tu creación__.")])

# IG 29/12 · las fotos que todo director de arte debería tomar
g("2026-12-29-fotos-portafolio", [
 {"foto": M+"IMG_20260715_200023.webp", "oscurecer": 0.8, "degradado": "abajo", "elementos": [
   L("las fotos que", 0.05, 0.54, 104), L("todo director de arte", 0.05, "sigue", 92, peso=600, sep=-18), L("debería tomar", 0.22, "sigue", 104, sep=-18),
   COLS(["*5 fotos*\nque olvido", "y me\narrepiento", "*guárdalo*\npara después"], 0.9)]},
 FICHA("lo confieso:", "soy malísima con las fotos",
   "Siempre pienso que tengo que grabar, pero estoy de aquí para allá supervisando y se me olvida.",
   ["estas son las que", "sí o sí", "**hay que tomar**."]),
 {"foto": BASE+"billyelliot/4.png", "degradado": "claro-arriba", "elementos": [
   NUM("01", 0.06, 0.04), T("El proceso en 3D", 0.06, "sigue", 84, color=V, sep=8),
   P("Cómo vas armando, cómo vas renderizando. Cuando diseño sola me concentro tanto que me olvido, y es justo lo que la gente quiere ver.", 0.06, "sigue", 33, 0.8, color=V, sep=10)]},
 {"foto": BASE+"betboom-dacha/implementacion1-poster.webp", "degradado": "abajo", "elementos": [
   NUM("02", 0.72, 0.6), T("La construcción", 0.06, 0.7, 88),
   P("El diseño es solo una parte. Donde más tiempo pasas es ejecutando, con montaje, el productor y los asistentes. Esa es la parte rica.", 0.06, "sigue", 33, 0.88, sep=10)]},
 {"foto": M+"IMG_20260601_094114.webp", "degradado": "arriba", "elementos": [
   NUM("03", 0.06, 0.04), T("La pieza que\nencuentras", 0.06, "sigue", 84, sep=8),
   P("Cuando hallo algo en el almacén de utilería, le tomo foto para mandársela al productor. Esas fotos también cuentan tu proceso.", 0.06, "sigue", 33, 0.84, sep=10)]},
 {"foto": M+"IMG_6404.webp", "degradado": "abajo", "elementos": [
   NUM("04", 0.72, 0.6), T("El set en vivo", 0.06, 0.7, 88),
   P("Es la que más me arrepiento de no tener. Los de arte hacemos nuestro trabajo y nos vamos, o estamos detrás pasando props.", 0.06, "sigue", 33, 0.88, sep=10)]},
 {"foto": W_+"0807-1-poster.webp", "degradado": "abajo", "elementos": [
   NUM("05", 0.72, 0.6), T("Tú trabajando", 0.06, 0.7, 88),
   P("No tenía quién me tomara fotos. No es excusa: un trípode lo resolvía. Agarra tu seguridad y muestra lo que haces.", 0.06, "sigue", 33, 0.88, sep=10)]},
])

# IG 30/12 · lo que me enseñaron 3 años
g("2026-12-30-tres-anos", [
 {"foto": BASE+"eliteleague-s1/IMG_20240327_201234.webp", "oscurecer": 0.85, "degradado": "abajo", "elementos": [
   B("¡3 años!", 0.6, 0.08, 46, giro=6, cola=0.15),
   L("lo que me", 0.05, 0.58, 110), L("enseñaron", 0.2, "sigue", 110, sep=-20), L("3 años", 0.05, "sigue", 150, peso=600, sep=-20), COLS(["2024", "2025", "2026"], 0.9)]},
 {"foto": W_+"Wallachia1-poster.webp", "degradado": "abajo", "elementos": [
   T("2024", 0.05, 0.5, 200), S("**Confiar en que yo podía**", 0.06, "sigue", 52, giro=-3, sep=0),
   P("Venía asistiendo a otras directoras creyendo que no podía. Con ESB descubrí que podía crear mundos nuevos: medievales, o una universidad invadida por un monstruo.", 0.06, "sigue", 33, 0.86, sep=14)]},
 {"foto": BASE+"todogood-2025/IMG_20251023_172545_todo-good.webp", "degradado": "abajo", "elementos": [
   N("2025", 0.6, 0.06, 96, -6), T("Dirigir algo\ngrande", 0.06, 0.62, 92),
   P("Descubrí que podía dirigir un equipo grande, y que había gente que confiaba en mí más que yo misma.", 0.06, "sigue", 34, 0.86, sep=10)]},
 {"foto": M+"IMG_20260518_175512.webp", "elementos": [
   S("**2026**", 0.66, 0.05, 80, giro=6), S("**Una máquina de diseñar**", 0.04, 0.5, 56, giro=-16),
   {"t": "notas", "texto": "Diseñar un set nuevo cada día fue un entrenamiento de creatividad que nunca imaginé. Y me confirmó cuánto me apasiona crear algo nuevo siempre.", "x": 0.07, "y": 0.72, "ancho": 0.86, "tam": 32, "giro": 2, "resaltado": "rosa", "color_texto": "blanco"}]},
 FOTO_OSCURA(M+"IMG_1501.webp", "Lo que haría\ndistinto", "creer en mí\n__desde el comienzo__.", "habría llegado más rápido a donde estoy hoy."),
 CINTA(M+"IMG_20260625_171844.webp", "gracias", ["por mirar", "el proceso", "este año"]),
])

# LinkedIn 31/12 · creer en mí
g("2026-12-31-li-creer", [NOTAS("lo que me dejó un proyecto difícil", "Tres cosas\nque aprendí",
   "1. Poner mejores cláusulas.\n2. Protegerme como profesional.\n3. Valorarme mucho más.", foto=M+"IMG_20260624_203403.webp")])
