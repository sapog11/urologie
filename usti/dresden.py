# -*- coding: utf-8 -*-
"""Дрезден: SEO и блок для пациентов из Саксонии на сайте филиала в Усти.

Усти-над-Лабем — ближайший к Дрездену чешский город с нашей амбулаторией:
около часа на машине (A17 / D8) или около 45 минут на поезде Eurocity
Dresden Hbf → Ústí nad Labem hl. n. Подключается из usti/build.py:

  • немецкая страница: заголовок, описание и ключевые слова под Дрезден,
    блок «Aus Dresden in etwa einer Stunde» под плашкой предзаписи, вопросы
    в FAQ и в разметке FAQPage, Дрезден и Саксония в areaServed;
  • русская страница (корень и /ru/): такой же блок и вопрос для
    русскоговорящих из Дрездена;
  • отдельная посадочная страница /dresden/ на немецком — со своим текстом,
    а не копией /de/, чтобы не было дублей в выдаче.

Про языки — только правда: врач принимает на русском, чешском и английском,
по телефону отвечают на русском, чешском и английском. Немецкий не обещаем.
"""
import json
import re

AREA = [
    {"@type": "City", "name": "Dresden"},
    {"@type": "City", "name": "Pirna"},
    {"@type": "City", "name": "Freital"},
    {"@type": "City", "name": "Heidenau"},
    {"@type": "AdministrativeArea", "name": "Sachsen"},
    {"@type": "City", "name": "Ústí nad Labem"},
    {"@type": "Country", "name": "CZ"},
]

SEO = {
    'de': {
        'title': 'Urologe bei Dresden — 1 Stunde Fahrt, russischsprachig, schnelle Termine | MenCare Ústí',
        'social': 'Urologe bei Dresden — 1 Stunde Fahrt, russischsprachiger Arzt, schnelle Termine',
        'desc': ('Private urologische Praxis MenCare in Ústí nad Labem — etwa 1 Stunde von Dresden '
                 '(A17/D8 oder Eurocity). Russischsprachiger Urologe, Termine ohne Überweisung und ohne '
                 'monatelange Wartezeit: dienstags und mittwochs 14–18 Uhr ab Februar. '
                 'Erektionsstörungen, STD-Tests, Prostata. Jetzt online anmelden.'),
        'keywords': ('Urologe Dresden, Urologe Dresden russisch, russischsprachiger Urologe Dresden, '
                     'Urologe Dresden schneller Termin, Urologe ohne Überweisung Dresden, Urologe Dresden '
                     'ohne Wartezeit, Urologe Tschechien Grenze, Urologe Ústí nad Labem, Urologe nahe Dresden, '
                     'Urologe Pirna, Urologe Sachsen russisch, Arzt russisch Dresden, russischer Arzt Dresden, '
                     'Erektionsstörung Dresden, erektile Dysfunktion Behandlung Dresden, STD Test Dresden, '
                     'Geschlechtskrankheiten Test Dresden anonym, Prostata Untersuchung Dresden, '
                     'Frenuloplastik, Vorhautbändchen zu kurz, Männerarzt Dresden, Androloge Dresden, '
                     'Urologie Tschechien, Arzt in Tschechien Termin, MenCare Ústí'),
    },
}
RU_KEYWORDS = ('уролог Дрезден, русскоговорящий уролог Дрезден, русский уролог Дрезден, уролог Германия '
               'на русском, уролог рядом с Дрезденом, уролог Саксония на русском, врач на русском Дрезден, '
               'уролог без направления Германия, ')

BLOCK = {
    'de': '''
    <section class="dd" id="dresden" aria-labelledby="dd-title">
      <h2 class="dd__title" id="dd-title">Aus Dresden in etwa einer Stunde</h2>
      <p class="dd__lead">In Dresden wartet man auf einen Urologentermin oft Wochen oder Monate. Bei uns in
        Ústí nad Labem — gleich hinter der Grenze — bekommen Sie einen Termin in wenigen Tagen, ohne Überweisung,
        bei einem Urologen, der <strong>Russisch</strong> spricht.</p>
      <ul class="dd__facts">
        <li><span>🚗</span><div><b>ca. 1 Stunde mit dem Auto</b> — über die A17 und die D8, etwa 75 km</div></li>
        <li><span>🚆</span><div><b>ca. 45 Minuten mit dem Zug</b> — Eurocity Dresden Hbf → Ústí nad Labem hl. n.</div></li>
        <li><span>🗣</span><div><b>Russischsprachiger Arzt</b> — Gespräch auf Russisch, Tschechisch oder Englisch, ohne Dolmetscher</div></li>
        <li><span>⏱</span><div><b>Schnelle Termine</b> — dienstags und mittwochs 14–18 Uhr, ab Februar; Vorab-Anmeldung läuft</div></li>
        <li><span>📄</span><div><b>Ohne Überweisung</b> — Privatpraxis; Sie erhalten eine Rechnung, die Sie Ihrer Krankenkasse oder Versicherung vorlegen können</div></li>
      </ul>
      <div class="dd__actions">
        <button class="dd__btn" type="button" data-appointment-btn>🗓 Online anmelden</button>
        <a class="dd__btn dd__btn--ghost" href="tel:+420733551133">☎ +420 733 55 11 33</a>
      </div>
      <p class="dd__note">Bei der Anmeldung in der App ZORYX bitte mit eigener E-Mail registrieren und den Namen in
        lateinischen Buchstaben wie im Reisepass angeben — so geht die Aufnahme in der Praxis schneller.</p>
    </section>
''',
    'ru': '''
    <section class="dd" id="dresden" aria-labelledby="dd-title">
      <h2 class="dd__title" id="dd-title">Из Дрездена — около часа</h2>
      <p class="dd__lead">Живёте в Дрездене или Саксонии? В Германии к урологу часто ждут неделями. Усти-над-Лабем —
        сразу за границей: термин через несколько дней, без направления, и врач говорит <strong>по-русски</strong>.</p>
      <ul class="dd__facts">
        <li><span>🚗</span><div><b>около часа на машине</b> — по A17 и D8, примерно 75 км</div></li>
        <li><span>🚆</span><div><b>около 45 минут на поезде</b> — Eurocity Dresden Hbf → Ústí nad Labem hl. n.</div></li>
        <li><span>🗣</span><div><b>русскоговорящий уролог</b> — без переводчика и недопонимания</div></li>
        <li><span>⏱</span><div><b>быстрые термины</b> — вторник и среда 14:00–18:00, с февраля; идёт предзапись</div></li>
        <li><span>📄</span><div><b>без направления</b> — частный приём; выдаём счёт, который можно подать в свою страховую</div></li>
      </ul>
      <div class="dd__actions">
        <button class="dd__btn" type="button" data-appointment-btn>🗓 Записаться онлайн</button>
        <a class="dd__btn dd__btn--ghost" href="tel:+420733551133">☎ +420 733 55 11 33</a>
      </div>
    </section>
''',
}

CSS = '''<style id="dd-css">
.dd{max-width:860px;margin:0 auto 40px;padding:28px 28px 30px;border-radius:14px;background:#faf5e8;
  border:1px solid rgba(120,95,55,.22);box-shadow:0 1px 2px rgba(92,70,38,.07),0 14px 30px -20px rgba(92,70,38,.55)}
.dd__title{margin:0 0 10px;text-align:center;color:#113f36;font-size:clamp(24px,4.6vw,32px)}
.dd__lead{margin:0 auto 18px;max-width:680px;text-align:center;font-size:16.5px;line-height:1.65;color:#2E3836}
.dd__facts{list-style:none;margin:0 0 20px;padding:0;display:grid;gap:10px}
.dd__facts li{display:grid;grid-template-columns:30px 1fr;gap:10px;align-items:start;font-size:15.5px;line-height:1.5;color:#2E3836}
.dd__facts li span{font-size:20px;line-height:1.2}
.dd__facts b{color:#113f36}
.dd__actions{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.dd__btn{display:inline-flex;align-items:center;justify-content:center;padding:13px 26px;border-radius:48px;
  border:2px solid #113f36;background:#113f36;color:#fff;font:inherit;font-size:16px;font-weight:700;text-decoration:none;cursor:pointer}
.dd__btn--ghost{background:transparent;color:#113f36}
.dd__note{margin:16px auto 0;max-width:680px;text-align:center;font-size:13.5px;line-height:1.5;color:#5b5b5b}
@media (max-width:600px){.dd{padding:22px 18px 24px}.dd__lead{text-align:left;font-size:16px}.dd__btn{flex:1 1 100%}}
</style>'''

FAQ = {
    'de': [
        ('Wie weit ist die Praxis von Dresden entfernt?',
         'Ústí nad Labem liegt etwa 75 km von Dresden entfernt: mit dem Auto über die A17 und die D8 ca. 1 Stunde, '
         'mit dem Eurocity ab Dresden Hbf ca. 45 Minuten. Die Praxis ist in der Poliklinika U Vlečky, U Vlečky 3086/6.'),
        ('Brauche ich eine Überweisung oder eine tschechische Versicherung?',
         'Nein. Wir sind eine Privatpraxis: Sie melden sich direkt an, ohne Überweisung. Sie bezahlen den Termin vor Ort '
         'und erhalten eine Rechnung, die Sie Ihrer Krankenkasse oder privaten Versicherung zur möglichen Erstattung vorlegen können.'),
        ('In welcher Sprache findet der Termin statt?',
         'Der Urologe spricht Russisch, Tschechisch und Englisch — ein Gespräch ohne Dolmetscher. Am Telefon sprechen wir '
         'ebenfalls Russisch, Tschechisch und Englisch.'),
        ('Wie schnell bekomme ich einen Termin?',
         'Die Praxis in Ústí nad Labem ist ab Februar dienstags und mittwochs von 14 bis 18 Uhr geöffnet. Die Vorab-Anmeldung '
         'läuft schon — wählen Sie online eine Zeit in der App ZORYX oder rufen Sie +420 733 55 11 33 an.'),
    ],
    'ru': [
        ('Как добраться из Дрездена?',
         'Усти-над-Лабем — примерно в 75 км от Дрездена: на машине по A17 и D8 около часа, на поезде Eurocity от Dresden Hbf '
         'около 45 минут. Амбулатория — в поликлинике U Vlečky, U Vlečky 3086/6. Врач говорит по-русски, направление не нужно; '
         'выдаём счёт, который можно подать в немецкую страховую.'),
    ],
}


def _add_faq(s, lang):
    items = FAQ.get(lang)
    if not items:
        return s
    m = re.search(r'<ul class="faq__list[^"]*"[^>]*>', s)
    if not m:
        return s
    pre = '../' if 'src="../assets/icons/icon-arrow-down-gray.svg"' in s else ''
    icon = '<img class="faq__icon" src="%sassets/icons/icon-arrow-down-gray.svg" alt="" width="24" height="24">' % pre
    li = ''.join('\n          <li class="faq__item"><button class="faq__question" type="button">%s%s</button>'
                 '<div class="faq__answer"><div class="faq__answer-inner">%s</div></div></li>' % (q, icon, a)
                 for q, a in items)
    s = s[:m.end()] + li + s[m.end():]
    mm = re.search(r'(<script type="application/ld\+json">\s*)(\{[^<]*?"@type": "FAQPage".*?)(\s*</script>)', s, re.S)
    if mm:
        d = json.loads(mm.group(2))
        d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                           for q, a in items] + d['mainEntity']
        s = s[:mm.start(2)] + json.dumps(d, ensure_ascii=False, indent=2) + s[mm.end(2):]
    return s


def apply(s, lang):
    """Called by build.py after the Ústí page is built. lang: 'de' or 'ru'."""
    if lang not in BLOCK:
        return s
    # Dresden and Saxony in the clinic's service area
    s = re.sub(r'("@type": "MedicalBusiness",\s*"name": "MenCare[^"]*",(?:(?!"@type": "MedicalBusiness").)*?)"areaServed": "CZ"',
               lambda m: m.group(1) + '"areaServed": ' + json.dumps(AREA, ensure_ascii=False), s, count=1, flags=re.S)
    if lang == 'ru':
        s = re.sub(r'(<meta name="keywords" content=")', r'\g<1>' + RU_KEYWORDS, s, count=1)
    s = s.replace('</head>', CSS + '\n</head>', 1)
    # under the pre-registration banner
    end = s.find('</div>', s.find('class="usti-pre"'))
    if end > 0:
        end = s.find('\n', end) + 1
        s = s[:end] + BLOCK[lang] + s[end:]
    return _add_faq(s, lang)


LANDING = '''<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <title>Urologe für Dresden — russischsprachig, 1 Stunde entfernt, Termin ohne Überweisung | MenCare</title>
  <meta name="description" content="Urologe für Patienten aus Dresden und Sachsen: MenCare in Ústí nad Labem, etwa 1 Stunde Fahrt. Russischsprachiger Arzt, schnelle Termine ohne Überweisung, Erektionsstörungen, STD-Tests, Prostata, Frenuloplastik. Online anmelden.">
  <meta name="keywords" content="Urologe Dresden, Urologe Dresden russisch, russischsprachiger Urologe Dresden, Urologe Dresden schneller Termin, Urologe ohne Überweisung, Urologe Tschechien, Urologe Ústí nad Labem, Urologe Pirna, russischer Arzt Dresden, Erektionsstörung Dresden, STD Test Dresden, Prostata Untersuchung Dresden">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="https://usti.mencare.cz/dresden/">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Urologe für Dresden — russischsprachig, 1 Stunde entfernt">
  <meta property="og:description" content="MenCare in Ústí nad Labem: schnelle Termine ohne Überweisung, russischsprachiger Urologe, etwa 1 Stunde von Dresden.">
  <meta property="og:url" content="https://usti.mencare.cz/dresden/">
  <meta property="og:image" content="https://usti.mencare.cz/green-logo.svg">
  <meta property="og:locale" content="de_DE">
  <link href="https://fonts.googleapis.com/css2?family=Ubuntu:wght@400;500;700&display=swap" rel="stylesheet">
  <script type="application/ld+json">
{ld}
  </script>
  <script type="application/ld+json">
{faq}
  </script>
  <style>
    *{{box-sizing:border-box}}
    body{{margin:0;font-family:Ubuntu,"Segoe UI",sans-serif;color:#2E3836;background:#efe4cc url("/assets/img/parchment.webp") repeat;background-size:512px}}
    .top{{display:flex;align-items:center;justify-content:space-between;gap:12px;max-width:920px;margin:0 auto;padding:16px}}
    .top img{{height:40px;width:auto;display:block}}
    .top a{{color:#113f36;font-weight:700;text-decoration:none}}
    main{{max-width:920px;margin:0 auto;padding:0 16px 48px}}
    h1{{color:#113f36;font-size:clamp(28px,6vw,42px);line-height:1.15;margin:8px 0 14px}}
    .lead{{font-size:18px;line-height:1.65;margin:0 0 26px}}
    .sheet{{background:#faf5e8;border:1px solid rgba(120,95,55,.22);border-radius:14px;padding:24px 26px;margin:0 0 22px;
      box-shadow:0 1px 2px rgba(92,70,38,.07),0 14px 30px -20px rgba(92,70,38,.55)}}
    h2{{color:#113f36;font-size:24px;margin:0 0 12px}}
    p,li{{font-size:16px;line-height:1.65}}
    ul{{padding-left:20px;margin:0}}
    .row{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}}
    .k{{font-size:26px}}
    .cta{{display:flex;flex-wrap:wrap;gap:12px;margin-top:8px}}
    .btn{{display:inline-flex;align-items:center;justify-content:center;padding:14px 28px;border-radius:999px;border:2px solid #113f36;
      background:#113f36;color:#fff;font-weight:700;text-decoration:none;font-size:16px}}
    .btn--ghost{{background:transparent;color:#113f36}}
    @media (max-width:600px){{.btn{{flex:1 1 100%}}.sheet{{padding:20px 18px}}}}
    table{{width:100%;border-collapse:collapse}} td{{padding:9px 4px;border-bottom:1px solid rgba(120,95,55,.2);font-size:15.5px}}
    td:last-child{{text-align:right;font-weight:700;color:#113f36;white-space:nowrap}}
  </style>
</head>
<body>
  <header class="top">
    <a href="/de/"><img src="/assets/icons/icon-logo-full.svg" alt="MenCare" width="122" height="38"></a>
    <a href="/de/">Zur Praxis →</a>
  </header>
  <main>
    <h1>Urologe für Dresden — eine Stunde entfernt, Termin in wenigen Tagen</h1>
    <p class="lead">Auf einen Termin beim Urologen wartet man in Dresden oft Wochen oder Monate. Die Praxis MenCare in
      <strong>Ústí nad Labem</strong> liegt gleich hinter der Grenze: <strong>ca. 1 Stunde mit dem Auto</strong>,
      <strong>ca. 45 Minuten mit dem Eurocity</strong>. Ohne Überweisung, ohne lange Wartezeit — und der Arzt spricht
      <strong>Russisch</strong>.</p>
    <div class="cta" style="margin-bottom:26px">
      <a class="btn" href="/de/?book=1">🗓 Online anmelden</a>
      <a class="btn btn--ghost" href="tel:+420733551133">☎ +420 733 55 11 33</a>
    </div>

    <div class="row">
      <section class="sheet"><div class="k">🚗</div><h2>Anfahrt</h2>
        <p>Über die A17 und die D8, etwa 75 km — rund eine Stunde. Mit dem Zug: Eurocity ab Dresden Hbf bis
        Ústí nad Labem hl. n., ca. 45 Minuten. Adresse: Poliklinika U Vlečky, U Vlečky 3086/6, Ústí nad Labem.</p></section>
      <section class="sheet"><div class="k">🗣</div><h2>Russischsprachiger Arzt</h2>
        <p>Der Urologe spricht Russisch, Tschechisch und Englisch. Sie erklären Ihre Beschwerden in Ihren eigenen Worten —
        ohne Dolmetscher und ohne Missverständnisse.</p></section>
      <section class="sheet"><div class="k">⏱</div><h2>Schnelle Termine</h2>
        <p>Ab Februar dienstags und mittwochs von 14 bis 18 Uhr. Die Vorab-Anmeldung läuft schon: Zeit online wählen
        oder anrufen — wir halten sie für Sie frei.</p></section>
    </div>

    <section class="sheet">
      <h2>Womit Sie zu uns kommen können</h2>
      <ul>
        <li><b>Erektionsstörungen und Potenz</b> — Ursachen finden und behandeln, diskret</li>
        <li><b>Test auf Geschlechtskrankheiten</b> nach einem ungeschützten Kontakt — Abstrich, bei Bedarf HIV und Syphilis</li>
        <li><b>Prostata</b> — Prostatitis, gutartige Vergrößerung, Vorsorge</li>
        <li><b>Zu kurzes Vorhautbändchen</b> — Frenuloplastik, ambulant</li>
        <li><b>Vorsorgeuntersuchung</b> beim Urologen mit Ultraschall</li>
      </ul>
    </section>

    <section class="sheet">
      <h2>Preise</h2>
      <table>
        <tr><td>Untersuchung beim Urologen (Beratung, Untersuchung, Ultraschall)</td><td>2 500 Kč</td></tr>
        <tr><td>Abstrich auf Geschlechtskrankheiten (zzgl. Untersuchung)</td><td>3 500 Kč</td></tr>
        <tr><td>Frenuloplastik (ambulant)</td><td>17 000 Kč</td></tr>
      </table>
      <p style="margin:12px 0 0">Privatpraxis: Sie bezahlen vor Ort und erhalten eine Rechnung, die Sie Ihrer Krankenkasse oder
        privaten Versicherung zur möglichen Erstattung vorlegen können. Eine Überweisung ist nicht nötig.</p>
    </section>

    <section class="sheet">
      <h2>So melden Sie sich an</h2>
      <p>Online in der App <b>ZORYX</b> — bitte mit Ihrer eigenen E-Mail registrieren und Vor- und Nachnamen in
        lateinischen Buchstaben wie im Reisepass angeben. Oder rufen Sie an: +420 733 55 11 33 (Russisch, Tschechisch, Englisch).</p>
      <div class="cta" style="margin-top:14px">
        <a class="btn" href="/de/?book=1">🗓 Jetzt anmelden</a>
        <a class="btn btn--ghost" href="/de/">Mehr über die Praxis</a>
      </div>
    </section>
  </main>
  <script src="/js/winter.js" defer></script>
</body>
</html>
'''


def landing():
    ld = {
        '@context': 'https://schema.org', '@type': 'MedicalClinic', 'name': 'MenCare Ústí nad Labem',
        'url': 'https://usti.mencare.cz/dresden/', 'telephone': '+420733551133', 'email': 'info@mencare.cz',
        'medicalSpecialty': 'Urology', 'availableLanguage': ['ru', 'cs', 'en'], 'isAcceptingNewPatients': True,
        'address': {'@type': 'PostalAddress', 'streetAddress': 'U Vlečky 3086/6', 'addressLocality': 'Ústí nad Labem',
                    'postalCode': '400 01', 'addressRegion': 'Ústecký kraj', 'addressCountry': 'CZ'},
        'areaServed': AREA,
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Tuesday', 'Wednesday'],
                                       'opens': '14:00', 'closes': '18:00'}],
    }
    faq = {'@context': 'https://schema.org', '@type': 'FAQPage',
           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                          for q, a in FAQ['de']]}
    return LANDING.format(ld=json.dumps(ld, ensure_ascii=False, indent=2), faq=json.dumps(faq, ensure_ascii=False, indent=2))
