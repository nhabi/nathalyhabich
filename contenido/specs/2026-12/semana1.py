import json
from helpers import *
R = "https://raw.githubusercontent.com/nhabi/nathalyhabich/main/images/direccion-de-arte/mecaigoderisa-peru-2026/"
BASE = "https://raw.githubusercontent.com/nhabi/nathalyhabich/main/images/direccion-de-arte/"
V = "violeta"
def g(slug, lam): json.dump({"slug": slug, "laminas": lam}, open(slug + ".json", "w"), ensure_ascii=False, indent=1)

# LinkedIn 09/12: una imagen editada (ficha)
g("2026-12-09-li-sin-guion", [FICHA("lo que aprendí", "trabajando sin guion",
   "Si en el guion piden una botella de vino y en utilería solo hay cerveza, pues será de cerveza.",
   ["lo que me salva es **avisar**:", "a guion, a producción", "y a **construcción**."])])

# IG 10/12: lo que le diría a alguien nuevo
g("2026-12-10-primera-semana", [
 {"foto": R+"IMG_20260624_203403.webp", "oscurecer": 0.78, "degradado": "abajo", "elementos": [
   L("lo que le diría", 0.05, 0.05, 104), L("a quien entra", 0.2, "sigue", 104, sep=-20), L("a dirigir arte", 0.05, "sigue", 104, peso=600, sep=-20), L("en tele diaria", 0.2, "sigue", 104, sep=-20),
   COLS(["*4 cosas*\nque aprendí", "Me Caigo\nde Risa", "*guárdalo*\npara después"], 0.87)]},
 {"foto": R+"IMG_20260601_094119.webp", "degradado": "arriba", "elementos": [
   NUM("01", 0.06, 0.04), T("Pide una semana\nde adaptación", 0.06, "sigue", 86, sep=10),
   P("A mí me tomó semana y media agarrar el ritmo, y al principio pensé que no lo iba a lograr. Pídela antes de entrar: mientras aprendes, el equipo sigue resolviendo como siempre.", 0.06, "sigue", 34, 0.84, sep=12),
   G("brillo", 0.7, 0.42, 60)]},
 {"foto": R+"IMG_20260518_175512.webp", "degradado": "arriba", "elementos": [
   NUM("02", 0.06, 0.04), T("No prometas ponerte\nal día en 3 días", 0.06, "sigue", 78, sep=10),
   N("el equipo que ya\nvenía resolviendo", 0.04, 0.34, 54, -5, color="blanco"), A([0.36, 0.42], [0.5, 0.44], color="blanco"),
   S("Mi primer error: creer que me pondría al día rápido.", 0.05, 0.82, 30, giro=2), S("Lo que funcionó: confiar en el equipo", 0.05, "sigue", 30, giro=2, sep=2), S("y adelantarme a la semana siguiente.", 0.05, "sigue", 30, giro=2, sep=2)]},
 NOTAS("03 · el primer día", "Lo que\npregunto",
   "¿Quién aprueba los diseños?\n¿Quién es mi productor de arte?\n¿Quién compra y quién construye?\n¿Hay proveedores externos o del canal?\n¿Cuánto tiempo hay para montaje, desmontaje y preproducción?\n¿En cuánto llega el guion?"),
 {"foto": R+"IMG_8347.webp", "degradado": "abajo", "elementos": [
   B("¿por qué se demora?", 0.3, 0.06, 40, giro=-5, cola=0.12),
   NUM("04", 0.72, 0.6), T("No te lo tomes\npersonal", 0.06, 0.68, 90),
   P("Cuando algo no avanza, casi nunca es contra ti: detrás hay una cadena de aprobaciones. Antes de molestarte, siéntate a conversar y pregunta por qué.", 0.06, "sigue", 34, 0.88, sep=12)]},
 CINTA(R+"IMG_1390.webp", "guárdalo", ["para tu", "primera", "semana"]),
])

# IG 12/12: podcast con poco presupuesto
g("2026-12-12-podcast-presupuesto", [
 {"foto": BASE+"todogood-2025/todogood-final.webp", "oscurecer": 0.6, "degradado": "abajo", "elementos": [
   L("cómo mejorar", 0.05, 0.56, 104), L("el set de tu podcast", 0.05, "sigue", 96, peso=600, sep=-18), L("con poca plata", 0.2, "sigue", 104, sep=-18),
   COLS(["*5 ideas*\nbaratas", "sin vinil\nimpreso", "*guárdalo*\npara después"], 0.89)]},
 FICHA("lo primero:", "fuera los viniles",
   "Un vinil impreso se ve plano, y en cámara lo plano es lo peor que te puede pasar.",
   ["la cámara te regala", "la oportunidad de jugar", "con **capas de profundidad**."]),
 {"foto": BASE+"lamula-2025/27_resultado.webp", "degradado": "abajo", "elementos": [
   NUM("01", 0.06, 0.62), T("Mínimo 3 capas", 0.06, "sigue", 96, sep=8),
   P("Algo a 1 metro, algo a 1,10 y algo a 1,15. ¿No hay paredes? Un mueble, una planta o una pared falsa también crean profundidad.", 0.06, "sigue", 34, 0.86, sep=10),
   S("**capa 3**", 0.03, 0.03, 40, giro=-4), A([0.1, 0.08], [0.12, 0.15], color="violeta"),
   S("**capa 2**", 0.74, 0.03, 40, giro=4), A([0.8, 0.08], [0.72, 0.19], color="violeta"),
   S("**capa 1**", 0.74, 0.46, 40, giro=-3), A([0.78, 0.51], [0.62, 0.57], color="blanco")]},
 {"foto": BASE+"todogood-2025/IMG_20251023_172545_todo-good.webp", "degradado": "arriba", "elementos": [
   NUM("02", 0.06, 0.04), T("Luces atrás,\na distintas alturas", 0.06, "sigue", 80, sep=10),
   P("Una lámpara baja y otra alta, en colores que hablen de tu marca. ¿LED? Que sea potente: la luz que te ilumina adelante apaga la de atrás.", 0.06, "sigue", 33, 0.84, sep=10),
   S("**sin plata: graba con luz natural**", 0.08, 0.88, 36, giro=-3)]},
 NOTAS("03 · podcast de misterio", "Objetos\ncon razón",
   "El combo plantita, librito y adorno lo tiene todo el mundo. Si tu podcast es de misterio: una pistola, un mapa de seguimiento policial y una persiana caída. Que parezca la oficina de un espía.",
   foto=BASE+"canalya-2025/iso1.webp"),
 {"foto": BASE+"lamula-2025/IMG_20250104_112744.webp", "degradado": "abajo", "elementos": [
   B("¿por qué está ese cuadro ahí?", 0.06, 0.08, 38, giro=4, cola=0.7),
   NUM("04", 0.06, 0.62), T("Que todo tenga\nuna razón", 0.06, "sigue", 90, sep=10),
   P("Todo lo que está detrás de ti debería contar algo de tu concepto. Si no sabes por qué está ahí, sobra.", 0.06, "sigue", 34, 0.86, sep=10), N("guárdalo si grabas en tu sala", 0.06, "sigue", 50, -2, color="blanco")]},
])
