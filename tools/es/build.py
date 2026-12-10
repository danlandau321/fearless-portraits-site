# -*- coding: utf-8 -*-
"""Builds the Spanish edition pages in /es from tools/es/book.py and tools/es/chapters/*.txt.

Run from the repo root:  python3 tools/es/build.py
No extra installs needed. Pictures come from tools/es/make_images.py.

Chapter text files (tools/es/chapters/<slug>.txt):
    quote: «...»            the opening quote
    by: Name                who said it
    role: ...               the line under her name (repeat for more lines)
    artwork: ...            the note about the drawing
    ---
    Body text. Blank line between paragraphs.
    > starts an indented quote or letter;  * * * is a scene break;  - starts a list item;
    ## is a subheading;  *word* is italics;  **word** is bold.

The chapter files and _book.json are written by import_manuscript.py from the Word manuscript.
"""
import os, re, sys, html, json, struct, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from book import SECTIONS, HERO_TEXT, BOOK_TITLE

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "es")
E = html.escape

HEAD = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>{title}</title>
<link rel="icon" type="image/png" href="{up}../images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;900&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap">
<link rel="stylesheet" href="{up}es.css?v={v}">
</head>
<body class="{body}">
"""
VERSION = "10"

def jpeg_size(path):
    with open(path, "rb") as f:
        f.read(2)
        while True:
            b = f.read(1)
            while b and b != b"\xff": b = f.read(1)
            while b == b"\xff": b = f.read(1)
            if b[0] in (0xC0, 0xC1, 0xC2):
                f.read(3); h, w = struct.unpack(">HH", f.read(4)); return w, h
            f.read(struct.unpack(">H", f.read(2))[0] - 2)

def inline(s):
    s = E(s, quote=False)
    s = re.sub(r"\*\*(\S(?:.*?\S)?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\*(\S(?:[^*]*\S)?)\*", r"<em>\1</em>", s)

def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def read_chapter(slug):
    path = os.path.join(HERE, "chapters", slug + ".txt")
    if not os.path.exists(path):
        return None
    head, _, body = open(path, encoding="utf-8").read().partition("\n---\n")
    meta = {"role": []}
    for line in head.splitlines():
        if ":" in line:
            k, v = line.split(":", 1); k, v = k.strip().lower(), v.strip()
            if k == "role": meta["role"].append(v)
            else: meta[k] = v
    out, quote, items = [], [], []
    def flush():
        if quote:
            out.append("<blockquote>" + "".join("<p>%s</p>" % inline(q) for q in quote) + "</blockquote>"); quote.clear()
        if items:
            out.append("<ul>" + "".join("<li>%s</li>" % inline(q) for q in items) + "</ul>"); items.clear()
    for para in re.split(r"\n\s*\n", body.strip()):
        para = " ".join(l.strip() for l in para.splitlines()).strip()
        if not para: continue
        if para.startswith(">"):
            if items: flush()
            quote.append(para.lstrip("> ").strip()); continue
        if para.startswith("- "):
            if quote: flush()
            items.append(para[2:].strip()); continue
        flush()
        if re.fullmatch(r"(\*\s*){3}", para + " "):
            out.append('<hr class="break">')
        elif para.startswith("## "):
            out.append("<h2>%s</h2>" % inline(para[3:]))
        else:
            out.append("<p>%s</p>" % inline(para))
    flush()
    meta["body"] = "\n".join(out)
    return meta

def opening_html(ch):
    epi = '<blockquote class="epigraph"><p>%s</p></blockquote>' % inline(ch["quote"]) if ch.get("quote") else ""
    who = ""
    if ch.get("by") or ch["role"]:
        who = '<p class="who">%s%s</p>' % (
            "<strong>%s</strong>" % inline(ch["by"]) if ch.get("by") else "",
            "".join("<span>%s</span>" % inline(r) for r in ch["role"]))
    return epi + who

def tile(p, prefix):
    return ('<a class="tile" href="{pre}{slug}/"><span class="frame"><img src="{pre}img/thumbs/{slug}.jpg" alt="Retrato de {alt}" '
            'loading="lazy" width="640" height="640"></span><span class="name">{name}</span></a>').format(
        pre=prefix, slug=p["slug"], alt=E(p["title"]), focus=p["focus"], name=E(p["name"]))

def main():
    bp = os.path.join(HERE, "chapters", "_book.json")
    book = json.load(open(bp, encoding="utf-8")) if os.path.exists(bp) else {}
    msec, mtitles = book.get("sections", []), book.get("titles", [])
    people, sections = [], []
    for si, (sslug, sname, stag, plist) in enumerate(SECTIONS):
        if si < len(msec):
            sname, stag = msec[si]["name"], msec[si]["tagline"]; sslug = slugify(sname)
        sections.append((sslug, sname, stag))
        for slug, name, title, scan, focus in plist:
            if len(people) < len(mtitles): title = mtitles[len(people)]
            people.append(dict(slug=slug, name=name, title=title, focus=focus, section=sname, sslug=sslug))
    btitle = BOOK_TITLE or book.get("title", "Fearless Portraits")
    bsub = book.get("subtitle", "Mujeres que se atrevieron a transformar el mundo")
    intro = read_chapter("introduccion")

    # ---------- grid page ----------
    by_section = []
    for sslug, sname, stag in sections:
        tiles = "\n".join(tile(p, "") for p in people if p["sslug"] == sslug)
        by_section.append('<section class="group" id="{0}"><header><h2>{1}</h2><p>{2}</p></header>\n<div class="grid">\n{3}\n</div></section>'.format(
            sslug, E(sname), inline(stag), tiles))
    blurb = "\n".join("    <p>%s</p>" % inline(b) for b in (HERO_TEXT or book.get("blurb", [])))
    intro_link = '<p class="more"><a class="button" href="introduccion/">Leer la introducción <span aria-hidden="true">&rarr;</span></a></p>' if intro else ""
    page = HEAD.format(title=E(btitle) + " · Dan Landau", up="", v=VERSION, body="index") + """
<header class="top">
  <a class="home" href="../" aria-label="danlandau.net"><img src="../images/logo.jpg" alt=""><span>Dan Landau</span></a>
</header>
<main>
  <div class="hero">
    <figure class="book"><img src="img/libro.jpg" srcset="img/libro-900.jpg 900w, img/libro.jpg 1600w" sizes="(min-width: 900px) 50vw, 100vw" width="1600" height="1201" alt="El libro Fearless Portraits, de Dan Landau, sobre una mesa de dibujo"></figure>
    <div class="pitch">
    <h1>{title}</h1>
    <p class="sub">{sub}</p>
{blurb}
    {intro_link}
    </div>
  </div>
{groups}
</main>
<footer class="foot">&copy; Dan Landau</footer>
</body>
</html>
""".format(title=E(btitle), sub=E(bsub), blurb=blurb, intro_link=intro_link, groups="\n".join(by_section))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)

    # ---------- chapter pages ----------
    KEYS = """<script>
document.addEventListener('keydown', function (e) {
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  var rel = e.key === 'ArrowLeft' ? 'prev' : e.key === 'ArrowRight' ? 'next' : null;
  var a = rel && document.querySelector('a.arrow.' + rel);
  if (a) location.href = a.href;
});
</script>"""

    def arrow(q, cls, label, sym):
        if not q:
            return '<span class="arrow %s off" aria-hidden="true">%s</span>' % (cls, sym)
        return '<a class="arrow {0}" href="../{1}/" rel="{0}" aria-label="{2}: {3}" title="{3}">{4}</a>'.format(
            cls, q["slug"], label, E(q["title"]), sym)

    def card(q, cls, label):
        if not q:
            return '<span class="card %s off"></span>' % cls
        img = '<img src="../img/thumbs/{0}.jpg" alt="" loading="lazy" style="object-position:{1}">'.format(q["slug"], q["focus"]) if q.get("focus") else ""
        return '<a class="card {0}" href="../{1}/" rel="{0}">{2}<span><small>{3}</small><strong>{4}</strong></span></a>'.format(
            cls, q["slug"], img, label, E(q["name"]))

    intro_stop = dict(slug="introduccion", name="Introducción", title="Introducción") if intro else None

    # introduction: its own page, and the stop before the first portrait
    if intro:
        page = HEAD.format(title="Introducción · " + E(btitle), up="../", v=VERSION, body="chapter intro") + """
<header class="top">
  <a class="back" href="../"><span aria-hidden="true">&larr;</span> Todos los retratos</a>
  <nav class="steps" aria-label="Anterior y siguiente">
    {a_prev}<span class="count">Introducción</span>{a_next}
  </nav>
</header>
<main>
  <article>
    <div class="text">
      <p class="eyebrow">{btitle}</p>
      <h1>Introducción</h1>
      {opening}
      <div class="body">
{body}
      </div>
    </div>
  </article>
  <nav class="cards" aria-label="Anterior y siguiente">
    {c_prev}
    {c_next}
  </nav>
</main>
<footer class="foot">&copy; Dan Landau</footer>
{keys}
</body>
</html>
""".format(btitle=E(btitle), opening=opening_html(intro), body=intro["body"], keys=KEYS,
           a_prev=arrow(None, "prev", "", "&larr;"), a_next=arrow(people[0], "next", "Siguiente", "&rarr;"),
           c_prev=card(None, "prev", ""), c_next=card(people[0], "next", "Primer retrato"))
        d = os.path.join(OUT, "introduccion"); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)

    done = 0
    for i, p in enumerate(people):
        prev, nxt = (people[i - 1] if i else intro_stop), (people[i + 1] if i + 1 < len(people) else None)
        ch = read_chapter(p["slug"])
        w, h = jpeg_size(os.path.join(OUT, "img", p["slug"] + ".jpg"))
        shape = "wide" if w > h * 1.15 else ("tall" if h > w * 1.15 else "square")
        if ch:
            done += 1
            art = '<figcaption>%s</figcaption>' % inline(ch["artwork"]) if ch.get("artwork") else ""
            text = opening_html(ch) + '<div class="body">\n' + ch["body"] + "\n</div>"
        else:
            art = ""
            text = '<p class="pending">El texto en español de este capítulo llegará pronto.</p>'

        page = HEAD.format(title=E(p["title"]) + " · " + E(btitle), up="../", v=VERSION, body="chapter") + """
<header class="top">
  <a class="back" href="../#{sslug}"><span aria-hidden="true">&larr;</span> Todos los retratos</a>
  <nav class="steps" aria-label="Retrato anterior y siguiente">
    {a_prev}<span class="count">{n} / {total}</span>{a_next}
  </nav>
</header>
<main>
  <article>
    <header class="text head">
      <p class="eyebrow">{section}</p>
      <h1>{title}</h1>
    </header>
    <figure class="portrait {shape}"><img src="../img/{slug}.jpg" width="{w}" height="{h}" alt="Retrato de {title}">{art}</figure>
    <div class="text">
      {text}
    </div>
  </article>
  <nav class="cards" aria-label="Retrato anterior y siguiente">
    {c_prev}
    {c_next}
  </nav>
</main>
<footer class="foot">&copy; Dan Landau</footer>
{keys}
</body>
</html>
""".format(sslug=p["sslug"], section=E(p["section"]), title=E(p["title"]), slug=p["slug"], w=w, h=h, shape=shape,
           n=i + 1, total=len(people), text=text, art=art, keys=KEYS,
           a_prev=arrow(prev, "prev", "Anterior", "&larr;"), a_next=arrow(nxt, "next", "Siguiente", "&rarr;"),
           c_prev=card(prev, "prev", "Anterior"), c_next=card(nxt, "next", "Siguiente"))
        d = os.path.join(OUT, p["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
    print("built %d portraits (%d with Spanish text) in %s" % (len(people), done, OUT))

if __name__ == "__main__":
    main()
