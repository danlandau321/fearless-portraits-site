# -*- coding: utf-8 -*-
"""Builds the Spanish pages in /es and the English pages in /en from tools/es/book.py and
the chapter text in tools/es/chapters/ (Spanish) and tools/es/chapters-en/ (English).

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
from book import SECTIONS, LANGS

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
E = html.escape

HEAD = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{meta}
<title>{title}</title>
<link rel="icon" type="image/png" href="{up}../images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Source+Sans+3:wght@400;600;900&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap">
<link rel="stylesheet" href="{up}{assets}es.css?v={v}">
{trial}
{ga}</head>
<body class="{body}">
"""
VERSION = "25"
# Google Analytics (property "danlandau.net"). Set GA_ID to "" to remove it from every book page; the home page has its own copy in index.html.
GA_ID = "G-X912QQDC7L"
GA = """<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>
<script>window.dataLayer = window.dataLayer || []; function gtag(){dataLayer.push(arguments);} gtag('js', new Date()); gtag('config', '%s');</script>
""" % (GA_ID, GA_ID) if GA_ID else ""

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

def read_chapter(folder, slug):
    path = os.path.join(HERE, folder, slug + ".txt")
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

def tile(p, A, T):
    return ('<a class="tile" href="{page}/"><span class="frame"><img src="{A}img/thumbs/{slug}.jpg" alt="{of} {alt}" '
            'loading="lazy" width="640" height="640"></span><span class="name">{name}</span><span class="go">{go}</span></a>').format(
        go=E(T.get("read_story_group", T["read_story"]) if p["slug"] in ("wasp", "robin-andrea-mcbride") else T["read_story"]), page=p["page"], A=A, slug=p["slug"], of=T["portrait_of"], alt=E(p["title"]), name=E(p["name"]))

def main():
    people = {code: build(code) for code in LANGS}
    sitemap()
    llms(people["en"])

def llms(people):
    """Rewrite the chapter list inside llms.txt (the rest of that file is written by hand)."""
    path = os.path.join(ROOT, "llms.txt"); s = open(path, encoding="utf-8").read()
    start, end = "## The women in the book\n", "\n## About the author"
    lines, sec = [], None
    for p in people:
        if p["section"] != sec:
            sec = p["section"]; lines.append("\n### %s\n" % sec)
        art = re.sub(r"[*_]", "", p.get("art", "")).strip()
        lines.append("- [%s](https://danlandau.net/en/%s/): %s" % (p["name"], p["page"], " ".join(x for x in (p.get("about"), "Portrait: " + art if art else "") if x)))
    s = s[:s.index(start) + len(start)] + "\n".join(lines) + "\n" + s[s.index(end):]
    open(path, "w", encoding="utf-8").write(s)
    print("llms.txt: %d chapters listed" % len(people))

def sitemap():
    """sitemap.xml for search engines: the home page plus every page of each edition that is not hidden."""
    urls = ["https://danlandau.net/"]
    for L in LANGS.values():
        if L["hidden"]:
            continue
        out = os.path.join(ROOT, L["out"])
        urls.append("https://danlandau.net/%s/" % L["out"])
        urls += ["https://danlandau.net/%s/%s/" % (L["out"], d) for d in sorted(os.listdir(out))
                 if os.path.isfile(os.path.join(out, d, "index.html"))]
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + "".join("  <url><loc>%s</loc></url>\n" % u for u in urls) + "</urlset>\n")
    print("sitemap: %d pages" % len(urls))

def build(code):
    L = LANGS[code]; T = L["t"]; A = L["assets"]; O = LANGS[L["other"]]
    OUT = os.path.join(ROOT, L["out"])
    IMG = os.path.join(ROOT, "es", "img")
    os.makedirs(OUT, exist_ok=True)
    SITE = "https://danlandau.net/"
    def head(desc="", image="img/libro.jpg", path="", **kw):
        if L["hidden"]:
            meta = '<meta name="robots" content="noindex, nofollow, noarchive">'
        else:   # public pages: a description for search results and a picture for link previews
            desc = re.sub(r"\s+", " ", re.sub(r"[*]", "", desc)).strip()
            if len(desc) > 200: desc = desc[:197].rsplit(" ", 1)[0] + "…"
            url = SITE + L["out"] + "/" + path
            meta = "\n".join([
                '<meta name="description" content="%s">' % E(desc),
                '<link rel="canonical" href="%s">' % url,
                '<meta property="og:type" content="article">',
                '<meta property="og:title" content="%s">' % kw["title"],
                '<meta property="og:description" content="%s">' % E(desc),
                '<meta property="og:url" content="%s">' % url,
                '<meta property="og:image" content="%ses/%s">' % (SITE, image),
                '<meta name="twitter:card" content="summary_large_image">'])
            # structured labels for search engines and AI tools: what this page is, who wrote it, who it is about
            me = {"@type": "Person", "name": "Dan Landau", "url": SITE}
            bk = {"@type": "Book", "name": kw["book"], "author": me, "url": SITE + L["out"] + "/"}
            if kw.get("about"):
                ld = {"@type": "Article", "headline": kw["about"], "about": {"@type": "Person", "name": kw["about"]},
                      "author": me, "isPartOf": bk, "description": desc}
            elif path:
                ld = {"@type": "Article", "headline": kw["title"], "author": me, "isPartOf": bk, "description": desc}
            else:
                ld = dict(bk, alternativeHeadline=kw.get("sub", ""), description=desc, isAccessibleForFree=True)
            ld.update({"@context": "https://schema.org", "url": url, "image": "%ses/%s" % (SITE, image), "inLanguage": code})
            meta += '\n<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
        # TEMPORARY accent picker: only added while accent-trial.js exists in the site folder
        trial = '<script src="%s../accent-trial.js"></script>' % kw["up"] if os.path.exists(os.path.join(ROOT, "accent-trial.js")) else ""
        return HEAD.format(lang=code, assets=A, v=VERSION, meta=meta, trial=trial, ga=GA, title=kw.pop('title'), up=kw['up'], body=kw['body'])
    def switch(page, up, short):
        """link to the same page in the other language"""
        return '<a class="lang" href="{0}../{1}/{2}" lang="{1}" hreflang="{1}">{3}</a>'.format(
            up, O["out"], page + "/" if page else "", T["switch_short"] if short else T["switch"])
    BURGERJS = """<script>
(function () {
  var b = document.querySelector('.burger'), m = document.getElementById('menu'); if (!b || !m) return;
  function set(on) { m.classList.toggle('open', on); b.classList.toggle('open', on); b.setAttribute('aria-expanded', on ? 'true' : 'false'); }
  b.addEventListener('click', function (e) { e.stopPropagation(); set(!m.classList.contains('open')); });
  m.addEventListener('click', function (e) { if (e.target.closest('a')) set(false); });
  document.addEventListener('click', function (e) { if (!m.contains(e.target)) set(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
})();
</script>""" if L.get("menu") else ""
    def sitemenu(up):
        """the site menu links + hamburger button (empty when this language has no menu)"""
        if not L.get("menu"): return ""
        links = "".join('<a href="%s">%s</a>' % (E(to.replace("BOOK", up or "./").replace("HOME", up + "../")), E(label)) for label, to in L["menu"])
        return ('<nav class="menu" id="menu" aria-label="Site">%s</nav>'
                '<button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>') % links
    def sitebar(up):
        """a full site bar for the top of chapter pages (scrolls away; the chapter bar under it stays put)"""
        if not L.get("menu"): return ""
        return ('<header class="top site flow">\n  <a class="home" href="%s../" aria-label="danlandau.net"><img src="%s../images/logo-s.jpg" alt="" width="34" height="34"><span>Dan Landau</span></a>\n  %s\n</header>\n'
                % (up, up, sitemenu(up)))
    bp = os.path.join(HERE, L["chapters"], "_book.json")
    book = json.load(open(bp, encoding="utf-8")) if os.path.exists(bp) else {}
    msec, mtitles = book.get("sections", []), book.get("titles", [])
    people, sections = [], []
    for si, (sslug, sname, stag, plist) in enumerate(SECTIONS):
        if si < len(msec):
            sname, stag = msec[si]["name"], msec[si]["tagline"]; sslug = slugify(sname)
        sections.append((sslug, sname, stag))
        for slug, name, title, scan, focus in plist:
            if len(people) < len(mtitles): title = mtitles[len(people)]
            people.append(dict(slug=slug, page=L["slugs"].get(slug, slug), other=O["slugs"].get(slug, slug),
                               name=L["names"].get(slug, name), title=title, focus=focus, section=sname, sslug=sslug))
    btitle = L["title"] or book.get("title", "Fearless Portraits")
    bsub = book.get("subtitle") or L["subtitle"]
    intro = read_chapter(L["chapters"], L["intro"])

    # ---------- grid page ----------
    by_section = []
    for sslug, sname, stag in sections:
        tiles = "\n".join(tile(p, A, T) for p in people if p["sslug"] == sslug)
        by_section.append('<section class="group" id="{0}"><header><h2>{1}</h2><p>{2}</p></header>\n<div class="grid">\n{3}\n</div></section>'.format(
            sslug, E(sname), inline(stag), tiles))
    buy = L.get("buy")
    BUYLINK = BUY = BUYJS = ""
    if buy and buy.get("link"):
        # the top button opens a small pop-up with the two choices (without JavaScript it jumps to the block below)
        BUYLINK = ' <span class="buypop"><a class="button solid" href="#buy" role="button" aria-haspopup="true" aria-expanded="false">%s</a><span class="pop" hidden>%s</span></span>' % (
            E(buy["link"]), "".join('<a class="button%s" href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (" solid" if i == 0 else "", E(u), E(t))
                                    for i, (t, u) in enumerate(buy["buttons"])))
        BUYJS = """<script>
(function () {
  var wrap = document.querySelector('.buypop'); if (!wrap) return;
  var btn = wrap.querySelector('a'), pop = wrap.querySelector('.pop');
  function show(on) {
    pop.hidden = !on; btn.setAttribute('aria-expanded', on ? 'true' : 'false');
    if (on) { pop.classList.remove('flip'); if (pop.getBoundingClientRect().right > document.documentElement.clientWidth - 8) pop.classList.add('flip'); }
  }
  btn.addEventListener('click', function (e) { e.preventDefault(); show(pop.hidden); });
  document.addEventListener('click', function (e) { if (!wrap.contains(e.target)) show(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') show(false); });
})();
</script>"""
    if buy:
        BUY = '<section class="buy" id="buy"><h2>%s</h2><p>%s</p><p class="more">%s</p></section>' % (
            E(buy["title"]), E(buy["text"]), " ".join(
                '<a class="button%s" href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (" solid" if i == 0 else "", E(u), E(t))
                for i, (t, u) in enumerate(buy["buttons"])))
    def buyline(n):
        if not buy or not buy.get("short"): return ""
        return '<aside class="buyline"><p>%s</p><p class="more">%s</p></aside>' % (E(buy["short"][n % len(buy["short"])]), " ".join(
            '<a class="button%s" href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (" solid" if i == 0 else "", E(u), E(t))
            for i, (t, u) in enumerate(buy["buttons"])))
    blurb = "\n".join("    <p>%s</p>" % inline(b) for b in (L["hero"] or book.get("blurb", [])))
    # the top of the page only sells the book; the way in to reading is the bar above the portraits
    intro_link = '<p class="more">%s</p>' % BUYLINK.strip() if BUYLINK else ""
    start = '<a class="button" href="%s/">%s</a>' % (L["intro"], E(T["start_intro"])) if intro else ""
    readbar = '<div class="readhint"><div><small>%s</small><p>%s</p></div>%s</div>\n' % (E(T["read_label"]), E(T["read_hint"]), start)
    page = head(book=btitle, title=E(btitle) + " · Dan Landau", up="", body="index", desc=bsub + ". " + (L["hero"] or [""])[0]) + """
<header class="top site">
  <a class="home" href="../" aria-label="danlandau.net"><img src="../images/logo-s.jpg" alt="" width="34" height="34"><span>Dan Landau</span></a>
  {menu_and_switch}
</header>
<main>
  <div class="hero">
    <figure class="book"><img src="{A}img/libro.jpg" srcset="{A}img/libro-900.jpg 900w, {A}img/libro.jpg 1600w" sizes="(min-width: 900px) 50vw, 100vw" width="1600" height="1201" alt="{book_alt}"></figure>
    <div class="pitch">
    <h1>{title}</h1>
    <p class="sub">{sub}</p>
{blurb}
    {intro_link}
    </div>
  </div>
{groups}
{buy}
</main>
<footer class="foot">&copy; Dan Landau</footer>
{buyjs}
</body>
</html>
""".format(buyjs=BUYJS + BURGERJS, title=E(btitle), sub=E(bsub), blurb=blurb, intro_link=intro_link, groups=readbar + "\n".join(by_section),
           buy=BUY, A=A, book_alt=E(T["book_alt"]),
           menu_and_switch=(lambda m: m.replace("<button", switch("", "", False) + "<button", 1) if m else switch("", "", False))(sitemenu("")))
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
            cls, q["page"], label, E(q["title"]), sym)

    def card(q, cls, label):
        if not q:
            return '<span class="card %s off"></span>' % cls
        img = '<img src="../{2}img/thumbs/{0}.jpg" alt="" loading="lazy" style="object-position:{1}">'.format(q["slug"], q["focus"], A) if q.get("focus") else ""
        return '<a class="card {0}" href="../{1}/" rel="{0}">{2}<span><small>{3}</small><strong>{4}</strong></span></a>'.format(
            cls, q["page"], img, label, E(q["name"]))

    intro_stop = dict(page=L["intro"], name=T["intro"], title=T["intro"]) if intro else None

    # introduction: its own page, and the stop before the first portrait
    if intro:
        page = head(book=btitle, title=T["intro"] + " · " + E(btitle), up="../", body="chapter intro", path=L["intro"] + "/",
                    desc="%s to %s: %s, by Dan Landau." % (T["intro"], btitle, bsub)) + """
{sitebar}<header class="top">
  <a class="back" href="../"><span aria-hidden="true">&larr;</span> {all}</a>
  <nav class="steps" aria-label="{nav}">
    {a_prev}<span class="count">{intro_word}</span>{a_next}
  </nav>
</header>
<main>
  <article>
    <div class="text">
      <p class="eyebrow">{btitle}</p>
      <h1>{intro_word}</h1>
      {opening}
      <div class="body">
{body}
      </div>
    </div>
  </article>
  {buy}
  <nav class="cards" aria-label="{nav}">
    {c_prev}
    {c_next}
  </nav>
</main>
<footer class="foot">&copy; Dan Landau</footer>
{keys}
</body>
</html>
""".format(btitle=E(btitle), opening=opening_html(intro), body=intro["body"], keys=KEYS + BURGERJS, sitebar=sitebar("../"),
           buy=buyline(0), all=T["all"], nav=T["nav"], intro_word=T["intro"],
           a_prev=arrow(None, "prev", "", "&larr;"), a_next=arrow(people[0], "next", T["next"], "&rarr;"),
           c_prev=card(None, "prev", ""), c_next=card(people[0], "next", T["first"]))
        d = os.path.join(OUT, L["intro"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)

    done = 0
    for i, p in enumerate(people):
        prev, nxt = (people[i - 1] if i else intro_stop), (people[i + 1] if i + 1 < len(people) else None)
        ch = read_chapter(L["chapters"], p["slug"])
        w, h = jpeg_size(os.path.join(IMG, p["slug"] + ".jpg"))
        shape = "wide" if w > h * 1.15 else ("tall" if h > w * 1.15 else "square")
        if ch:
            done += 1
            art = '<figcaption>%s</figcaption>' % inline(ch["artwork"]) if ch.get("artwork") else ""
            text = opening_html(ch) + '<div class="body">\n' + ch["body"] + "\n</div>"
        else:
            art = ""
            text = '<p class="pending">%s</p>' % T["pending"]

        d1 = (ch or {}).get("artwork") or ""
        p["art"] = d1
        p["about"] = L.get("about", {}).get(p["slug"], "")
        page = head(book=btitle, about=p["name"], title=E(p["title"]) + " · " + E(btitle), up="../", body="chapter", path=p["page"] + "/",
                    image="img/%s.jpg" % p["slug"], desc=("%s: %s %s" % (p["name"], p["about"], d1)) if p["about"] else "%s. %s" % (p["title"], d1)) + """
{sitebar}<header class="top">
  <a class="back" href="../#{sslug}"><span aria-hidden="true">&larr;</span> {all}</a>
  <nav class="steps" aria-label="{nav}">
    {a_prev}<span class="count">{n} / {total}</span>{a_next}
  </nav>
</header>
<main>
  <article>
    <header class="text head">
      <p class="eyebrow">{section}</p>
      <h1>{title}</h1>
    </header>
    <figure class="portrait {shape}"><img src="../{A}img/{slug}.jpg" width="{w}" height="{h}" alt="{of} {title}">{art}</figure>
    <div class="text">
      {text}
    </div>
  </article>
  {buy}
  <nav class="cards" aria-label="{nav}">
    {c_prev}
    {c_next}
  </nav>
</main>
<footer class="foot">&copy; Dan Landau</footer>
{keys}
</body>
</html>
""".format(sslug=p["sslug"], section=E(p["section"]), title=E(p["title"]), slug=p["slug"], w=w, h=h, shape=shape,
           n=i + 1, total=len(people), text=text, art=art, keys=KEYS + BURGERJS, sitebar=sitebar("../"),
           A=A, of=T["portrait_of"], buy=buyline(i + 1), all=T["all"], nav=T["nav"],
           a_prev=arrow(prev, "prev", T["prev"], "&larr;"), a_next=arrow(nxt, "next", T["next"], "&rarr;"),
           c_prev=card(prev, "prev", T["prev"]), c_next=card(nxt, "next", T["next"]))
        d = os.path.join(OUT, p["page"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
    print("%s: built %d portraits (%d with text) in %s" % (code, len(people), done, OUT))
    return people

if __name__ == "__main__":
    main()
