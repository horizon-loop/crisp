# Site build

Everything under `web/` is static and deployed by `.github/workflows/pages.yml`.

```
python3 bench/headtohead.py   # optional: direct pairings (Anthropic vs OpenAI, STE vs CRISP); needs the omp gateway
python3 site/build_data.py    # shared/results + headtohead.json -> site/data.json
python3 site/build.py         # web/benchmark/index.src.html + data.json -> web/benchmark/index.html
python3 site/build_home.py    # web/index.src.html -> web/index.html
python3 site/hero.py          # SKILL.md banner SVGs; embeds subset Geist, needs `pip install fonttools brotli`
```

Both pages share `web/style.css`, `web/fonts/`, and the traced logo (`web/logo.svg`, inlined as an SVG symbol by the build scripts). No framework, no npm.

## Social image

`web/og-image.png` and `web/social-preview.png` are the 1280×640 CRISP card from HorizonLoop's product-family design (`horizon-loop/horizonloop.com`, `docs/design/products.design/crisp-social.html`); `web/github-banner.png` is the same card at 2×. The build scripts stamp the og image's content hash into the og:image URL, so link unfurlers re-fetch when it changes.
