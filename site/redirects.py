#!/usr/bin/env python3
"""web/ -> _redirects/: what crisp.horizonloop.com serves now that the site lives at horizonloop.com/products/crisp/.

Every HTML page becomes a stub that sends the browser to the same path on horizonloop.com; every other file (the skill
zip, images, fonts) is copied as is, because a download link cannot redirect. A 404 page redirects any other path.
"""
import html, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEB, OUT = ROOT / "web", ROOT / "_redirects"
TARGET = "https://horizonloop.com/products/crisp/"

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
        if src.is_dir() or rel.name == "README.md" or rel.name.endswith(".src.html"):
            continue
        dst = OUT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix == ".html":
            path = "" if rel.name == "index.html" and rel.parent == pathlib.Path(".") else (
                f"{rel.parent.as_posix()}/" if rel.name == "index.html" else rel.as_posix())
            url = TARGET + path
            dst.write_text(STUB.format(url=html.escape(url), js=repr(url).replace("'", '"')))
        else:
            shutil.copy2(src, dst)
    (OUT / "404.html").write_text(NOT_FOUND)
    print(f"{OUT.relative_to(ROOT)}: {sum(1 for p in OUT.rglob('*') if p.is_file())} files")


if __name__ == "__main__":
    main()
