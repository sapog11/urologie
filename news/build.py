"""Static, indexable pages for the articles in news/articles.json.

The news strip renders articles with JavaScript, which search engines barely
see. This writes one plain HTML page per article and language:

    ru/articles/<slug>.html
    ua/articles/<slug>.html   (Ukrainian lives under /ua/)
    cs/articles/<slug>.html
    en/articles/<slug>.html

each with its own title, description, canonical, hreflang alternates and
Article structured data, and adds them to sitemap.xml and sitemap-yandex.xml.
The cards in the strip link to these pages, so crawlers follow them while
visitors still get the in-page reader.

Run after editing articles.json:  python3 news/build.py
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://mencare.cz'
LANGS = {  # text key -> (folder, html lang, og locale)
    'ru': ('ru', 'ru', 'ru_RU'),
    'uk': ('ua', 'uk', 'uk_UA'),
    'cs': ('cs', 'cs', 'cs_CZ'),
    'en': ('en', 'en', 'en_GB'),
}
T = {
    'home': {'ru': 'На главную', 'uk': 'На головну', 'cs': 'Na hlavní stránku', 'en': 'Home'},
    'book': {'ru': '🗓 Записаться онлайн', 'uk': '🗓 Записатися онлайн', 'cs': '🗓 Objednat se online', 'en': '🗓 Book online'},
    'more': {'ru': 'Другие статьи', 'uk': 'Інші статті', 'cs': 'Další články', 'en': 'More articles'},
    'news': {'ru': 'Новости амбулатории', 'uk': 'Новини амбулаторії', 'cs': 'Novinky ordinace', 'en': 'Clinic news'},
    'note': {'ru': 'Статья носит информационный характер и не заменяет консультацию врача.',
             'uk': 'Стаття має інформаційний характер і не замінює консультацію лікаря.',
             'cs': 'Článek má informativní charakter a nenahrazuje konzultaci s lékařem.',
             'en': 'This article is for information and does not replace a consultation with a doctor.'},
}
MONTHS = {
    'ru': ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'],
    'uk': ['січня', 'лютого', 'березня', 'квітня', 'травня', 'червня', 'липня', 'серпня', 'вересня', 'жовтня', 'листопада', 'грудня'],
    'cs': ['ledna', 'února', 'března', 'dubna', 'května', 'června', 'července', 'srpna', 'září', 'října', 'listopadu', 'prosince'],
    'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
}


def esc(s):
    return html.escape(str(s), quote=True)


def date_text(iso, lang):
    y, m, d = iso[:10].split('-')
    if lang == 'en':
        return f'{int(d)} {MONTHS[lang][int(m) - 1]} {y}'
    return f'{int(d)}. {MONTHS[lang][int(m) - 1]} {y}' if lang == 'cs' else f'{int(d)} {MONTHS[lang][int(m) - 1]} {y}'


def render(md):
    """ZORYX's light Markdown, the same rules as js/news-strip.js."""
    out = []
    for block in re.split(r'\n\s*\n', md or ''):
        h = esc(block.strip())
        h = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', h)
        h = re.sub(r'(https?://[^\s<]+[^\s<.,;:!?)])', r'<a href="\1" rel="noopener">\1</a>', h)
        h = h.replace('\n', '<br>')
        if re.fullmatch(r'<strong>[^<]*</strong>', h):
            out.append('<h2>' + re.sub(r'</?strong>', '', h) + '</h2>')
        else:
            out.append('<p>' + h + '</p>')
    return '\n'.join(out)


def url(lang, slug):
    return f'{SITE}/{LANGS[lang][0]}/articles/{slug}.html'


PAGE = """<!doctype html>
<html lang="{hl}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <title>{title} | MenCare clinic</title>
  <meta name="description" content="{desc}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
{alternates}
  <meta property="og:type" content="article">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{image}">
  <meta property="og:site_name" content="MenCare clinic">
  <meta property="og:locale" content="{locale}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,700;1,500&family=Ubuntu:wght@400;500;700&display=swap" rel="stylesheet">
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-3P17G2KE8C"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-3P17G2KE8C');</script>
  <script type="application/ld+json">
{ld}
  </script>
  <style>
    :root {{ --ink:#4a3018; --green:#113f36; }}
    * {{ box-sizing: border-box; }}
    body {{ margin:0; font-family:Ubuntu,"Segoe UI",sans-serif; color:#3b2b1a; background:#efe4cc url("/assets/img/parchment.webp") repeat; background-size:512px; }}
    .top {{ display:flex; align-items:center; justify-content:space-between; gap:12px; max-width:860px; margin:0 auto; padding:16px; }}
    .top img {{ height:40px; width:auto; display:block; }}
    .top a {{ color:var(--green); font-weight:700; text-decoration:none; }}
    .sheet {{ max-width:860px; margin:0 auto 40px; padding:24px 20px 34px; background:#f6ecd6 url("/assets/img/parchment.webp") repeat; background-size:512px; border:1px solid rgba(74,48,24,.25); border-radius:4px; box-shadow:0 26px 50px -30px rgba(74,48,24,.6); }}
    @media (min-width:700px) {{ .sheet {{ padding:44px 56px 48px; }} }}
    .date {{ font-family:"Cormorant Garamond",Georgia,serif; font-style:italic; font-size:16px; color:rgba(74,48,24,.75); }}
    h1 {{ font-family:"Cormorant Garamond",Georgia,serif; font-size:clamp(30px,6vw,44px); line-height:1.1; margin:6px 0 18px; color:#2f1e0e; }}
    .lead {{ font-size:18px; line-height:1.6; margin:0 0 20px; color:#3b2b1a; }}
    figure {{ margin:0 0 24px; padding:8px; border:1px solid rgba(74,48,24,.35); outline:1px solid rgba(74,48,24,.15); outline-offset:3px; background:rgba(255,250,238,.55); }}
    figure img {{ display:block; width:100%; height:auto; }}
    article h2 {{ font-family:"Cormorant Garamond",Georgia,serif; font-size:26px; margin:28px 0 8px; color:#2f1e0e; }}
    article p {{ font-size:17px; line-height:1.75; margin:0 0 14px; }}
    article strong {{ color:#2f1e0e; }}
    article a {{ color:var(--green); }}
    .cta {{ display:flex; flex-wrap:wrap; gap:12px; margin-top:28px; padding-top:20px; border-top:1px solid rgba(74,48,24,.25); }}
    .btn {{ display:inline-flex; align-items:center; justify-content:center; padding:13px 26px; border-radius:999px; border:2px solid var(--green); background:var(--green); color:#fff; font-weight:700; text-decoration:none; }}
    .btn--ghost {{ background:transparent; color:var(--green); }}
    @media (max-width:600px) {{ .btn {{ flex:1 1 100%; }} }}
    .note {{ font-size:13px; color:rgba(59,43,26,.7); margin-top:18px; }}
    .more {{ max-width:860px; margin:0 auto 48px; padding:0 16px; }}
    .more h2 {{ font-family:"Cormorant Garamond",Georgia,serif; font-size:28px; color:#2f1e0e; margin:0 0 12px; }}
    .more ul {{ list-style:none; margin:0; padding:0; display:grid; gap:10px; }}
    .more a {{ display:block; padding:14px 18px; background:rgba(255,250,238,.6); border:1px solid rgba(74,48,24,.25); border-radius:4px; color:var(--green); font-weight:700; text-decoration:none; }}
  </style>
</head>
<body>
  <header class="top">
    <a href="/{dir}/"><img src="/assets/icons/icon-logo-full.svg" alt="MenCare clinic" width="122" height="38"></a>
    <a href="/{dir}/#news">← {home}</a>
  </header>
  <main class="sheet">
    <article>
      <span class="date">{date}</span>
      <h1>{title}</h1>
      <p class="lead">{desc}</p>
      <figure><img src="{img}" alt="{title}" width="1200" height="800"></figure>
{body}
    </article>
    <div class="cta">
      <a class="btn" href="/{dir}/?book=1">{book}</a>
      <a class="btn btn--ghost" href="tel:+420733551133">☎ +420 733 55 11 33</a>
    </div>
    <p class="note">{note}</p>
  </main>
{more}
  <script src="/js/winter.js" defer></script>
</body>
</html>
"""


def build():
    data = json.load(open(os.path.join(ROOT, 'news', 'articles.json'), encoding='utf-8'))
    arts = [a for a in data['articles'] if a.get('slug')]
    urls = []
    for a in arts:
        for lang, (folder, hl, locale) in LANGS.items():
            title = a['title'].get(lang)
            if not title:
                continue
            desc = a['description'][lang]
            u = url(lang, a['slug'])
            urls.append(u)
            alternates = '\n'.join(
                f'  <link rel="alternate" hreflang="{LANGS[l][1]}" href="{url(l, a["slug"])}">'
                for l in LANGS if a['title'].get(l))
            # x-default: кому ни один из языков не подошёл, показываем русскую —
            # без неё поисковик выбирает языковую версию сам и часто не ту
            if a['title'].get('ru'):
                alternates += f'\n  <link rel="alternate" hreflang="x-default" href="{url("ru", a["slug"])}">'
            ld = {
                '@context': 'https://schema.org',
                '@type': 'MedicalWebPage',
                'name': title,
                'description': desc,
                'url': u,
                'inLanguage': hl,
                'image': SITE + a['photoUrl'],
                'datePublished': a['createdAt'],
                'dateModified': a.get('updatedAt', a['createdAt']),
                'lastReviewed': a['createdAt'][:10],
                'audience': {'@type': 'PeopleAudience', 'suggestedGender': 'male'},
                'specialty': 'Urology',
                'publisher': {'@type': 'MedicalBusiness', 'name': 'MenCare clinic', 'url': SITE + '/',
                              'telephone': '+420733551133',
                              'address': {'@type': 'PostalAddress', 'streetAddress': 'Pod Barvířkou 593/10',
                                          'addressLocality': 'Praha 5', 'addressCountry': 'CZ'}},
                'mainEntity': {'@type': 'Article', 'headline': title, 'description': desc,
                               'image': SITE + a['photoUrl'], 'datePublished': a['createdAt'],
                               'author': {'@type': 'Organization', 'name': 'MenCare clinic', 'url': SITE + '/'}},
            }
            crumbs = {
                '@context': 'https://schema.org',
                '@type': 'BreadcrumbList',
                'itemListElement': [
                    {'@type': 'ListItem', 'position': 1, 'name': T['home'][lang],
                     'item': f'{SITE}/{folder}/'},
                    {'@type': 'ListItem', 'position': 2, 'name': T['news'][lang],
                     'item': f'{SITE}/{folder}/#news'},
                    {'@type': 'ListItem', 'position': 3, 'name': title},
                ],
            }

            others = [o for o in arts if o is not a and o['title'].get(lang)]
            more = ''
            if others:
                more = ('  <nav class="more"><h2>' + T['more'][lang] + '</h2><ul>' +
                        ''.join(f'<li><a href="/{folder}/articles/{o["slug"]}.html">{esc(o["title"][lang])}</a></li>' for o in others) +
                        '</ul></nav>')
            page = PAGE.format(
                hl=hl, title=esc(title), desc=esc(desc), url=u, alternates=alternates,
                image=SITE + a['photoUrl'], locale=locale, ld=json.dumps(ld, ensure_ascii=False, indent=2)
                + '\n  </script>\n  <script type="application/ld+json">\n  '
                + json.dumps(crumbs, ensure_ascii=False, indent=2),
                dir=folder, home=T['home'][lang], date=date_text(a['createdAt'], lang),
                img=a['photoUrl'], body=render(a['content'][lang]), book=T['book'][lang],
                note=T['note'][lang], more=more)
            os.makedirs(os.path.join(ROOT, folder, 'articles'), exist_ok=True)
            open(os.path.join(ROOT, folder, 'articles', a['slug'] + '.html'), 'w', encoding='utf-8').write(page)

    # sitemaps: replace the generated block, keep everything else
    for name in ('sitemap.xml', 'sitemap-yandex.xml'):
        p = os.path.join(ROOT, name)
        s = open(p, encoding='utf-8').read()
        s = re.sub(r'\s*<!-- articles:start -->.*?<!-- articles:end -->', '', s, flags=re.S)
        lastmod = max(a['createdAt'][:10] for a in arts)
        block = '\n  <!-- articles:start -->\n' + ''.join(
            f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{lastmod}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n'
            for u in urls) + '  <!-- articles:end -->\n'
        s = s.replace('</urlset>', block + '</urlset>')
        open(p, 'w', encoding='utf-8').write(s)
    print(len(urls), 'article pages')


if __name__ == '__main__':
    build()
