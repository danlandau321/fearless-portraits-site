# Spanish edition pages

The pages under `/es` are generated. Don't edit them by hand; change the source and rebuild.

## What it is

- `book.py`: the order of sections and portraits, the short names shown under thumbnails, which scan each portrait comes from, thumbnail crop settings, and the opening text on the grid page.
- `chapters/`: the Spanish text, one file per portrait plus `introduccion.txt`, and `_book.json` (book title, section names and taglines, chapter titles). All written by `import_manuscript.py`.
- `es/es.css` (in the site folder): the styling.

## How to update

From the repo root:

1. Text changed in the Word manuscript: `python3 tools/es/import_manuscript.py "/path/to/manuscript.docx"` (macOS only).
2. A thumbnail crop changed in `book.py`: `python tools/es/make_images.py --thumbs` (needs `pip install pillow pymupdf`). New or replaced scans: `--all`.
3. Always finish with `python3 tools/es/build.py`, then look at the pages locally (`python3 -m http.server`) before committing.

## Decisions baked in

- Every page carries a `noindex` tag and nothing on the main site links here.
- Portraits are grouped by the book's sections, with the one-line tagline only. Section intros, dedication, closing thoughts, art process, acknowledgements and bibliography are not included.
- `_config.yml` keeps this `tools` folder out of the published site.
