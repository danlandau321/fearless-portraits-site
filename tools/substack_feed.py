# -*- coding: utf-8 -*-
"""Puts the latest Substack posts on the home page.

Reads the public feed, saves a small copy of each post's picture in images/studio/, and rewrites
the block between <!-- substack:start --> and <!-- substack:end --> in the home page.
Runs once a day on GitHub (.github/workflows/substack.yml). To run it by hand from the repo root:
    python tools/substack_feed.py          (needs: pip install pillow)
If the feed can't be read, it changes nothing.
"""
import os, re, io, sys, glob, html, urllib.request, email.utils
import xml.etree.ElementTree as ET
from PIL import Image, ImageOps

FEED = "https://danlandau.substack.com/feed"
COUNT = 3
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PICS = os.path.join(ROOT, "images", "studio")
START, END = "<!-- substack:start -->", "<!-- substack:end -->"
UA = {"User-Agent": "Mozilla/5.0 (feed reader)"}

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()

def main():
    items = ET.fromstring(get(FEED)).findall("./channel/item")[:COUNT]
    if not items:
        sys.exit("no posts in the feed; nothing changed")
    os.makedirs(PICS, exist_ok=True)
    cards, keep = [], set()
    for it in items:
        title = html.unescape((it.findtext("title") or "").strip())
        sub = html.unescape((it.findtext("description") or "").strip())
        link = (it.findtext("link") or "").strip()
        when = email.utils.parsedate_to_datetime(it.findtext("pubDate"))
        slug = re.sub(r"[^a-z0-9]+", "-", link.rstrip("/").rsplit("/", 1)[-1].lower()).strip("-") or "post"
        enc = it.find("enclosure")
        pic = ""
        if enc is not None and enc.get("url"):
            name = slug + ".jpg"; path = os.path.join(PICS, name)
            if not os.path.exists(path):
                im = ImageOps.exif_transpose(Image.open(io.BytesIO(get(enc.get("url"))))).convert("RGB")
                ImageOps.fit(im, (900, 600), Image.LANCZOS).save(path, quality=82, optimize=True)
            keep.add(name)
            pic = '<span class="frame"><img src="images/studio/%s" alt="" loading="lazy" width="900" height="600"></span>' % name
        cards.append('      <a class="post" href="%s" target="_blank" rel="noopener noreferrer">%s<span class="name">%s</span><span class="what">%s</span><span class="when">%s</span></a>' % (
            html.escape(link), pic, html.escape(title), html.escape(sub), "%s %d, %d" % (when.strftime("%b"), when.day, when.year)))
    for f in glob.glob(os.path.join(PICS, "*.jpg")):          # pictures of posts no longer shown
        if os.path.basename(f) not in keep: os.remove(f)
    block = START + '\n    <div class="posts">\n' + "\n".join(cards) + "\n    </div>\n    " + END
    changed = 0
    for page in glob.glob(os.path.join(ROOT, "*.html")):
        s = open(page, encoding="utf-8").read()
        if START in s and END in s:
            new = s[:s.index(START)] + block + s[s.index(END) + len(END):]
            if new != s:
                open(page, "w", encoding="utf-8").write(new); changed += 1
    print("latest posts: %s; pages updated: %d" % (", ".join(sorted(keep)), changed))

if __name__ == "__main__":
    main()
