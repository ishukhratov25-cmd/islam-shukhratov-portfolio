"""Builds the public site from src/index.html.

Run:  python3 build.py
Writes index.html (RU), uz/index.html, en/index.html, sitemap.xml, robots.txt.
Edit SITE below when the site moves to its own domain (also add a CNAME file).
"""
import json
from pathlib import Path

import projects

SITE = "https://shukhratov.uz/"

ROOT = Path(__file__).parent
LANGS = {
    "ru": {
        "dir": "",
        "name": "Ислам Шухратов",
        "role": "графический и моушн-дизайнер",
        "desc": "Портфолио Ислама Шухратова: графический дизайн и моушн. Баннеры, постеры, посты и ролики для соцсетей — в статике и в движении.",
        "og": "ru_RU",
    },
    "uz": {
        "dir": "uz/",
        "name": "Islam Shukhratov",
        "role": "grafik va motion dizayner",
        "desc": "Islam Shukhratov portfoliosi: grafik dizayn va motion. Bannerlar, posterlar, postlar va ijtimoiy tarmoqlar uchun roliklar.",
        "og": "uz_UZ",
    },
    "en": {
        "dir": "en/",
        "name": "Islam Shukhratov",
        "role": "graphic and motion designer",
        "desc": "Portfolio of Islam Shukhratov: graphic design and motion. Banners, posters, social posts and videos — still and in motion.",
        "og": "en_US",
    },
}


def rel(from_dir, to_dir):
    up = "../" * from_dir.count("/")
    return (up + to_dir) or "./"


def build():
    src = (ROOT / "src/index.html").read_text(encoding="utf-8")
    for code, L in LANGS.items():
        url = SITE + L["dir"]
        title = f"{L['name']} — {L['role']}"
        alts = "\n".join(
            f'<link rel="alternate" hreflang="{c}" href="{SITE + o["dir"]}">' for c, o in LANGS.items()
        )
        person = {"@context": "https://schema.org", "@type": "Person", "name": L["name"],
                  "jobTitle": L["role"], "url": url, "sameAs": ["https://t.me/ishukhratov"]}
        seo = f"""<title>{title}</title>
<meta name="description" content="{L['desc']}">
<link rel="canonical" href="{url}">
{alts}
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{L['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}og.png">
<meta property="og:locale" content="{L['og']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{rel(L['dir'], 'favicon.svg')}" type="image/svg+xml">
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>"""
        langurl = json.dumps({c: rel(L["dir"], o["dir"]) for c, o in LANGS.items()})
        html = (src.replace('<html lang="ru">', f'<html lang="{code}">', 1)
                   .replace("<!--SEO-->", seo, 1)
                   .replace("/*LANGURL*/{}", langurl, 1))
        for c, o in LANGS.items():
            html = html.replace(f"/*HREF_{c}*/", rel(L["dir"], o["dir"]), 1)
        out = ROOT / L["dir"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")

    projects.build()

    def entries(page):
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{SITE + o["dir"] + page}"/>' for c, o in LANGS.items())
        return [f"  <url><loc>{SITE + L['dir'] + page}</loc>{links}</url>" for L in LANGS.values()]
    urls = "\n".join(u for page in ["", *(f"{slug}/" for slug in reversed(projects.P))] for u in entries(page))
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        f"{urls}\n</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    build()
    print("built for", SITE)
