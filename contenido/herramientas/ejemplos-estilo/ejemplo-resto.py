from helpers import *
# BILLY ELLIOT
s = "2026-12-10-billy-elliot"; f = fotos(s); V = "violeta"
guardar(s, [
 {"foto": f[0], "degradado": "claro-arriba", "elementos": [N("proyecto de autor", 0.06, 0.04, 58, -3, color=V),
   L("cómo reconstruyo", 0.05, 0.1, 104, peso=450, color=V), L("un set de película", 0.12, "sigue", 104, peso=450, color=V, sep=-20), L("en 3D", 0.05, "sigue", 150, peso=600, color=V, sep=-20),
   N("el ring de la peli", 0.5, 0.56, 58, -5), A([0.72, 0.54], [0.86, 0.38]),
   COLS(["Billy\nElliot", "*del fotograma*\nal modelo", "*guárdalo*\npara después"], 0.88, V)]},
 PAGINA_NOTAS("Mira la peli\nen pausa", "01", "Antes de modelar, veo la película escena por escena y guardo cada plano donde sale el gimnasio. Ahí aparecen las alturas, las ventanas y lo que la cámara casi no muestra.", "rubor", V),
 {"foto": f[1], "elementos": [N("los vanos", 0.4, 0.43, 62, -4), A([0.42, 0.47], [0.27, 0.37]),
   NUM("02", 0.06, 0.7), T("Los muros, primero", 0.06, "sigue", 90, color=V, sep=12),
   P("Dibujo alturas y vanos en elevación antes de abrir el 3D. Si la proporción de una ventana está mal, todo el espacio se siente falso.", 0.06, "sigue", 34, 0.88, color=V, sep=10)]},
 {"foto": f[2], "degradado": "claro-arriba", "elementos": [NUM("03", 0.78, 0.03), T("Pieza por pieza", 0.06, 0.1, 96, color=V),
   P("Bancas, sacos, el ring con sus sogas. Un espacio se cree cuando el detalle está.", 0.06, "sigue", 36, 0.6, color=V, sep=10),
   N("hasta las sogas", 0.04, 0.88, 58, -4), A([0.28, 0.86], [0.42, 0.72])]},
 {"foto": f[3], "elementos": [B("¿qué set reconstruyo después?", 0.33, 0.04, 36, giro=5, cola=0.25),
   NUM("04", 0.14, 0.66), T("Camínalo como\nla cámara", 0.14, "sigue", 86, color=V, sep=12),
   P("Recorro el modelo a la altura del lente. Es la prueba final: si se ve como en la peli, funciona.", 0.14, "sigue", 34, 0.78, color=V, sep=10)]},
])
# ESL ONE
s = "2026-12-12-esl-one"; f = fotos(s)
guardar(s, [
 {"foto": f[0], "oscurecer": 0.85, "degradado": "abajo", "elementos": [N("set real", 0.7, 0.56, 62, -5, color="blanco"), C(0.53, 0.41, 0.17, 0.09, color="blanco"),
   L("cómo se lleva", 0.05, 0.6, 96), L("una marca a un set", 0.05, "sigue", 96, peso=600, sep=-16), COLS(["ESL One\nBirmingham", "*identidad*\nde torneo", "*guárdalo*\npara después"], 0.88)]},
 PAGINA_GRANDE("una marca\nno es\nsolo un logo", "(son colores, formas y ritmo)", 0.26, 130),
 {"foto": f[1], "degradado": "arriba", "elementos": [NUM("01", 0.06, 0.04), T("Saca las formas\ndel key art", 0.06, "sigue", 86, sep=10),
   S("Del arte del torneo salen los colores y las formas del set.", 0.06, "sigue", 32, sep=12), S("El logo es lo último que se coloca.", 0.06, "sigue", 32, sep=4),
   N("de aquí sale todo", 0.5, 0.52, 58, -5), A([0.62, 0.52], [0.6, 0.41])]},
 {"foto": f[2], "degradado": "abajo", "elementos": [N("el corazón del set", 0.5, 0.36, 62, -6), A([0.64, 0.44], [0.55, 0.63]),
   NUM("02", 0.06, 0.66), T("La mesa manda", 0.06, "sigue", 96, sep=10), P("Es lo que más sale en cámara. Ahí va la luz y el detalle de marca.", 0.06, "sigue", 34, 0.86, sep=10)]},
 {"foto": f[3], "degradado": "arriba", "elementos": [NUM("03", 0.06, 0.04), T("Diseña para\nla pantalla", 0.06, "sigue", 86, sep=10),
   P("Así lo veía la audiencia. Lo que importa no es cómo se ve el estudio, sino lo que queda en cuadro.", 0.06, "sigue", 34, 0.8, sep=10)]},
 PAGINA_NOTAS("Mi checklist", "antes de llevar una marca a un set", "Colores del key art. Una o dos formas que se repiten. El logo en un solo lugar fuerte. La luz acompañando a la marca, no compitiendo con ella.", "rubor", "violeta"),
])
# DREAMLEAGUE
s = "2026-12-18-dreamleague"; f = fotos(s)
guardar(s, [
 {"foto": f[0], "oscurecer": 0.85, "degradado": "abajo", "elementos": [N("un set de Dota con alma de", 0.06, 0.05, 60, -3), G("brillo", 0.92, 0.12, 50),
   L("late night", 0.05, 0.6, 130, peso=600), L("show", 0.4, "sigue", 130, sep=-24), COLS(["DreamLeague", "*2 temporadas*", "*guárdalo*\npara después"], 0.88)]},
 PAGINA_GRANDE("si no puedes\nexplicar tu set\nen 3 palabras,\nfalta concepto", "(este era: late night show)", 0.24, 104),
 {"foto": f[1], "elementos": [S("**01 · El concepto, en planos**", 0.06, 0.03, 54, giro=-2), N("la tarima, con medidas", 0.32, 0.43, 52, -4, color="violeta"), A([0.5, 0.48], [0.62, 0.53], color="violeta"),
   S("Marquesina, sofá y ciudad de fondo: lo dibujo en planta, tarima, frontal", 0.06, 0.9, 28, giro=2), S("y lateral antes de construir nada.", 0.06, "sigue", 28, giro=2, sep=2)]},
 {"foto": f[2], "degradado": "abajo", "elementos": [N("bombillos en el marco,\ncomo en la tele", 0.05, 0.44, 56, -5), A([0.28, 0.43], [0.33, 0.31]),
   NUM("02", 0.06, 0.66), T("Un detalle que\nlo cuenta todo", 0.06, "sigue", 84, sep=10), P("Temporada 22. Los bombillos dicen \"tele\" sin decir nada.", 0.06, "sigue", 34, 0.8, sep=10)]},
 {"foto": f[3], "degradado": "arriba", "elementos": [NUM("03", 0.06, 0.04), T("Cambia el fondo,\nno todo el set", 0.06, "sigue", 84, sep=10),
   P("Para la temporada 23, la ciudad de noche pasó al fondo. Una segunda temporada no siempre pide empezar de cero.", 0.06, "sigue", 34, 0.82, sep=10), G("rayas", 0.84, 0.5, 60)]},
 {"foto": f[4], "elementos": [S("**Al aire**", 0.05, 0.03, 64, giro=-3), B("¿cuál te gusta más, la 22 o la 23?", 0.42, 0.25, 32, giro=-4, cola=0.15)]},
])
# PGL MAJOR
s = "2026-12-19-pgl-major"; f = fotos(s)
guardar(s, [
 {"foto": f[0], "oscurecer": 0.85, "degradado": "abajo", "elementos": [N("set real", 0.04, 0.6, 62, -5, color="blanco"), C(0.5, 0.34, 0.15, 0.12, color="blanco"),
   L("diseñar para", 0.05, 0.66, 110), L("una sola cámara", 0.05, "sigue", 110, peso=600, sep=-18), COLS(["PGL Major\nCopenhagen", "*un tiro*\nfijo", "*guárdalo*\npara después"], 0.89)]},
 {"fondo": "rubor", "grano": 0.05, "elementos": [N("lo primero que entendí", 0.07, 0.12, 64, -4, color="violeta"),
   T("Con una sola\ncámara, todo\nel set es\nun cuadro.", 0.07, 0.22, 116, color="violeta"), G("subrayado", 0.08, 0.66, 80, x2=0.6, color="violeta"),
   P("Lo que queda fuera no existe. Lo que queda dentro tiene que trabajar.", 0.07, 0.72, 42, 0.84, color="violeta")]},
 {"foto": f[1], "degradado": "arriba", "elementos": [NUM("01", 0.06, 0.03), T("Todo mira\nhacia un tiro", 0.06, "sigue", 74, sep=10), G("subrayado", 0.07, 0.25, 70, x2=0.5),
   S("papel tapiz gráfico, mesa con marca", 0.06, 0.8, 34, giro=-2), S("y **nada que distraiga**", 0.06, "sigue", 34, giro=-2, sep=4)]},
 PAGINA_NOTAS("Antes de\ndiseñar", "02 · cuatro preguntas", "¿Dónde está el lente? ¿A qué altura? ¿Qué entra detrás de los comentaristas? ¿Qué sobra?"),
 {"foto": f[2], "elementos": [NUM("03", 0.06, 0.7), T("Compruébalo en pantalla", 0.06, "sigue", 76, sep=10), N("así lo veía la audiencia", 0.06, "sigue", 56, -3, color="blanco"), G("corazon", 0.86, 0.9, 60)]},
])
# VIEJA MORALIDAD
s = "2026-12-22-vieja-moralidad"; f = fotos(s)
guardar(s, [
 {"foto": f[0], "oscurecer": 0.85, "degradado": "abajo", "elementos": [N("proyecto de autor", 0.06, 0.05, 58, -3), N("la luz manda", 0.08, 0.32, 62, -6), A([0.3, 0.36], [0.52, 0.42]),
   L("así empieza", 0.05, 0.58, 104), L("el diseño de", 0.12, "sigue", 104, sep=-18), L("una película", 0.05, "sigue", 104, peso=600, sep=-18), COLS(["Vieja\nMoralidad", "*diseño de*\nproducción", "*guárdalo*\npara después"], 0.89)]},
 {"foto": f[1], "elementos": [G("brillo", 0.95, 0.27, 50), NUM("01", 0.05, 0.56), T("Primero,\nla historia", 0.05, "sigue", 90, sep=10),
   S("El moodboard no es decoración: define tono,", 0.05, "sigue", 30, sep=12), S("época y personajes. Cada imagen responde", 0.05, "sigue", 30, sep=2), S("a quién vive ahí.", 0.05, "sigue", 30, sep=2)]},
 PAGINA_GRANDE("un espacio\nes un\npersonaje\nmás", "(¿quién vive aquí y qué esconde?)", 0.22, 130),
 {"foto": f[2], "elementos": [S("**02 · El cuarto de Alberto**", 0.05, 0.03, 54, giro=-2), N("las molduras,\nuna por una", 0.33, 0.47, 54, -4), A([0.33, 0.52], [0.22, 0.6]),
   S("Las molduras dicen la época antes que los muebles.", 0.06, 0.92, 30, giro=2)]},
 {"foto": f[3], "elementos": [S("**03 · El baño cuenta la época**", 0.04, 0.04, 54, giro=-3), S("tina de patas, azulejos y papel tapiz: tres decisiones", 0.05, "sigue", 30, giro=-3, sep=6), C(0.4, 0.87, 0.14, 0.05),
   B("guárdalo si estudias dirección de arte", 0.28, 0.34, 30, giro=5, cola=0.5)]},
])
# MCDR DUMP (solo portada + página)
s = "2026-12-23-mcdr-dump"; d = base(s)
lam = d["laminas"]
lam[0] = {"foto": lam[0]["foto"], "oscurecer": 0.85, "degradado": "abajo", "elementos": [N("dump", 0.06, 0.05, 66, -5), G("estrella", 0.88, 0.1, 50), G("brillo", 0.12, 0.3, 50),
   L("mi dump de", 0.05, 0.62, 100), L("Me Caigo de Risa", 0.05, "sigue", 104, peso=600, sep=-16), COLS(["*algunos de*\nlos 65 sets", "temporada\n2026", "*desliza*"], 0.89)]}
guardar(s, lam)
# LOVE SIMON
s = "2026-12-26-love-simon"; f = fotos(s)
guardar(s, [
 {"foto": f[0], "elementos": [N("felices fiestas", 0.5, 0.1, 60, -4, color=V), A([0.52, 0.16], [0.45, 0.2], color=V),
   N("propuesta de diseño de producción", 0.06, 0.44, 54, -3, color=V), S("**una casa para**", 0.06, 0.53, 74, giro=-2), S("**un personaje**", 0.1, "sigue", 74, giro=-2, sep=4),
   COLS(["Love,\nSimon", "*sala*\ny cocina", "*guárdalo*\npara después"], 0.89, V)]},
 {"foto": f[1], "elementos": [NUM("01", 0.05, 0.03), S("**Empieza por el personaje**", 0.05, "sigue", 54, giro=-2, sep=8), N("los mails de Simon", 0.5, 0.47, 58, -5), A([0.55, 0.53], [0.47, 0.64]),
   S("Un adolescente con un secreto: su casa tenía que sentirse cálida y segura.", 0.05, 0.92, 28, giro=2)]},
 PAGINA_NOTAS("Antes de diseñar\nuna casa", "02 · lo que me pregunto", "¿Quién vive aquí? ¿Qué ve la cámara primero? ¿Qué se siente distinto en Navidad?", "rubor", V),
 {"foto": f[2], "elementos": [NUM("03", 0.06, 0.04), T("Cada muro,\ncon su medida", 0.06, "sigue", 90, color=V, sep=10),
   P("La casa completa en 3D y con medidas reales, lista para construirse.", 0.06, "sigue", 34, 0.7, color=V, sep=10), N("la casa completa", 0.08, 0.8, 58, -4), A([0.24, 0.78], [0.38, 0.65])]},
])
# RECUENTO
s = "2026-12-30-recuento"; f = fotos(s)
guardar(s, [
 {"foto": f[0], "oscurecer": 0.85, "degradado": "abajo", "elementos": [B("¡3 años!", 0.6, 0.08, 46, giro=6, cola=0.15),
   L("lo que me", 0.05, 0.58, 110), L("enseñaron", 0.2, "sigue", 110, sep=-20), L("3 años", 0.05, "sigue", 150, peso=600, sep=-20), COLS(["2024", "2025", "2026"], 0.9)]},
 {"foto": f[1], "degradado": "abajo", "elementos": [T("2024", 0.05, 0.52, 200), S("**Esports**", 0.06, "sigue", 60, giro=-3, sep=0),
   P("El set se mira en todo el mundo, en pantallas chicas. Aprendí que cada detalle tiene que leerse a la primera.", 0.06, "sigue", 34, 0.82, sep=14)]},
 {"foto": f[2], "degradado": "abajo", "elementos": [N("2025", 0.6, 0.06, 90, -6), C(0.3, 0.45, 0.17, 0.08),
   T("Streaming", 0.05, 0.72, 104), P("De una casa de tres pisos a un estudio. Aprendí a transformar lo que ya existe en vez de empezar de cero.", 0.06, "sigue", 33, 0.86, sep=10)]},
 {"foto": f[3], "degradado": "abajo", "elementos": [T("2025", 0.05, 0.56, 190), S("**La Mula**", 0.06, "sigue", 60, giro=3, sep=0),
   P("Un estudio dentro de una oficina. El espacio pone límites; el diseño decide qué hacer con ellos.", 0.06, "sigue", 34, 0.84, sep=14)]},
 {"foto": f[4], "elementos": [S("**2026**", 0.66, 0.05, 80, giro=6), S("**Tele diaria**", 0.04, 0.58, 70, giro=-16),
   {"t": "notas", "texto": "Más de 65 sets, uno por episodio. Aprendí que el proceso es lo que te salva cuando no hay tiempo.", "x": 0.07, "y": 0.72, "ancho": 0.86, "tam": 31, "giro": 2}]},
 PAGINA_NOTAS("Lo que me llevo", "en tres líneas", "1. Diseña para la cámara, no para el estudio.\n2. Arma el proceso antes de que lo necesites.\n3. Fotografía todo: es tu portafolio.", "violeta", "blanco"),
 {"foto": f[5], "degradado": "abajo", "elementos": [N("nos vemos en", 0.3, 0.68, 70, -3), T("2027", 0.05, "sigue", 200, align="center", ancho=0.9), G("corazon", 0.85, 0.7, 64), G("brillo", 0.13, 0.75, 50)]},
])
