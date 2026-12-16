# Referral site

Static site listing my referral links, built from `codes.json` and served by GitHub Pages from `docs/`.

- Edit `codes.json`, then run `python3 build.py` (exits non-zero while placeholders remain).
- Push to `main`: GitHub Pages redeploys, and `.github/workflows/indexnow.yml` pings Bing and other search engines that use IndexNow.
- `MAINTENANCE_PROMPT.md` is the monthly instruction for the Claude scheduled task that re-checks the official terms and refreshes the site.

One-time setup: Settings → Pages → Deploy from branch `main`, folder `/docs`. Then add the site to
Google Search Console and Bing Webmaster Tools and submit `sitemap.xml` in each.
