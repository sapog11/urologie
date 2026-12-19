# -*- coding: utf-8 -*-
"""Посадочные страницы под отдельные запросы.

Главная страница отвечает сразу на всё — и потому проигрывает странице,
которая отвечает на одно. У соседей по выдаче (Dobro Clinic) под «уролог
Прага» сделан отдельный адрес /services/urolog/, у нас такого не было.

Каждая страница собирается из языковой версии сайта: шапка, подвал, модалка
записи, стили и скрипты берутся как есть, а первый экран и <main> целиком
заменяются своим текстом. Так страница выглядит родной, но в поиске живёт
отдельно и не повторяет главную — копий текста между своими же страницами
быть не должно, иначе они отнимают позиции друг у друга.

Адрес страницы — папка: /ru/urolog-praha/. Поэтому все относительные ссылки
шаблона («../assets/…») углубляются на уровень.

Запуск:  python landing/build.py
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content  # noqa: E402  (тексты страниц)

sys.stdout.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://mencare.cz'


def esc(t):
    return t.replace('\\', '\\\\').replace('"', '\\"')


def swap_meta(html, name, value, attr='name'):
    """Немецкую и польскую страницы пересобрал HTML-парсер и переставил
    атрибуты местами — ищем оба порядка."""
    for pat, repl in (
        (r'<meta %s="%s" content="[^"]*"' % (attr, re.escape(name)),
         '<meta %s="%s" content="%s"' % (attr, name, value)),
        (r'<meta content="[^"]*" %s="%s"' % (attr, re.escape(name)),
         '<meta content="%s" %s="%s"' % (value, attr, name)),
    ):
        html, n = re.subn(pat, lambda m: repl, html, count=1)
        if n:
            return html
    return html


def faq_block(items, prefix):
    """Видимый список вопросов в разметке сайта."""
    li = ''.join(
        '\n            <li class="faq__item"><button class="faq__question" type="button">%s'
        '<img class="faq__icon" src="%sassets/icons/icon-arrow-down-gray.svg" alt="" '
        'width="24" height="24"></button><div class="faq__answer">'
        '<div class="faq__answer-inner">%s</div></div></li>' % (q, prefix, a)
        for q, a in items)
    return '<ul class="faq__list list-reset">%s\n          </ul>' % li


def faq_json(items):
    body = ',\n'.join(
        '    {\n      "@type": "Question",\n      "name": "%s",\n'
        '      "acceptedAnswer": {\n        "@type": "Answer",\n'
        '        "text": "%s"\n      }\n    }' % (esc(q), esc(re.sub(r'<[^>]+>', '', a)))
        for q, a in items)
    return ('{\n  "@context": "https://schema.org",\n  "@type": "FAQPage",\n'
            '  "mainEntity": [\n%s\n  ]\n}' % body)


def build(page, lang):
    """page — ключ в content.PAGES, lang — папка языка на сайте."""
    data = content.PAGES[page][lang]
    src = os.path.join(ROOT, lang, 'index.html')
    s = io.open(src, encoding='utf-8').read()
    prefix = '../../'

    # 1. Глубже на уровень: страница лежит в своей папке внутри языковой
    s = s.replace('"../', '"' + prefix).replace("'../", "'" + prefix)

    # 2. Первый экран
    s = re.sub(r'(<h1 class="hero__title">).*?(</h1>)',
               lambda m: m.group(1) + data['h1'] + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'(<p class="hero__subtitle">).*?(</p>)',
               lambda m: m.group(1) + data['lead'] + m.group(2), s, count=1, flags=re.S)
    facts = ''.join('\n          <li><span aria-hidden="true">%s</span>%s</li>' % (i, t)
                    for i, t in data['facts'])
    s = re.sub(r'(<ul class="hero__facts list-reset">).*?(</ul>)',
               lambda m: m.group(1) + facts + '\n        ' + m.group(2), s, count=1, flags=re.S)

    # 3. Содержимое страницы
    body = data['body'] + '\n\n    <section class="faq" id="faq">\n      <div class="container">\n' \
           '        <h2 class="section-title faq__title">%s</h2>\n\n        %s\n      </div>\n    </section>' \
           % (data['faq_title'], faq_block(data['faq'], prefix))
    s = re.sub(r'(<main id="main" class="site-main">).*?(</main>)',
               lambda m: m.group(1) + '\n' + body + '\n  ' + m.group(2), s, count=1, flags=re.S)

    # 4. Шапка документа. Разметку главной (FAQ, врачи, организация) убираем
    #    целиком: эта страница про другое, и повторять чужие ответы незачем.
    s = re.sub(r'\s*<!--[^>]*?-->\s*(?=<script type="application/ld\+json">)', '\n  ', s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', s, flags=re.S)

    url = '%s/%s/%s/' % (SITE, lang, data['slug'])
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % data['title'], s, count=1, flags=re.S)
    for nm, at in (('description', 'name'), ('og:description', 'property'),
                   ('twitter:description', 'name')):
        s = swap_meta(s, nm, data['desc'], at)
    for nm, at in (('og:title', 'property'), ('twitter:title', 'name')):
        s = swap_meta(s, nm, data['social'], at)
    s = swap_meta(s, 'keywords', data['keywords'])
    s = swap_meta(s, 'og:url', url, 'property')
    s = re.sub(r'<link rel="canonical"[^>]*>', '<link rel="canonical" href="%s">' % url, s, count=1)
    s = re.sub(r'<link href="[^"]*" rel="canonical"[^>]*>',
               '<link href="%s" rel="canonical"/>' % url, s, count=1)

    # у каждой языковой версии страницы свой адрес — связываем их между собой
    alts = ''.join('\n  <link rel="alternate" hreflang="%s" href="%s/%s/%s/">'
                   % (content.HREFLANG[l], SITE, l, content.PAGES[page][l]['slug'])
                   for l in content.PAGES[page])
    # x-default: кому ни один язык не подошёл, показываем русскую версию —
    # без него поисковик выбирает сам и нередко не ту
    if 'ru' in content.PAGES[page]:
        alts += ('\n  <link rel="alternate" hreflang="x-default" href="%s/ru/%s/">'
                 % (SITE, content.PAGES[page]['ru']['slug']))
    s = re.sub(r'(\s*<link rel="alternate"[^>]*>)+', alts, s, count=1)
    s = re.sub(r'(\s*<link[^>]*rel="alternate"[^>]*/>)+', alts, s, count=1)

    crumbs = ('{\n  "@context": "https://schema.org",\n  "@type": "BreadcrumbList",\n'
              '  "itemListElement": [\n'
              '    { "@type": "ListItem", "position": 1, "name": "%s", "item": "%s/%s/" },\n'
              '    { "@type": "ListItem", "position": 2, "name": "%s" }\n  ]\n}'
              % (content.HOME[lang], SITE, lang, esc(data['crumb'])))
    schema = ('\n  <script type="application/ld+json">\n%s\n  </script>'
              '\n  <script type="application/ld+json">\n%s\n  </script>'
              % (crumbs, faq_json(data['faq'])))
    if data.get('schema'):
        schema = '\n  <script type="application/ld+json">\n%s\n  </script>%s' % (data['schema'], schema)
    s = s.replace('</head>', schema + '\n  ' + content.CSS + '\n</head>', 1)

    out = os.path.join(ROOT, lang, data['slug'])
    os.makedirs(out, exist_ok=True)
    io.open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n').write(s)
    return '%s/%s/ — %d КБ' % (lang, data['slug'], len(s) // 1024)


def sitemap(urls):
    """Дописывает адреса посадочных страниц в общий sitemap.

    Блок помечен комментариями: при следующей сборке он перезаписывается
    целиком, а всё, что заполнено руками, остаётся нетронутым.
    """
    for path in (os.path.join(ROOT, 'sitemap.xml'),
                 os.path.join(ROOT, 'sitemap-yandex.xml')):
        _one_sitemap(path, urls)
    return len(urls)


def _one_sitemap(path, urls):
    s = io.open(path, encoding='utf-8').read()
    today = __import__('datetime').date.today().isoformat()
    block = '  <!-- landing:start -->\n' + ''.join(
        '  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n'
        '    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n  </url>\n'
        % (u, today) for u in urls) + '  <!-- landing:end -->\n'
    if '<!-- landing:start -->' in s:
        s = re.sub(r'  <!-- landing:start -->.*?  <!-- landing:end -->\n', block, s, flags=re.S)
    else:
        s = s.replace('</urlset>', block + '</urlset>')
    io.open(path, 'w', encoding='utf-8', newline='\n').write(s)


def main():
    made = []
    for page in content.PAGES:
        for lang in content.PAGES[page]:
            made.append(build(page, lang))
            print('  ' + made[-1])
    urls = ['%s/%s/%s/' % (SITE, l, content.PAGES[p][l]['slug'])
            for p in content.PAGES for l in content.PAGES[p]]
    print('в sitemap.xml: %d адресов' % sitemap(urls))
    print('готово: %d страниц' % len(made))


if __name__ == '__main__':
    main()
