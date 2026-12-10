# -*- coding: utf-8 -*-
"""Pulls the text out of a Word manuscript into tools/es/chapters/ (Spanish) or
tools/es/chapters-en/ (English).

Run from the repo root (macOS only, uses the built-in textutil):
    python3 tools/es/import_manuscript.py es "/path/to/Retratos sin miedo - manuscrito en español.docx"
    python3 tools/es/import_manuscript.py en "/path/to/MANUSCRIPT - Fearless Portraits - final.docx"
then:
    python3 tools/es/build.py

It writes one .txt per portrait, the introduction, and _book.json (book title, back-cover
blurb, section names and taglines, chapter titles). Section intros, dedication, closing thoughts,
art process, acknowledgements and bibliography are deliberately not imported.
"""
import os, re, sys, html, json, subprocess, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from book import SECTIONS, LANGS

HERE = os.path.dirname(os.path.abspath(__file__))

def load_blocks(docx):
    tmp = os.path.join(tempfile.mkdtemp(), "ms.html")
    subprocess.run(["textutil", "-convert", "html", docx, "-output", tmp], check=True)
    src = open(tmp, encoding="utf-8").read()
    indented = set(re.findall(r"p\.(p\d+) \{margin: [\d.]+px [\d.]+px [\d.]+px 36\.0px", src))
    blocks = []
    for m in re.finditer(r'<(p|li) class="(\w+)">(.*?)</\1>', src.split("<body>", 1)[1], re.S):
        tag, cls, inner = m.groups()
        inner = re.sub(r'<span class="Apple-tab-span">.*?</span>', " ", inner, flags=re.S)
        inner = re.sub(r"</?span[^>]*>|<a [^>]*>|</a>", "", inner)
        inner = re.sub(r"<br\s*/?>", " ", inner)
        inner = re.sub(r"<(/?)(b|i)>", lambda g: "\x01%s%s\x02" % (g.group(1), g.group(2)), inner)
        inner = html.unescape(re.sub(r"<[^>]+>", "", inner)).replace("\xa0", " ")
        inner = re.sub(r"\x01(b|i)\x02\x01/\1\x02", "", inner)                    # empty <b></b>
        inner = re.sub(r"\x01/(b|i)\x02(\s*)\x01\1\x02", r"\2", inner)            # </b> <b>
        plain = re.sub(r"\x01/?[bi]\x02", "", inner)
        plain = re.sub(r"\s+", " ", plain).strip()
        # mini-format: *italic*  **bold**
        text = re.sub(r"\x01i\x02(\s*)(.*?)(\s*)\x01/i\x02", r"\1*\2*\3", inner)
        text = re.sub(r"\x01b\x02(\s*)(.*?)(\s*)\x01/b\x02", r"\1**\2**\3", text)
        text = re.sub(r"\s+", " ", text).strip()
        kind = "li" if tag == "li" else ("quote" if cls in indented else "p")
        blocks.append(dict(kind=kind, text=text, plain=plain))
    return blocks

def unbold(t):
    return t.replace("**", "")

def body_text(blocks):
    out = []
    for b in blocks:
        if not b["plain"]:
            continue
        if re.fullmatch(r"(\*\s*){3}", b["plain"] + " "):
            out.append("* * *")
        elif b["kind"] == "quote":
            out.append("> " + b["text"])
        elif b["kind"] == "li":
            out.append("- " + b["text"])
        else:
            t = b["text"]
            if t.startswith("**") and t.endswith("**") and t.count("**") == 2:
                t = "## " + t[2:-2]            # a line that is bold from end to end is a subheading
            out.append(t)
    return "\n\n".join(out)

def opening(blocks):
    """quote, attribution lines, rest"""
    i = 0
    while not blocks[i]["plain"]: i += 1
    quote = blocks[i]["text"]; i += 1
    while not blocks[i]["plain"]: i += 1
    who = []
    while blocks[i]["plain"]:
        who.append(blocks[i]); i += 1
    return quote, who, blocks[i:]

def header(quote, who, artwork=None):
    lines = ["quote: " + unbold(quote)]
    first = who[0]
    whole_bold = first["text"].startswith("**") and first["text"].endswith("**") and first["text"].count("**") == 2
    if whole_bold or len(first["plain"]) <= 45:
        lines.append("by: " + first["plain"]); rest = who[1:]
    else:
        rest = who
    lines += ["role: " + w["text"] for w in rest]
    if artwork: lines.append("artwork: " + artwork)
    return "\n".join(lines)

def main():
    args = sys.argv[1:]
    lang = args.pop(0) if args and args[0] in LANGS else "es"
    L = LANGS[lang]; M = L["marks"]
    OUT = os.path.join(HERE, L["chapters"])
    docx = os.path.expanduser(args[0] if args else L["manuscript"])
    B = load_blocks(docx)
    for b in B:
        for old, new in L["fixes"]:
            b["text"] = b["text"].replace(old, new); b["plain"] = b["plain"].replace(old, new)
    P = [b["plain"] for b in B]
    toc0, toc1 = P.index(M["contents"]), P.index(M["biblio"])
    toc = [t for t in P[toc0 + 1:toc1] if t]
    slugs = [p[0] for s in SECTIONS for p in s[3]]
    counts = [len(s[3]) for s in SECTIONS]
    i_intro = toc.index(M["intro"])
    names = toc[i_intro + 1:]
    # walk the table of contents: section, its portraits, next section ...
    plan, k = [("intro", M["intro"])], 0
    for n in counts:
        plan.append(("sec", names[k])); k += 1
        for _ in range(n):
            plan.append(("ch", names[k])); k += 1
    plan.append(("end", names[k]))
    pos, cur = [], toc1 + 1
    for kind, title in plan:
        words = title.split()
        j = next((i for i in range(cur, len(P)) if P[i] == title), None)
        if j is None:   # heading worded a little differently than the table of contents
            j = next((i for i in range(cur, len(P)) if P[i] and len(P[i]) < 90 and all(w in P[i].split() for w in words)), None)
        if j is None:
            sys.exit("Could not find the heading “%s” in the manuscript body (it is in the table of contents)." % title)
        pos.append((j, kind, P[j])); cur = j + 1

    os.makedirs(OUT, exist_ok=True)
    full = P[0].split(":", 1)
    book = dict(title=full[0].strip(), subtitle=(full[1].strip()[:1].upper() + full[1].strip()[1:]) if len(full) > 1 else "",
                sections=[], titles=[])
    b0 = P.index(M["blurb"])
    book["blurb"] = [b["text"] for b in B[b0 + 1:toc0] if b["plain"]]
    si = 0
    for n, (j, kind, title) in enumerate(pos[:-1]):
        seg = B[j + 1:pos[n + 1][0]]
        if kind == "sec":
            tag = next(b["plain"] for b in seg if b["plain"])
            book["sections"].append(dict(name=title, tagline=tag))
        elif kind == "intro":
            quote, who, rest = opening(seg)
            open(os.path.join(OUT, L["intro"] + ".txt"), "w", encoding="utf-8").write(
                header(quote, who) + "\n---\n" + body_text(rest) + "\n")
        else:
            quote, who, rest = opening(seg)
            a = next(i for i, b in enumerate(rest) if b["plain"].rstrip(":").strip() == M["artwork"])
            art = " ".join(b["text"] for b in rest[a + 1:] if b["plain"])
            open(os.path.join(OUT, slugs[si] + ".txt"), "w", encoding="utf-8").write(
                header(quote, who, art) + "\n---\n" + body_text(rest[:a]) + "\n")
            book["titles"].append(title); si += 1
    json.dump(book, open(os.path.join(OUT, "_book.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(lang + ": imported introduction + %d chapters, %d sections; title: %s" % (si, len(book["sections"]), book["title"]))

if __name__ == "__main__":
    main()
