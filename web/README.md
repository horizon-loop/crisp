# web/

Files that are published as-is. CRISP's pages (horizonloop.com/products/crisp/ and /benchmark/) are designed and built in `horizon-loop/horizonloop.com`, which copies `crisp-skill.zip` and `site/data.json` from this repo on deploy.

- `crisp-skill.zip`: the skill folder for the Claude app's "Upload a skill" and for Codex. Built by `python3 plugin/build.py`; commit it after any change to `skills/crisp`.
- `hero-dark-*.svg`, `hero-light-*.svg`: the SKILL.md banners, built by `python3 site/hero.py` from `logo.svg`, the fonts in `fonts/` and `site/data.json`.
- `logo.svg`: the CRISP mark, traced from `art/logo.png`: bubble in #F2F0FA, lines in the accent gradient #0A7CF6 → #7CC0FF → white.
- `github-banner.png` (2560×1280): README banner. `social-preview.png` (1280×640): upload in GitHub Settings → Social preview. Both are the HorizonLoop-family CRISP card.
- `fonts/`: Geist and Geist Mono (SIL OFL 1.1; licence in `fonts/OFL.txt`), subset into the banners by `site/hero.py`.

`crisp.horizonloop.com` serves this folder plus redirects to horizonloop.com (`site/redirects.py`, `.github/workflows/pages.yml`).
