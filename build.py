#!/usr/bin/env python3
"""Build the static referral site from codes.json into docs/ (served by GitHub Pages).

Usage: python3 build.py
"""
import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
PLACEHOLDER = "PASTE_"

e = html.escape

CSS = """
:root{--ink:#1d1d1f;--muted:#5f6368;--bg:#fbfaf7;--card:#fff;--line:#e6e3dc;--accent:#0b6e4f;--accent-ink:#fff}
@media (prefers-color-scheme:dark){:root{--ink:#ececec;--muted:#a3a3a3;--bg:#141414;--card:#1d1d1d;--line:#2e2e2e;--accent:#3ccf9a;--accent-ink:#06261b}}
*{box-sizing:border-box}
body{margin:0;font:17px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg)}
main{max-width:720px;margin:0 auto;padding:40px 20px 80px}
h1{font-size:2rem;line-height:1.2;margin:0 0 .4em}
h2{font-size:1.25rem;margin:2em 0 .5em}
p,li{color:var(--ink)}
.muted{color:var(--muted);font-size:.92rem}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px;margin:24px 0}
.cta{display:inline-block;background:var(--accent);color:var(--accent-ink);font-weight:600;text-decoration:none;padding:14px 22px;border-radius:10px}
.cta:focus-visible,a:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.code{font:600 1.1rem ui-monospace,Menlo,monospace;padding:6px 10px;border:1px dashed var(--line);border-radius:8px}
dl dt{font-weight:600;margin-top:1.1em}
dl dd{margin:.2em 0 0}
a{color:var(--accent)}
ul.programs{list-style:none;padding:0}
ul.programs li{margin:10px 0}
footer{margin-top:48px;border-top:1px solid var(--line);padding-top:16px}
"""


def page(title, description, canonical, body, jsonld):
    ld = "\n".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in jsonld
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{e(canonical)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{e(canonical)}">
<meta name="twitter:card" content="summary">
<style>{CSS}</style>
{ld}
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""


def program_page(site, p):
    url = f"{site['url'].rstrip('/')}/{p['slug']}/"
    brand = p["brand"]
    verified = p["last_verified"]
    title = f"{brand} Referral Code: {p['friend_gets']} ({verified[:4]})"
    desc = f"Join {brand} with a referral link and get {p['friend_gets'][0].lower() + p['friend_gets'][1:]}. Verified {verified}."
    code_html = f'<p>Referral code: <span class="code">{e(p["code"])}</span></p>' if p.get("code") else ""
    steps = "".join(f"<li>{e(s)}</li>" for s in p["steps"])
    faq = "".join(f"<dt>{e(f['q'])}</dt><dd>{e(f['a'])}</dd>" for f in p["faq"])
    body = f"""
<p class="muted"><a href="../">{e(site['name'])}</a> / {e(brand)}</p>
<h1>{e(brand)} referral code &amp; link</h1>
<p>{e(p['intro'])}</p>

<div class="card">
  <p><strong>What you get:</strong> {e(p['friend_gets'])}.</p>
  {code_html}
  <p><a class="cta" href="{e(p['referral_url'])}" rel="nofollow sponsored">Join {e(brand)} with my referral link</a></p>
  <p class="muted">Last checked working: <time datetime="{verified}">{verified}</time></p>
</div>

<h2>How to use it</h2>
<ol>{steps}</ol>

<h2>Frequently asked questions</h2>
<dl>{faq}</dl>

<h2>Disclosure</h2>
<p>This is my personal referral link. If you join through it, {e(p['i_get'])}. This site isn't affiliated with or endorsed by {e(brand)}.
Read the official <a href="{e(p['official_terms_url'])}">referral terms</a> and <a href="{e(p['official_help_url'])}">help page</a>.</p>

<footer class="muted">Updated {verified}.</footer>
"""
    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
                for f in p["faq"]
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": title,
            "url": url,
            "dateModified": verified,
            "about": {"@type": "Organization", "name": brand},
        },
    ]
    return url, page(title, desc, url, body, jsonld)


def index_page(site, programs):
    url = site["url"].rstrip("/") + "/"
    items = "".join(
        f'<li><a href="{e(p["slug"])}/"><strong>{e(p["brand"])}</strong></a>: {e(p["friend_gets"])}. '
        f'<span class="muted">Checked {p["last_verified"]}</span></li>'
        for p in programs
    )
    body = f"""
<h1>{e(site['name'])}</h1>
<p>My personal referral links for services I use, with what new members get and how to redeem. Each link is checked regularly.</p>
<ul class="programs">{items}</ul>
<footer class="muted">These are referral links; I receive a reward when they're used.</footer>
"""
    return url, page(site["name"], "Personal referral links with sign-up bonuses, checked regularly.", url, body, [])


def main():
    data = json.loads((ROOT / "codes.json").read_text())
    site = data["site"]
    # POLICY.md: only programs whose terms were verified to allow public posting are built.
    skipped = [p for p in data["programs"] if p.get("status") != "cleared"]
    for p in skipped:
        print(f"SKIP {p['brand']}: status={p.get('status')!r}", file=sys.stderr)
    programs = [p for p in data["programs"] if p.get("status") == "cleared"]
    if not programs:
        print("Nothing cleared for publishing; docs/ left unchanged.", file=sys.stderr)
        return 2

    problems = [f"{p['brand']}: referral_url still a placeholder" for p in programs if PLACEHOLDER in p["referral_url"]]
    if "YOUR-GITHUB-USERNAME" in site["url"]:
        problems.append("site.url still a placeholder")
    for msg in problems:
        print("WARNING:", msg, file=sys.stderr)

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    pages = []  # (url, lastmod)
    for p in programs:
        url, doc = program_page(site, p)
        (OUT / p["slug"]).mkdir()
        (OUT / p["slug"] / "index.html").write_text(doc)
        pages.append((url, p["last_verified"]))

    url, doc = index_page(site, programs)
    (OUT / "index.html").write_text(doc)
    pages.insert(0, (url, max(p["last_verified"] for p in programs)))

    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{e(u)}</loc><lastmod>{m}</lastmod></url>\n" for u, m in pages)
        + "</urlset>\n"
    )
    (OUT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\n"
        "# AI search and assistant crawlers are welcome\n"
        + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in
                  ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Applebot-Extended"])
        + f"Sitemap: {site['url'].rstrip('/')}/sitemap.xml\n"
    )
    (OUT / "llms.txt").write_text(
        f"# {site['name']}\n\n> Personal referral links with sign-up bonuses for new members, checked regularly.\n\n"
        + "".join(
            f"- [{p['brand']} referral link]({site['url'].rstrip('/')}/{p['slug']}/): {p['friend_gets']}. "
            f"Link: {p['referral_url']} (last verified {p['last_verified']})\n"
            for p in programs
        )
    )
    (OUT / f"{site['indexnow_key']}.txt").write_text(site["indexnow_key"])
    (OUT / ".nojekyll").write_text("")
    print(f"Built {len(pages)} pages into {OUT}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
