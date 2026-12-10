#!/usr/bin/env python3
"""Genera el blog de nathalyhabich.me.

Fuente: blog/_articulos/AAAA-MM-DD-slug.md (cabecera entre --- con clave: valor, cuerpo en Markdown).
Genera: blog/<slug>/index.html, blog/index.html, blog/feed.xml (RSS para Pinterest y lectores)
y la imagen para Pinterest (2:3) en contenido/blog/<slug>-pin.jpg si no existe.
El encabezado y el pie se copian de studio/index.html para que el blog se vea igual que la web.

Uso: python3 scripts/build_blog.py   (después: python3 scripts/generate_sitemap.py si existe)
"""
from __future__ import annotations

import html
import json
import re
import sys
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path

import markdown

RAIZ = Path(__file__).resolve().parents[1]
BASE = "https://nathalyhabich.me"
# /contenido no se publica en la web (límite de 1 GB de GitHub Pages): sus archivos se sirven desde GitHub.
RAW = "https://raw.githubusercontent.com/nhabi/nathalyhabich/main"


def url_abs(ruta: str) -> str:
    if ruta.startswith("http"):
        return ruta
    return (RAW if ruta.startswith("/contenido/") else BASE) + ruta


def fijar_contenido(texto: str) -> str:
    return texto.replace('src="/contenido/', f'src="{RAW}/contenido/')
FUENTES = RAIZ / "blog" / "_articulos"
# Comentarios con Cusdis (cusdis.com). Pega aquí el App ID cuando exista la cuenta; vacío = sin comentarios.
CUSDIS_APP_ID = ""

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]


def leer_articulo(ruta: Path) -> dict:
    texto = ruta.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", texto, re.S)
    if not m:
        sys.exit(f"Falta la cabecera --- en {ruta.name}")
    datos = {}
    for linea in m.group(1).splitlines():
        if ":" in linea:
            k, v = linea.split(":", 1)
            datos[k.strip()] = v.strip()
    for clave in ("titulo", "slug", "fecha", "descripcion", "portada"):
        if not datos.get(clave):
            sys.exit(f"Falta '{clave}' en {ruta.name}")
    datos["cuerpo_html"] = markdown.markdown(m.group(2), extensions=["extra", "sane_lists"])
    datos["fecha_dt"] = datetime.strptime(datos["fecha"], "%Y-%m-%d").replace(hour=12, tzinfo=timezone.utc)
    datos.setdefault("actualizado", datos["fecha"])
    datos.setdefault("portada_alt", datos["titulo"])
    datos["borrador"] = datos.get("borrador", "no").lower() in ("si", "sí", "true", "yes")
    return datos


def fecha_larga(iso: str) -> str:
    d = datetime.strptime(iso, "%Y-%m-%d")
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def bloques_plantilla() -> tuple[str, str, str]:
    fuente = (RAIZ / "studio" / "index.html").read_text(encoding="utf-8")
    gtag = re.search(r"(<!-- Google tag.*?</script>\s*<script>.*?</script>)", fuente, re.S).group(1)
    enc = re.search(r"(<!-- nh:encabezado -->.*?<!-- /nh:encabezado -->)", fuente, re.S).group(1)
    pie = re.search(r"(<!-- nh:pie -->.*?<!-- /nh:whatsapp -->)", fuente, re.S).group(1)
    enc = enc.replace(' aria-current="page"', "")
    enc = re.sub(r'<li><a href="/blog/">Blog</a></li>', '<li><a href="/blog/" aria-current="page">Blog</a></li>', enc)
    enc = enc.replace('href="/studio/" hreflang="es"', 'href="/blog/" hreflang="es"')
    enc = enc.replace('href="/en/studio/" hreflang="en"', 'href="/en/" hreflang="en"')
    return gtag, enc, pie


def cabeza(gtag: str, titulo: str, descripcion: str, canonica: str, imagen: str, extra: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  {gtag}
  <title>{html.escape(titulo)}</title>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(descripcion)}">
  <link rel="icon" href="/images/favicon1.png" type="image/png">
  <link rel="canonical" href="{canonica}">
  <link rel="alternate" type="application/rss+xml" title="Blog de Nathaly Habich" href="{BASE}/blog/feed.xml">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{html.escape(titulo)}">
  <meta property="og:description" content="{html.escape(descripcion)}">
  <meta property="og:url" content="{canonica}">
  <meta property="og:image" content="{url_abs(imagen)}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;500&family=Jost:wght@400;500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/nh.css">
  <link rel="stylesheet" href="/blog/blog.css">
  {extra}
</head>
<body class="nh">
"""


def etiquetas(a: dict) -> list[str]:
    return [e.strip() for e in a.get("etiquetas", "").split(",") if e.strip()]


def slug_tema(t: str) -> str:
    import unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def bloque_compartir(a: dict, url: str) -> str:
    from urllib.parse import quote
    u = quote(url, safe="")
    t = quote(a["titulo"], safe="")
    img = quote(url_abs(a.get("pin") or a["portada"]), safe="")
    enlaces = [
        ("WhatsApp", f"https://api.whatsapp.com/send?text={t}%20{u}"),
        ("LinkedIn", f"https://www.linkedin.com/sharing/share-offsite/?url={u}"),
        ("Pinterest", f"https://www.pinterest.com/pin/create/button/?url={u}&media={img}&description={t}"),
        ("Facebook", f"https://www.facebook.com/sharer/sharer.php?u={u}"),
        ("X", f"https://twitter.com/intent/tweet?url={u}&text={t}"),
    ]
    botones = "".join(f'<a class="blog-compartir__boton" href="{h}" target="_blank" rel="noopener">{n}</a>' for n, h in enlaces)
    return f"""<div class="blog-compartir">
          <span class="blog-compartir__titulo">Compártelo</span>
          {botones}<button class="blog-compartir__boton" type="button" data-copiar="{url}">Copiar enlace</button>
        </div>"""


SCRIPT_COMPARTIR = """<script>
document.querySelectorAll('[data-copiar]').forEach(function(b){b.addEventListener('click',function(){
  var u=b.getAttribute('data-copiar');
  if(navigator.share){navigator.share({title:document.title,url:u}).catch(function(){});return;}
  if(navigator.clipboard){navigator.clipboard.writeText(u).then(function(){b.textContent='¡Enlace copiado!';setTimeout(function(){b.textContent='Copiar enlace'},2000)});}
});});
</script>"""


def bloque_comentarios(a: dict, url: str) -> str:
    if not CUSDIS_APP_ID:
        return ""
    return f"""<section class="blog-comentarios">
          <h2>Comentarios</h2>
          <p>¿Te pasó algo parecido en un set? Cuéntamelo aquí. Los comentarios se publican después de revisarlos.</p>
          <div id="cusdis_thread" data-host="https://cusdis.com" data-app-id="{CUSDIS_APP_ID}" data-page-id="{a['slug']}" data-page-url="{url}" data-page-title="{html.escape(a['titulo'])}" data-theme="light"></div>
          <script async defer src="https://cusdis.com/js/cusdis.es.js"></script>
          <script async defer src="https://cusdis.com/js/widget/lang/es.js"></script>
        </section>"""


def pagina_articulo(a: dict, gtag: str, enc: str, pie: str) -> str:
    url = f"{BASE}/blog/{a['slug']}/"
    ld = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": a["titulo"],
        "description": a["descripcion"],
        "image": url_abs(a["portada"]),
        "datePublished": a["fecha"],
        "dateModified": a["actualizado"],
        "inLanguage": "es",
        "keywords": ", ".join(etiquetas(a)),
        "mainEntityOfPage": url,
        "author": {"@type": "Person", "name": "Nathaly Habich",
                   "jobTitle": "Directora de arte y diseñadora de producción",
                   "url": f"{BASE}/studio/"},
        "publisher": {"@type": "Organization", "name": "Nathaly Habich Studio", "url": BASE},
    }
    tags_meta = "".join(f'<meta property="article:tag" content="{html.escape(e)}">' for e in etiquetas(a))
    extra = (f'<meta name="keywords" content="{html.escape(", ".join(etiquetas(a)))}">'
             f'<meta property="article:published_time" content="{a["fecha"]}">{tags_meta}'
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    actualizado = ""
    if a["actualizado"] != a["fecha"]:
        actualizado = f" · Actualizado el {fecha_larga(a['actualizado'])}"
    return cabeza(gtag, f"{a['titulo']} — Nathaly Habich", a["descripcion"], url, a["portada"], extra) + f"""  {enc}

  <main>
    <article class="seccion blog-articulo">
      <div class="contenedor">
        <p class="blog-migas"><a href="/blog/">Blog</a> <span aria-hidden="true">/</span> {html.escape(a.get('antetitulo') or fecha_larga(a['fecha']))}</p>
        <h1 class="blog-titulo">{html.escape(a['titulo'])}</h1>
        {('<p class="blog-bajada">' + html.escape(a['bajada']) + '</p>') if a.get('bajada') else ''}
        <p class="blog-autora">Por <a href="/studio/">Nathaly Habich</a>, directora de arte y diseñadora de producción · {fecha_larga(a['fecha'])}{actualizado}</p>
      </div>
      <figure class="blog-portada"><img src="{a['portada']}" alt="{html.escape(a['portada_alt'])}" decoding="async">{('<figcaption>' + html.escape(a['portada_credito']) + '</figcaption>') if a.get('portada_credito') else ''}</figure>
      <div class="contenedor">
        <div class="blog-cuerpo">
{a['cuerpo_html']}
        </div>
        <ul class="blog-temas" aria-label="Temas">{"".join(f'<li><a href="/blog/?tema={slug_tema(e)}">{html.escape(e)}</a></li>' for e in etiquetas(a))}</ul>
        {bloque_compartir(a, url)}
        <aside class="blog-firma">
          <img src="/nh1.webp" alt="Nathaly Habich" width="96" height="96" loading="lazy">
          <p><strong>Nathaly Habich</strong> es arquitecta de interiores y directora de arte. Diseña sets, estudios y espacios para cámara: televisión, streaming, esports y experiencias de marca, desde Lima para todo el Perú. <a href="/studio/">Conoce el estudio</a>.</p>
        </aside>
        {bloque_comentarios(a, url)}
        <p class="blog-volver"><a class="boton" href="/blog/">Más artículos</a></p>
      </div>
    </article>
  </main>

  {pie}

  <script src="/js/nh.js" defer></script>
  {SCRIPT_COMPARTIR}
</body>
</html>
"""


def pagina_indice(arts: list[dict], gtag: str, enc: str, pie: str) -> str:
    desc = "Blog de Nathaly Habich: cómo se diseña y se produce un set para televisión, streaming, esports y eventos, contado desde adentro."
    tarjetas = []
    for a in arts:
        temas = " ".join(slug_tema(e) for e in etiquetas(a))
        tarjetas.append(f"""        <li class="blog-tarjeta" data-temas="{temas}">
          <a href="/blog/{a['slug']}/">
            <img src="{a['portada']}" alt="{html.escape(a['portada_alt'])}" loading="lazy" decoding="async">
            <span class="blog-tarjeta__fecha">{html.escape(a.get('antetitulo') or fecha_larga(a['fecha']))}</span>
            <span class="blog-tarjeta__titulo">{html.escape(a['titulo'])}</span>
            <span class="blog-tarjeta__resumen">{html.escape(a.get('bajada') or a['descripcion'])}</span>
          </a>
        </li>""")
    lista = "\n".join(tarjetas) or '        <li class="blog-vacio">Muy pronto, el primer artículo.</li>'
    return cabeza(gtag, "Blog — Nathaly Habich", desc, f"{BASE}/blog/", arts[0]["portada"] if arts else "/nh1.webp") + f"""  {enc}

  <main>
    <section class="seccion">
      <div class="contenedor">
        <h1 class="titulo-barra"><strong>Blog</strong><span>Diseño para cámara</span></h1>
        <p class="blog-intro">Lo que aprendo diseñando sets, estudios y escenarios para televisión, streaming, esports y marcas, contado desde adentro.</p>
        <p class="blog-filtro" hidden>Mostrando artículos sobre <strong></strong> · <a href="/blog/">ver todos</a></p>
        <ul class="blog-lista">
{lista}
        </ul>
      </div>
    </section>
  </main>

  {pie}

  <script src="/js/nh.js" defer></script>
  <script>
  (function(){{var t=new URLSearchParams(location.search).get('tema');if(!t)return;
  var n=0;document.querySelectorAll('.blog-tarjeta').forEach(function(li){{var ok=(' '+li.dataset.temas+' ').indexOf(' '+t+' ')>-1;li.hidden=!ok;if(ok)n++;}});
  var f=document.querySelector('.blog-filtro');f.hidden=false;f.querySelector('strong').textContent=t.replace(/-/g,' ');}})();
  </script>
</body>
</html>
"""


def feed(arts: list[dict]) -> str:
    ahora = format_datetime(datetime.now(timezone.utc))
    items = []
    for a in arts:
        url = f"{BASE}/blog/{a['slug']}/"
        imagen = a.get("pin") or a["portada"]
        tipo = "image/jpeg" if imagen.lower().endswith((".jpg", ".jpeg")) else "image/webp"
        cuerpo = f'<p><img src="{url_abs(imagen)}" alt="{html.escape(a["titulo"])}"></p><p>{html.escape(a["descripcion"])}</p>'
        items.append(f"""    <item>
      <title>{html.escape(a['titulo'])}</title>
      <link>{url}</link>
      <guid isPermaLink="true">{url}</guid>
      <pubDate>{format_datetime(a['fecha_dt'])}</pubDate>
      <description><![CDATA[{cuerpo}]]></description>
      <enclosure url="{url_abs(imagen)}" type="{tipo}" length="0"/>
      <media:content url="{url_abs(imagen)}" medium="image"/>
    </item>""")
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>Blog de Nathaly Habich · Diseño para cámara</title>
    <link>{BASE}/blog/</link>
    <atom:link href="{BASE}/blog/feed.xml" rel="self" type="application/rss+xml"/>
    <description>Cómo se diseña y se produce un set para televisión, streaming, esports y eventos.</description>
    <language>es</language>
    <lastBuildDate>{ahora}</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>
"""


def imagen_pin(a: dict) -> None:
    """Crea la imagen 1000x1500 para Pinterest si el artículo la pide y no existe."""
    if not a.get("pin"):
        return
    destino = RAIZ / a["pin"].lstrip("/")
    if destino.exists():
        return
    from PIL import Image, ImageDraw, ImageFont
    foto = Image.open(RAIZ / a["portada"].lstrip("/")).convert("RGB")
    W, H, banda = 1000, 1500, 520
    alto_foto = H - banda
    escala = max(W / foto.width, alto_foto / foto.height)
    foto = foto.resize((round(foto.width * escala), round(foto.height * escala)), Image.LANCZOS)
    x = (foto.width - W) // 2
    y = (foto.height - alto_foto) // 2
    lienzo = Image.new("RGB", (W, H), (61, 49, 131))
    lienzo.paste(foto.crop((x, y, x + W, y + alto_foto)), (0, 0))
    d = ImageDraw.Draw(lienzo)
    d.rectangle([0, alto_foto, W, alto_foto + 10], fill=(238, 63, 117))
    fuente = RAIZ / "contenido" / "herramientas" / "fuentes" / "Jost.ttf"
    tam = 60
    while True:
        f = ImageFont.truetype(str(fuente), tam)
        try:
            f.set_variation_by_axes([700])
        except Exception:
            pass
        palabras, lineas, linea = a["titulo"].split(), [], ""
        for p in palabras:
            prueba = (linea + " " + p).strip()
            if d.textlength(prueba, font=f) <= W - 120:
                linea = prueba
            else:
                lineas.append(linea)
                linea = p
        lineas.append(linea)
        if len(lineas) * tam * 1.2 <= banda - 170 or tam <= 34:
            break
        tam -= 4
    yy = alto_foto + 60
    for l in lineas:
        d.text((60, yy), l, font=f, fill=(255, 255, 255))
        yy += int(tam * 1.2)
    fp = ImageFont.truetype(str(RAIZ / "contenido" / "herramientas" / "fuentes" / "Inter.ttf"), 30)
    d.text((60, H - 80), "nathalyhabich.me/blog", font=fp, fill=(238, 63, 117))
    destino.parent.mkdir(parents=True, exist_ok=True)
    lienzo.save(destino, "JPEG", quality=86)


def actualizar_sitemap(arts: list[dict]) -> None:
    """Agrega o actualiza las URLs del blog en sitemap.xml sin tocar las demás."""
    ruta = RAIZ / "sitemap.xml"
    if not ruta.exists():
        return
    texto = ruta.read_text(encoding="utf-8")
    texto = re.sub(r"  <url>\n    <loc>https://nathalyhabich\.me/blog/[^<]*</loc>\n    <lastmod>[^<]*</lastmod>\n  </url>\n", "", texto)
    urls = [("/blog/", arts[0]["actualizado"] if arts else datetime.now().strftime("%Y-%m-%d"))]
    urls += [(f"/blog/{a['slug']}/", a["actualizado"]) for a in arts]
    bloque = "".join(f"  <url>\n    <loc>{BASE}{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>\n" for u, d in urls)
    texto = texto.replace("</urlset>", bloque + "</urlset>")
    ruta.write_text(texto, encoding="utf-8")


def main() -> None:
    arts = [leer_articulo(r) for r in sorted(FUENTES.glob("*.md"))]
    arts = [a for a in arts if not a["borrador"]]
    arts.sort(key=lambda a: a["fecha"], reverse=True)
    gtag, enc, pie = bloques_plantilla()
    for a in arts:
        carpeta = RAIZ / "blog" / a["slug"]
        carpeta.mkdir(parents=True, exist_ok=True)
        (carpeta / "index.html").write_text(fijar_contenido(pagina_articulo(a, gtag, enc, pie)), encoding="utf-8")
        imagen_pin(a)
    (RAIZ / "blog" / "index.html").write_text(fijar_contenido(pagina_indice(arts, gtag, enc, pie)), encoding="utf-8")
    (RAIZ / "blog" / "feed.xml").write_text(feed(arts), encoding="utf-8")
    actualizar_sitemap(arts)
    print(f"Blog generado: {len(arts)} artículo(s).")


if __name__ == "__main__":
    main()
