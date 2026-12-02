#!/usr/bin/env python3
"""-> _redirects/: what crisp.horizonloop.com serves now that CRISP's pages live at horizonloop.com/products/crisp/.

The old pages (/ and /benchmark/) become stubs that send the browser to the same path on horizonloop.com; the files
in web/ (the skill zip, banners) are copied as is, because a download or image link cannot redirect. A 404 page
redirects any other path.
"""
import html, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEB, OUT = ROOT / "web", ROOT / "_redirects"
TARGET = "https://horizonloop.com/products/crisp/"
PAGES = ["", "benchmark/"]  # paths under TARGET that were HTML pages here

STUB = """<!doctype html>
<meta charset="utf-8">
<title>CRISP has moved</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<script>location.replace({js} + location.search + location.hash);</script>
<p>CRISP has moved to <a href="{url}">{url}</a>.</p>
"""
NOT_FOUND = """<!doctype html>
<meta charset="utf-8">
<title>CRISP has moved</title>
<meta name="robots" content="noindex">
<script>location.replace("https://horizonloop.com/products/crisp" + location.pathname + location.search + location.hash);</script>
<p>CRISP has moved to <a href="{t}">{t}</a>.</p>
""".format(t=TARGET)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    for src in WEB.rglob("*"):
        rel = src.relative_to(WEB)
        if src.is_file() and rel.name != "README.md":
            dst = OUT / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    for path in PAGES:
        url = TARGET + path
        dst = OUT / path / "index.html"
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(STUB.format(url=html.escape(url), js=repr(url).replace("'", '"')))
    (OUT / "404.html").write_text(NOT_FOUND)
    print(f"{OUT.relative_to(ROOT)}: {sum(1 for p in OUT.rglob('*') if p.is_file())} files")


if __name__ == "__main__":
    main()
