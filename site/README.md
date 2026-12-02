# Site artifacts

CRISP's web pages live in `horizon-loop/horizonloop.com` (`products/crisp/`). Its deploy checks out this repo and copies two artifacts: `site/data.json` (the benchmark page fetches it) and `web/crisp-skill.zip` (the skill download). It redeploys within the hour of a new commit on main.

```
python3 bench/headtohead.py   # optional: direct pairings (Anthropic vs OpenAI, STE vs CRISP); needs the omp gateway
python3 site/build_data.py    # shared/results + headtohead.json -> site/data.json
python3 site/hero.py          # SKILL.md banner SVGs (web/hero-*.svg); embeds subset Geist, needs `pip install fonttools brotli`
python3 plugin/build.py       # web/crisp-skill.zip (and the standalone plugin in ../crisp-plugin)
python3 site/redirects.py     # _redirects/: what crisp.horizonloop.com serves (redirects to horizonloop.com)
```

Commit `site/data.json` and `web/crisp-skill.zip` after rebuilding them; horizonloop.com copies the committed files.

## Social image

`web/social-preview.png` is the 1280×640 CRISP card from HorizonLoop's product-family design (`horizon-loop/horizonloop.com`, `docs/design/products.design/crisp-social.html`); `web/github-banner.png` is the same card at 2×. The site's link-preview copy is horizonloop.com's `public/og/crisp.png`.
