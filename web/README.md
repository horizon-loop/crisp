# Website

Static, no build step beyond one templating script. Deployed to GitHub Pages from this directory by `.github/workflows/pages.yml`.

- `index.src.html` + `style.css` + `fonts/`: homepage source. `python3 site/build_home.py` writes `index.html` (inlines the traced logo as an SVG symbol, stamps the og:image version).
- `benchmark/index.src.html` → `benchmark/index.html`: the 3-tab benchmark (CRISP vs baseline, vs ASD-STE100, Anthropic vs OpenAI). Charts are plain SVG drawn in a ~300-line inline script; data is inlined, so the page is one file (~940 KB). Build: `python3 site/build_data.py && python3 site/build.py`. Shares `style.css` and `fonts/` with the homepage.
- `logo.svg`, `favicon.svg`: the CRISP mark, traced from `art/logo.png`: bubble in #F2F0FA (favicon: #07051A on light), lines in the accent gradient #0A7CF6 → #7CC0FF → white.
- `og-image.png` (1280×640): link-preview image for X, LinkedIn, iMessage, Slack. `github-banner.png` (2560×1280): README banner. `social-preview.png` (1280×640): upload in GitHub Settings → Social preview. All three are the same HorizonLoop-family card.
- Fonts: Geist and Geist Mono, self-hosted (SIL OFL 1.1; licence in `fonts/OFL.txt`).

Preview: `cd web && python3 -m http.server 8765`.
