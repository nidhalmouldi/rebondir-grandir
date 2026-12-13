# -*- coding: utf-8 -*-
"""
Génère les pages articles, la page /inspirations/, les cartes de l'accueil et sitemap.xml.
Usage (depuis le dossier du site) :  python3 tools/generer-articles.py
"""
import html
import json
import re
import sys
from datetime import date
from pathlib import Path

SITE_URL = "https://www.rebondir-grandir.fr"   # ← à remplacer par le vrai domaine
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from articles import ARTICLES  # noqa: E402

ARTICLES = sorted(ARTICLES, key=lambda a: a["date"], reverse=True)
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
FONTS = ("https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700"
         "&family=Caveat:wght@500;700&family=DM+Serif+Display:ital@0;1"
         "&family=Nunito:wght@400;600;700;800&display=swap")
e = html.escape


def date_fr(iso):
    y, m, d = map(int, iso.split("-"))
    return f"{d} {MOIS[m - 1]} {y}"


def head(title, desc, url, prefix, og_type="website", extra_ld=None):
    ld = "".join(
        f'\n  <script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>'
        for x in (extra_ld or []))
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <script>document.documentElement.classList.add("js")</script>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#2F6170">
  <meta property="og:type" content="{og_type}">
  <meta property="og:locale" content="fr_FR">
  <meta property="og:site_name" content="Rebondir • Grandir">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE_URL}/images/og-image.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{prefix}images/favicon.png" type="image/png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTS}" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}css/style.css">{ld}
</head>
<body>
"""


def header(prefix):
    home = f"{prefix}index.html" if prefix else "#top"
    return f"""<header class="header">
  <div class="container header__inner">
    <a href="{prefix or './'}" class="header__logo" aria-label="Rebondir Grandir, accueil">
      <img src="{prefix}images/logo.png" alt="Rebondir Grandir" width="64" height="64">
    </a>
    <button class="nav-toggle" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="nav">
      <span></span><span></span><span></span>
    </button>
    <nav class="nav" id="nav">
      <a href="{home}#apropos">À propos</a>
      <a href="{home}#accompagnements">Accompagnements</a>
      <a href="{prefix}inspirations/">Inspirations</a>
      <a href="{home}#faq">FAQ</a>
    </nav>
    <a href="{home}#rdv" class="btn btn--pink btn--sm header__cta">Prendre RDV</a>
  </div>
</header>
"""


def footer(prefix):
    return f"""<footer class="footer">
  <div class="container footer__inner">
    <img src="{prefix}images/logo.png" alt="Rebondir Grandir" width="130" height="130" class="footer__logo" loading="lazy">
    <p class="script footer__script">Un accompagnement bienveillant, concret et 100 % personnalisé ♥</p>
    <nav class="footer__nav">
      <a href="{prefix}index.html#apropos">À propos</a><a href="{prefix}index.html#accompagnements">Accompagnements</a><a href="{prefix}inspirations/">Inspirations</a><a href="{prefix}index.html#faq">FAQ</a><a href="{prefix}index.html#rdv">Contact</a>
    </nav>
    <p class="footer__copy">© <span id="year"></span> Rebondir • Grandir, Clotilde Grandjean · Coach à Orléans, Paris et en visio · <a href="{prefix}mentions-legales.html">Mentions légales</a></p>
  </div>
</footer>
<script src="{prefix}js/main.js" defer></script>
</body>
</html>
"""


def card(a, prefix, heading="h3"):
    return f"""      <a class="post reveal" href="{prefix}inspirations/{a['slug']}/">
        <div class="post__cover post__cover--{a['cover']}" aria-hidden="true"><span>{e(a['cover_text'])}</span></div>
        <div class="post__body">
          <span class="post__cat">{e(a['cat'])}</span>
          <{heading} class="post__title">{e(a['title'])}</{heading}>
          <p class="post__excerpt">{e(a['excerpt'])}</p>
          <span class="post__more">Lire l'article →</span>
        </div>
      </a>"""


def article_page(a):
    prefix = "../../"
    url = f"{SITE_URL}/inspirations/{a['slug']}/"
    ld_article = {
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": a["title"], "description": a["description"],
        "datePublished": a["date"], "dateModified": a.get("updated", a["date"]),
        "inLanguage": "fr-FR", "mainEntityOfPage": url,
        "image": f"{SITE_URL}/images/og-image.jpg",
        "articleSection": a["cat"],
        "author": {"@type": "Person", "name": "Clotilde Grandjean", "url": f"{SITE_URL}/#apropos"},
        "publisher": {"@type": "Organization", "name": "Rebondir • Grandir",
                      "logo": {"@type": "ImageObject", "url": f"{SITE_URL}/images/logo.png"}},
    }
    ld_crumbs = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": f"{SITE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": "Inspirations", "item": f"{SITE_URL}/inspirations/"},
            {"@type": "ListItem", "position": 3, "name": a["title"], "item": url},
        ],
    }
    body = "\n".join(
        f"      <h2>{e(h)}</h2>\n" + "\n".join(f"      <p>{e(p)}</p>" for p in ps)
        for h, ps in a["sections"])
    related = [x for x in ARTICLES if x["slug"] != a["slug"]]
    related = sorted(related, key=lambda x: x["cat"] != a["cat"])[:3]
    return (head(a.get("seo_title", a["title"]) + " | Rebondir Grandir", a["description"], url, prefix,
                 "article", [ld_article, ld_crumbs])
            + header(prefix) + f"""
<main>
  <article class="article">
    <header class="article__head">
      <div class="container article__container">
        <nav class="crumbs" aria-label="Fil d'Ariane">
          <a href="{prefix}">Accueil</a> › <a href="{prefix}inspirations/">Inspirations</a> › <span>{e(a['cat'])}</span>
        </nav>
        <span class="tag">{e(a['cat'])}</span>
        <h1 class="article__title">{e(a['title'])}</h1>
        <p class="article__meta">Par <a href="{prefix}index.html#apropos">Clotilde Grandjean</a>, coach en évolution personnelle · <time datetime="{a['date']}">{date_fr(a['date'])}</time></p>
      </div>
    </header>
    <div class="container article__container article__content">
      <p class="article__intro">{e(a['intro'])}</p>
{body}
      <p class="question">{e(a['question'])}</p>
      <aside class="article__cta">
        <p class="script">Envie d'en parler ?</p>
        <p>Je vous propose un <strong>appel découverte offert de 15 minutes</strong> pour faire le point, à Orléans, à Paris ou en visio.</p>
        <a href="{prefix}index.html#rdv" class="btn btn--pink">Réserver mon appel découverte</a>
      </aside>
    </div>
  </article>

  <section class="section blog blog--related">
    <div class="container">
      <h2 class="h2" style="text-align:center">À lire <span class="pink">aussi</span></h2>
      <div class="posts">
{chr(10).join(card(x, prefix) for x in related)}
      </div>
    </div>
  </section>
</main>
""" + footer(prefix))


def listing_page():
    prefix = "../"
    url = f"{SITE_URL}/inspirations/"
    ld = {
        "@context": "https://schema.org", "@type": "Blog", "name": "Inspirations, le blog de Rebondir • Grandir",
        "url": url, "inLanguage": "fr-FR",
        "blogPost": [{"@type": "BlogPosting", "headline": a["title"],
                      "url": f"{SITE_URL}/inspirations/{a['slug']}/", "datePublished": a["date"]}
                     for a in ARTICLES],
    }
    return (head("Blog coaching, parentalité & hypersensibilité | Rebondir Grandir",
                 "Articles de Clotilde Grandjean, coach à Orléans : parentalité positive, Famille 2.0, hypersensibilité, Communication NonViolente et changement personnel.",
                 url, prefix, extra_ld=[ld])
            + header(prefix) + f"""
<main>
  <section class="section blog">
    <div class="container">
      <div class="section__head">
        <span class="tag">Le blog</span>
        <h1 class="h2">Inspirations : <span class="pink">coaching, parentalité &amp; hypersensibilité</span></h1>
        <p>Des réflexions du quotidien pour avancer, seul ou en famille.</p>
      </div>
      <div class="posts">
{chr(10).join(card(a, prefix, "h2") for a in ARTICLES)}
      </div>
    </div>
  </section>
</main>
""" + footer(prefix))


def sitemap():
    today = date.today().isoformat()
    urls = [(f"{SITE_URL}/", today, "1.0"), (f"{SITE_URL}/inspirations/", ARTICLES[0]["date"], "0.8")]
    urls += [(f"{SITE_URL}/inspirations/{a['slug']}/", a.get("updated", a["date"]), "0.7") for a in ARTICLES]
    urls += [(f"{SITE_URL}/mentions-legales.html", today, "0.1")]
    items = "\n".join(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod><priority>{p}</priority></url>"
                      for u, d, p in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n'


def main():
    for a in ARTICLES:
        out = ROOT / "inspirations" / a["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(article_page(a), encoding="utf-8")
    (ROOT / "inspirations" / "index.html").write_text(listing_page(), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")

    # Cartes des 3 derniers articles sur l'accueil
    idx = ROOT / "index.html"
    src = idx.read_text(encoding="utf-8")
    cards = "\n".join(card(a, "") for a in ARTICLES[:3])
    src, n = re.subn(r"(<!-- ARTICLES:DEBUT[^>]*-->\n).*?(<!-- ARTICLES:FIN -->)",
                     lambda m: m.group(1) + cards + "\n" + m.group(2), src, flags=re.S)
    if n != 1:
        sys.exit("Marqueurs ARTICLES:DEBUT / ARTICLES:FIN introuvables dans index.html")
    idx.write_text(src, encoding="utf-8")
    print(f"{len(ARTICLES)} articles générés, /inspirations/, sitemap.xml et accueil mis à jour.")


if __name__ == "__main__":
    main()
