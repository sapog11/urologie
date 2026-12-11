# -*- coding: utf-8 -*-
"""Сайт филиала в Усти-над-Лабем — usti.mencare.cz.

Отдельный сайт Firebase Hosting, собранный из страниц основного сайта: та же
вёрстка, те же цены и услуги, но другой адрес, другая клиника в ZORYX (своё
расписание и своя резервация) и своё SEO под русскоговорящих в Усти.

Чем филиал отличается от Праги:
  • нет карточек prof. Vlček и doc. Chlumský — ни в разметке, ни в разметке
    Schema.org;
  • адрес U Vlečky 3086/6, Ústí nad Labem (Poliklinika U Vlečky) вместо Праги;
  • телефон и почта те же;
  • запись идёт в клинику AAA_mencare_usti, а не в пражскую, — и виджет, и
    блок «ближайшая запись». Пражские даты на основном сайте не меняются;
  • наверху страницы плашка: это предзапись на февраль, вторник и среда
    с 14:00 до 18:00;
  • статьи не копируются: карточки новостей ведут на основной домен, иначе в
    выдаче появятся дубли одних и тех же текстов на двух адресах.

Запуск после любой правки основного сайта:

    python usti/build.py

Скрипт перезаписывает usti/<язык>/index.html и копирует assets, css и js.
Копии статики в git не хранятся (см. .gitignore) — перед деплоем собрать.
"""
import os
import re
import shutil
import sys
from urllib.parse import quote_plus

sys.stdout.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'usti')

SITE = 'https://usti.mencare.cz'
MAIN = 'https://mencare.cz'

CLINIC_PRAHA = 'AAA_mencare_clinic'
CLINIC_USTI = 'AAA_mencare_usti'
# Пока клиники филиала нет в ZORYX, виджет показывал бы «Klinika nenalezena».
# До её создания кнопка «Записаться» открывает карточку с телефоном и почтой.
# Как только клиника заведена — поставить True и пересобрать.
CLINIC_READY = False
# врач, чьи окна показывает блок «ближайшая запись» в Усти
UROLOGIST_USTI = 'ob9tnxjkq'

ADDR_OLD = 'Pod Barvířkou 593/10'
ADDR_NEW = 'U Vlečky 3086/6'
FULL_OLD = 'Pod Barvířkou 593/10, Praha 5, Smíchov'
FULL_NEW = 'U Vlečky 3086/6, Ústí nad Labem'

# страница -> (папка, код языка для текстов)
PAGES = [
    ('index.html', 'ru'),
    ('ru/index.html', 'ru'),
    ('cs/index.html', 'cs'),
    ('ua/index.html', 'uk'),
    ('en/index.html', 'en'),
    ('pl/index.html', 'pl'),
    ('de/index.html', 'de'),
]

CITY = {
    'ru': 'Усти-над-Лабем', 'uk': 'Усті-над-Лабем', 'cs': 'Ústí nad Labem',
    'en': 'Ústí nad Labem', 'pl': 'Ústí nad Labem', 'de': 'Ústí nad Labem',
}

T = {
    'ru': {
        'title': '🩺 Уролог в Усти-над-Лабем — приём на русском | MenCare',
        'social': '🩺 Уролог в Усти-над-Лабем — приём на русском',
        'desc': ('Русскоговорящий уролог в Усти-над-Лабем: поликлиника U Vlečky, '
                 'U Vlečky 3086/6. Открыта предзапись на февраль — вторник и среда, '
                 '14:00–18:00. Эрекция и потенция, анализы на ЗППП, простата. '
                 '📞 +420 733 55 11 33.'),
        'keywords': ('уролог Усти над Лабем, уролог Усти, русскоговорящий уролог Усти-над-Лабем, '
                     'уролог на русском Усти, уролог Ústí nad Labem, уролог поликлиника U Vlečky, '
                     'урология Усти, мужское здоровье Усти, анализы на ЗППП Усти, мазок на ЗППП Усти, '
                     'эректильная дисфункция Усти, лечение потенции Усти, простата Усти, '
                     'андролог Усти, венеролог Усти, уролог Устецкий край, уролог Северная Чехия, '
                     'уролог для иностранцев Усти, уролог по-русски Усти, запись к урологу Усти, '
                     'предзапись уролог Усти, MUDr. Kiryl Kuzmitski, MenCare Усти'),
        'badge': 'Предзапись',
        'head': 'Открыта предзапись в Усти-над-Лабем',
        'body': ('Филиал MenCare в поликлинике U Vlečky начинает приём в <strong>феврале</strong>: '
                 '<strong>вторник и среда, с 14:00 до 18:00</strong>. Сейчас идёт предзапись — '
                 'выберите время в форме или позвоните, и мы закрепим его за вами.'),
        'where': 'U Vlečky 3086/6, Усти-над-Лабем — поликлиника U Vlečky',
    },
    'uk': {
        'title': '🩺 Уролог в Усті-над-Лабем — прийом українською і російською | MenCare',
        'social': '🩺 Уролог в Усті-над-Лабем — прийом українською і російською',
        'desc': ('Уролог в Усті-над-Лабем: поліклініка U Vlečky, U Vlečky 3086/6. '
                 'Відкрито передзапис на лютий — вівторок і середа, 14:00–18:00. '
                 'Ерекція і потенція, аналізи на ІПСШ, простата. 📞 +420 733 55 11 33.'),
        'keywords': ('уролог Усті над Лабем, уролог Усті, уролог українською Усті, '
                     'уролог Ústí nad Labem, урологія Усті, чоловіче здоровʼя Усті, '
                     'аналізи на ІПСШ Усті, еректильна дисфункція Усті, простата Усті, '
                     'андролог Усті, запис до уролога Усті, передзапис уролог Усті, MenCare Усті'),
        'badge': 'Передзапис',
        'head': 'Відкрито передзапис в Усті-над-Лабем',
        'body': ('Філія MenCare у поліклініці U Vlečky починає прийом у <strong>лютому</strong>: '
                 '<strong>вівторок і середа, з 14:00 до 18:00</strong>. Зараз триває передзапис — '
                 'оберіть час у формі або зателефонуйте, і ми закріпимо його за вами.'),
        'where': 'U Vlečky 3086/6, Усті-над-Лабем — поліклініка U Vlečky',
    },
    'cs': {
        'title': 'Urolog Ústí nad Labem — MenCare v Poliklinice U Vlečky',
        'social': 'Urolog Ústí nad Labem — MenCare v Poliklinice U Vlečky',
        'desc': ('Urologická ambulance MenCare v Ústí nad Labem, Poliklinika U Vlečky, '
                 'U Vlečky 3086/6. Předregistrace na únor — úterý a středa 14:00–18:00. '
                 'Erektilní dysfunkce, vyšetření na pohlavní infekce, prostata. '
                 '📞 +420 733 55 11 33.'),
        'keywords': ('urolog Ústí nad Labem, urologie Ústí nad Labem, urologická ambulance Ústí, '
                     'Poliklinika U Vlečky, mužské zdraví Ústí, erektilní dysfunkce Ústí, '
                     'stěr na pohlavní choroby Ústí, STD Ústí, prostata Ústí, androlog Ústí, '
                     'urolog Ústecký kraj, urolog mluvící rusky Ústí, objednání urolog Ústí, '
                     'předregistrace urolog Ústí, MUDr. Kiryl Kuzmitski, MenCare Ústí'),
        'badge': 'Předregistrace',
        'head': 'Otevřeli jsme předregistraci v Ústí nad Labem',
        'body': ('Pobočka MenCare v Poliklinice U Vlečky začíná ordinovat v <strong>únoru</strong>: '
                 '<strong>úterý a středa od 14:00 do 18:00</strong>. Právě běží předregistrace — '
                 'vyberte si čas ve formuláři nebo zavolejte a my vám ho rezervujeme.'),
        'where': 'U Vlečky 3086/6, Ústí nad Labem — Poliklinika U Vlečky',
    },
    'en': {
        'title': 'Urologist in Ústí nad Labem — MenCare at Poliklinika U Vlečky',
        'social': 'Urologist in Ústí nad Labem — MenCare',
        'desc': ('MenCare urology clinic in Ústí nad Labem, Poliklinika U Vlečky, '
                 'U Vlečky 3086/6. Pre-registration for February — Tuesdays and Wednesdays, '
                 '14:00–18:00. Erectile dysfunction, STD testing, prostate. '
                 '📞 +420 733 55 11 33.'),
        'keywords': ('urologist Ústí nad Labem, urology Ústí nad Labem, English speaking urologist Ústí, '
                     'Russian speaking urologist Ústí nad Labem, Poliklinika U Vlečky, '
                     "men's health Ústí, erectile dysfunction Ústí, STD test Ústí, prostate Ústí, "
                     'andrologist Ústí, urologist appointment Ústí, MenCare Ústí'),
        'badge': 'Pre-registration',
        'head': 'Pre-registration is open in Ústí nad Labem',
        'body': ('The MenCare branch at Poliklinika U Vlečky starts seeing patients in '
                 '<strong>February</strong>: <strong>Tuesdays and Wednesdays, 14:00 to 18:00</strong>. '
                 'Pre-registration is open now — pick a time in the form or call us and we will hold it for you.'),
        'where': 'U Vlečky 3086/6, Ústí nad Labem — Poliklinika U Vlečky',
    },
    'pl': {
        'title': 'Urolog w Ústí nad Labem — MenCare, Poliklinika U Vlečky',
        'social': 'Urolog w Ústí nad Labem — MenCare',
        'desc': ('Gabinet urologiczny MenCare w Ústí nad Labem, Poliklinika U Vlečky, '
                 'U Vlečky 3086/6. Zapisy wstępne na luty — wtorki i środy, 14:00–18:00. '
                 'Zaburzenia erekcji, badania na choroby weneryczne, prostata. '
                 '📞 +420 733 55 11 33.'),
        'keywords': ('urolog Ústí nad Labem, urologia Ústí nad Labem, Poliklinika U Vlečky, '
                     'zdrowie mężczyzny Ústí, zaburzenia erekcji Ústí, badania weneryczne Ústí, '
                     'prostata Ústí, androlog Ústí, wizyta u urologa Ústí, MenCare Ústí'),
        'badge': 'Zapisy wstępne',
        'head': 'Ruszyły zapisy wstępne w Ústí nad Labem',
        'body': ('Filia MenCare w Poliklinice U Vlečky zaczyna przyjmować w <strong>lutym</strong>: '
                 '<strong>wtorki i środy, od 14:00 do 18:00</strong>. Trwają zapisy wstępne — '
                 'wybierz termin w formularzu albo zadzwoń, a my go dla Ciebie zarezerwujemy.'),
        'where': 'U Vlečky 3086/6, Ústí nad Labem — Poliklinika U Vlečky',
    },
    'de': {
        'title': 'Russischsprachiger Urologe in Ústí nad Labem — MenCare',
        'social': 'Russischsprachiger Urologe in Ústí nad Labem — MenCare',
        'desc': ('Urologische Praxis MenCare in Ústí nad Labem, Poliklinika U Vlečky, '
                 'U Vlečky 3086/6. Vorab-Anmeldung für Februar — dienstags und mittwochs, '
                 '14:00–18:00 Uhr. Erektile Dysfunktion, STD-Tests, Prostata. '
                 '📞 +420 733 55 11 33.'),
        'keywords': ('Urologe Ústí nad Labem, Urologie Ústí nad Labem, russischsprachiger Urologe Ústí, '
                     'Poliklinika U Vlečky, Männergesundheit Ústí, erektile Dysfunktion Ústí, '
                     'STD Test Ústí, Prostata Ústí, Androloge Ústí, Termin Urologe Ústí, MenCare Ústí'),
        'badge': 'Vorab-Anmeldung',
        'head': 'Die Vorab-Anmeldung in Ústí nad Labem ist offen',
        'body': ('Die MenCare-Filiale in der Poliklinika U Vlečky beginnt im <strong>Februar</strong>: '
                 '<strong>dienstags und mittwochs von 14:00 bis 18:00 Uhr</strong>. '
                 'Die Vorab-Anmeldung läuft — wählen Sie eine Zeit im Formular oder rufen Sie an, '
                 'wir halten sie für Sie frei.'),
        'where': 'U Vlečky 3086/6, Ústí nad Labem — Poliklinika U Vlečky',
    },
}

# Город, которым страница называет место приёма. Длинные формы идут первыми,
# иначе «в Праге 5, район Смихов» превратится в «в Усти-над-Лабем 5, район…».
CITY_PHRASES = [
    ('в Праге 5, район Смихов', 'в Усти-над-Лабем'),
    ('у Празі 5, район Смíхов', 'в Усті-над-Лабем'),
    ('in Prag 5, Stadtteil Smíchov', 'in Ústí nad Labem'),
    ('в Праге 5', 'в Усти-над-Лабем'),
    ('у Празі 5', 'в Усті-над-Лабем'),
    ('в Праге', 'в Усти-над-Лабем'),
    ('у Празі', 'в Усті-над-Лабем'),
    ('в Празі', 'в Усті-над-Лабем'),
    ('v Praze', 'v Ústí nad Labem'),
    ('in Prague', 'in Ústí nad Labem'),
    ('w Pradze', 'w Ústí nad Labem'),
    ('in Prag', 'in Ústí nad Labem'),
    ('Praha 5, Smíchov', 'Ústí nad Labem'),
    ('Praha 5', 'Ústí nad Labem'),
]

# то, что осталось после замен, — повод посмотреть глазами
LEFTOVER = re.compile(r'Праг|Праз|Prag|Praz|Praha|Смихов|Smíchov')

# Правки, которые нельзя сделать общей заменой города: это утверждения о
# расстояниях и о том, куда ехать. Усти в часе от Дрездена, а не в двух.
FIXUPS = {
    'de': [
        ('Ohne Wartezeit, ca. 2 Stunden von Dresden.',
         'Ohne Wartezeit, ca. 1 Stunde von Dresden.'),
        ('Von Dresden etwa 2 Stunden mit dem Auto oder Zug, von Berlin etwa 4 Stunden. '
         'Die Praxis liegt in Prag 5, Smíchov.',
         'Von Dresden etwa 1 Stunde mit dem Auto oder Zug, von Berlin etwa 2,5 Stunden. '
         'Die Praxis liegt in Ústí nad Labem, Poliklinika U Vlečky.'),
        ('Prag erreichen Sie von Dresden in etwa zwei Stunden.',
         'Ústí nad Labem erreichen Sie von Dresden in etwa einer Stunde.'),
        ('ob und wann Sie nach Prag kommen sollten',
         'ob und wann Sie nach Ústí nad Labem kommen sollten'),
        ('Приезжайте в Прагу', 'Приезжайте в Усти-над-Лабем'),
        ('Prag 5, Smíchov', 'Ústí nad Labem'),
        ('Urologe in Prag', 'Urologe in Ústí nad Labem'),
        ('Urologen in Prag', 'Urologen in Ústí nad Labem'),
        ('In Prag geht das schnell', 'In Ústí nad Labem geht das schnell'),
    ],
    'pl': [
        # улицу к этому моменту уже заменил шаг с адресом
        ('Praha 5, U Vlečky 3086/6, Smíchov', 'Ústí nad Labem, U Vlečky 3086/6'),
    ],
}

# карточка вместо виджета записи, пока клиники нет в ZORYX
BOOK = {
    'ru': ('Предзапись по телефону',
           'Онлайн-форма для филиала откроется вместе с первым приёмом. '
           'Пока записываем по телефону и почте: назовите удобный день — '
           'вторник или среду февраля — и время между 14:00 и 18:00.'),
    'uk': ('Передзапис телефоном',
           'Онлайн-форма для філії відкриється разом із першим прийомом. '
           'Поки записуємо телефоном і поштою: назвіть зручний день — '
           'вівторок або середу лютого — і час між 14:00 і 18:00.'),
    'cs': ('Předregistrace telefonicky',
           'Online formulář pro pobočku spustíme spolu s prvními ordinačními '
           'hodinami. Zatím zapisujeme telefonicky a e-mailem: řekněte nám den — '
           'únorové úterý nebo středu — a čas mezi 14:00 a 18:00.'),
    'en': ('Pre-registration by phone',
           'The online form for the branch opens together with the first clinic day. '
           'For now we book by phone and e-mail: tell us the day — a Tuesday or '
           'Wednesday in February — and a time between 14:00 and 18:00.'),
    'pl': ('Zapisy wstępne telefonicznie',
           'Formularz online dla filii uruchomimy wraz z pierwszym dniem przyjęć. '
           'Na razie zapisujemy telefonicznie i mailowo: podaj dzień — lutowy '
           'wtorek lub środę — i godzinę między 14:00 a 18:00.'),
    'de': ('Vorab-Anmeldung per Telefon',
           'Das Online-Formular für die Filiale öffnet mit dem ersten Sprechtag. '
           'Bis dahin nehmen wir Anmeldungen telefonisch und per E-Mail entgegen: '
           'Nennen Sie uns den Tag — einen Dienstag oder Mittwoch im Februar — '
           'und eine Zeit zwischen 14:00 und 18:00 Uhr.'),
}

BOOK_CARD = '''<div class="usti-book">
        <h3 class="usti-book__head">{head}</h3>
        <p class="usti-book__body">{body}</p>
        <p class="usti-book__contacts">
          📞 <a href="tel:+420733551133">+420 733 55 11 33</a><br>
          ✉️ <a href="mailto:info@mencare.cz">info@mencare.cz</a>
        </p>
      </div>'''

BOOK_CSS = '''<style id="usti-book-css">
/* Белый фон в модалке давал сам iframe записи; без него карточка висела
   прозрачной поверх первого экрана — поэтому рисуем подложку сами. */
.usti-book{background:#fff;border-radius:16px;padding:28px 22px;text-align:center;
  box-shadow:0 18px 40px -26px rgba(17,63,54,.6)}
.usti-book__head{margin:0 0 12px;font-size:22px;line-height:1.3;color:#113f36}
.usti-book__body{margin:0 0 18px;font-size:16.5px;line-height:1.7;color:#2f1e0e}
.usti-book__contacts{margin:0;font-size:19px;line-height:1.9}
.usti-book__contacts a{color:#113f36;font-weight:700;text-decoration:none}
.usti-book__contacts a:hover{text-decoration:underline}
</style>'''

BANNER = '''
    <div class="usti-pre">
      <span class="usti-pre__badge">{badge}</span>
      <h2 class="usti-pre__head">{head}</h2>
      <p class="usti-pre__body">{body}</p>
      <p class="usti-pre__where">📍 {where}</p>
    </div>
'''

BANNER_CSS = '''<style id="usti-pre-css">
.usti-pre{max-width:720px;margin:0 auto 36px;padding:26px 28px;border-radius:14px;
  background:#faf5e8;border:1px solid rgba(120,95,55,.22);
  box-shadow:0 1px 2px rgba(92,70,38,.07),0 14px 30px -20px rgba(92,70,38,.55);text-align:center}
.usti-pre__badge{display:inline-block;margin-bottom:12px;padding:5px 14px;border-radius:999px;
  background:#113f36;color:#fff;font-size:13px;font-weight:700;letter-spacing:.04em;text-transform:uppercase}
.usti-pre__head{margin:0 0 10px;font-size:22px;line-height:1.25;color:#113f36}
.usti-pre__body{margin:0 0 10px;font-size:17px;line-height:1.7;color:#2f1e0e}
.usti-pre__where{margin:0;font-size:15px;line-height:1.6;color:#4b3b2a}
@media (max-width:767px){.usti-pre{padding:20px 18px;margin-bottom:28px}.usti-pre__head{font-size:19px}
  .usti-pre__body{font-size:16px}}
</style>'''


# ── вырезание блоков ────────────────────────────────────────────────────────
def drop_article(html, el_id):
    """Убрать <article id="…">…</article> вместе с вложенными article."""
    m = re.search(r'<article[^>]*id="%s"[^>]*>' % re.escape(el_id), html)
    if not m:
        return html, False
    i, depth = m.end(), 1
    for tag in re.finditer(r'<(/?)article\b', html[m.end():]):
        depth += -1 if tag.group(1) else 1
        if depth == 0:
            i = m.end() + tag.end()
            i = html.index('>', i) + 1
            return html[:m.start()].rstrip() + '\n' + html[i:].lstrip('\n'), True
    return html, False


def drop_json_object(html, needle):
    """Убрать из массива JSON-LD объект, внутри которого встречается needle."""
    pos = html.find(needle)
    if pos < 0:
        return html, False
    start, depth = pos, 0
    while start > 0:                      # назад до открывающей скобки объекта
        start -= 1
        if html[start] == '}':
            depth += 1
        elif html[start] == '{':
            if depth == 0:
                break
            depth -= 1
    end, depth = start, 0
    for j in range(start, len(html)):
        if html[j] == '{':
            depth += 1
        elif html[j] == '}':
            depth -= 1
            if depth == 0:
                end = j + 1
                break
    head, tail = html[:start], html[end:]
    if re.match(r'\s*,', tail):           # объект был не последним
        tail = re.sub(r'^\s*,', '', tail, count=1)
    else:                                 # последний — снять запятую перед ним
        head = re.sub(r',\s*$', '', head)
    return head + tail, True


def swap_meta(html, name, value, attr='name'):
    """Заменить содержимое мета-тега. Немецкую и польскую страницы когда-то
    пересобрал HTML-парсер и переставил атрибуты местами, поэтому ищем оба
    порядка — иначе на этих двух языках SEO молча осталось бы пражским."""
    val = value.replace('\\', '\\\\')
    for pat, repl in (
        (r'<meta %s="%s" content="[^"]*"' % (attr, re.escape(name)),
         '<meta %s="%s" content="%s"' % (attr, name, val)),
        (r'<meta content="[^"]*" %s="%s"' % (attr, re.escape(name)),
         '<meta content="%s" %s="%s"' % (val, attr, name)),
    ):
        html, n = re.subn(pat, lambda m: repl, html, count=1)
        if n:
            return html
    return html


def build_page(src_rel, lang):
    s = open(os.path.join(ROOT, src_rel), encoding='utf-8').read()
    t = T[lang]
    notes = []

    # 1. врачи, которых в филиале нет
    for el_id, needle in (('doctor-petr', '"name": "prof. MUDr. Petr Vlček"'),
                          ('doctor-chlumsky', '"name": "doc. MUDr. Jaromír Chlumský PhD."')):
        s, ok = drop_article(s, el_id)
        if not ok:
            notes.append('карточка %s не найдена' % el_id)
        s, ok = drop_json_object(s, needle)
        if not ok:
            notes.append('Schema.org для %s не найдена' % el_id)

    # 2. адрес
    s = s.replace('Pod Barvířkou 593/10,<br>Praha 5, Smíchov',
                  'U Vlečky 3086/6,<br>Ústí nad Labem')
    s = s.replace('ul. ' + FULL_OLD, FULL_NEW)
    s = s.replace(FULL_OLD, FULL_NEW)
    s = s.replace('maps?q=' + quote_plus(FULL_OLD), 'maps?q=' + quote_plus(FULL_NEW))
    # На немецкой и польской страницах теги самозакрывающиеся (<br/>), поэтому
    # точные замены выше их не ловят: улицу меняем ещё и отдельно. Улица на
    # сайте всегда означает адрес приёма, так что замена безопасна.
    s = s.replace(ADDR_OLD, ADDR_NEW)
    s = s.replace('"streetAddress": "%s"' % ADDR_OLD, '"streetAddress": "%s"' % ADDR_NEW)
    # английская страница пишет город как Prague, остальные — Praha
    s = re.sub(r'"addressLocality": "(?:Praha|Prague|Prag)(?: 5)?"',
               '"addressLocality": "Ústí nad Labem"', s)
    s = re.sub(r'"addressRegion": "[^"]*"', '"addressRegion": "Ústecký kraj"', s)
    s = re.sub(r'"postalCode": "150 ?00"', '"postalCode": "400 01"', s)

    # 3. адрес сайта: канонические ссылки, hreflang, og:url и подпись в подвале
    s = s.replace('https://mencare.cz/', SITE + '/')
    s = s.replace('· mencare.cz', '· usti.mencare.cz')

    # 4. запись — в клинику филиала, новости остаются общими
    s = s.replace('/clinic/embed/' + CLINIC_PRAHA, '/clinic/embed/' + CLINIC_USTI)
    s = s.replace("e.data.clinicId !== '%s'" % CLINIC_PRAHA,
                  "e.data.clinicId !== '%s'" % CLINIC_USTI)
    s = s.replace('<div id="mc-news" data-clinic="%s">' % CLINIC_PRAHA,
                  '<div id="mc-news" data-clinic="%s" data-article-base="%s">' % (CLINIC_PRAHA, MAIN))
    s = s.replace('data-clinic="%s" id="mc-news">' % CLINIC_PRAHA,
                  'data-clinic="%s" data-article-base="%s" id="mc-news">' % (CLINIC_PRAHA, MAIN))
    s = re.sub(r'<html lang="([a-z]{2})"[^>]*>',
               lambda m: '<html lang="%s" data-clinic="%s" data-urologist="%s">'
                         % (m.group(1), CLINIC_USTI, UROLOGIST_USTI), s, count=1)

    # 5. SEO
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % t['title'], s, count=1, flags=re.S)
    s = swap_meta(s, 'description', t['desc'])
    s = swap_meta(s, 'keywords', t['keywords'])
    s = swap_meta(s, 'og:title', t['social'], attr='property')
    s = swap_meta(s, 'og:description', t['desc'], attr='property')
    s = swap_meta(s, 'twitter:title', t['social'])
    s = swap_meta(s, 'twitter:description', t['desc'])
    # проверочные коды принадлежат основному домену
    s = re.sub(r'\s*<meta name="google-site-verification"[^>]*>', '', s)
    s = re.sub(r'\s*<meta name="seznam-wmt"[^>]*>', '', s)

    # 6. Город. Все упоминания на странице называют место приёма — и первый
    #    экран, и FAQ, и подвал, — поэтому меняются все. Про операции страница
    #    говорит «больница Кладно», без города, так что текст остаётся верным.
    #    Что уцелело после замен, скрипт выписывает в отчёт.
    # Биография основателя и Schema.org его проектов (Medica Mente Praha,
    # Gyneco Mente Praha, Renzmed) говорят про настоящую Прагу — их не трогаем.
    # Прячем их до переименования клиники: в списке проектов «MenCare clinic
    # (…, Прага)» — правда, а «MenCare Ústí nad Labem (…, Прага)» — нет.
    kept = []

    def protect(text, pattern, end_tag):
        m = re.search(pattern, text)
        if not m:
            return text
        depth, i = 1, m.end()
        open_re = re.compile(r'<(/?)%s\b' % end_tag)
        for tag in open_re.finditer(text[m.end():]):
            depth += -1 if tag.group(1) else 1
            if depth == 0:
                i = text.index('>', m.end() + tag.end()) + 1
                break
        kept.append(text[m.start():i])
        return text[:m.start()] + ('\x00KEEP%d\x00' % (len(kept) - 1)) + text[i:]

    s = protect(s, r'<article[^>]*id="doctor-eugeny"[^>]*>', 'article')
    s = protect(s, r'<script type="application/ld\+json">(?=[^<]*Medica Mente)', 'script')

    s = s.replace('MenCare clinic', 'MenCare %s' % CITY['cs'])

    # сначала длинные языковые правки, потом общие: иначе «in Prag» съест
    # начало фразы «…liegt in Prag 5, Smíchov», и та уже не совпадёт
    for a, b in FIXUPS.get(lang, []) + CITY_PHRASES:
        s = s.replace(a, b)

    left = sorted({m.group(0) for m in LEFTOVER.finditer(s)})
    if left:
        notes.append('остались слова: ' + ', '.join(left))

    for i, block in enumerate(kept):
        s = s.replace('\x00KEEP%d\x00' % i, block)

    # 7. запись: виджет или карточка с телефоном, пока клиники нет в ZORYX
    if not CLINIC_READY:
        head, body = BOOK[lang]
        card = BOOK_CARD.format(head=head, body=body)
        s, n = re.subn(r'<p class="appointment-modal__note">.*?</iframe>',
                       lambda m: card, s, count=1, flags=re.S)
        if not n:
            notes.append('не нашёл виджет записи, чтобы заменить его карточкой')
        s = s.replace('</head>', BOOK_CSS + '\n</head>', 1)

    # 8. плашка предзаписи
    s = s.replace('</head>', BANNER_CSS + '\n</head>', 1)
    m = re.search(r'<div class="container">', s[s.find('<main'):])
    if m:
        at = s.find('<main') + m.end()
        s = s[:at] + BANNER.format(**t) + s[at:]
    else:
        notes.append('не нашёл, куда вставить плашку')

    return s, notes


def main():
    total = []
    for rel, lang in PAGES:
        html, notes = build_page(rel, lang)
        dest = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, 'w', encoding='utf-8').write(html)
        print('%-16s %6d КБ  %s' % (rel, len(html) // 1024, '; '.join(notes) or 'ок'))
        total += notes

    for name in ('assets', 'css', 'js'):
        dst = os.path.join(OUT, name)
        if os.path.isdir(dst):
            shutil.rmtree(dst)
        shutil.copytree(os.path.join(ROOT, name), dst)
    # Сами страницы статей не копируем (дубли в выдаче), но лента новостей
    # читает их список отсюда — иначе на филиале она пустая.
    os.makedirs(os.path.join(OUT, 'news'), exist_ok=True)
    shutil.copy2(os.path.join(ROOT, 'news', 'articles.json'),
                 os.path.join(OUT, 'news', 'articles.json'))
    shutil.copy2(os.path.join(ROOT, 'favicon.svg'), os.path.join(OUT, 'favicon.svg'))
    shutil.copy2(os.path.join(ROOT, 'green-logo.svg'), os.path.join(OUT, 'green-logo.svg'))
    print('статика скопирована: assets, css, js, favicon.svg, green-logo.svg')

    urls = [SITE + '/'] + [SITE + '/' + rel.rsplit('/', 1)[0] + '/' for rel, _ in PAGES[1:]]
    body = '\n'.join(
        '  <url><loc>%s</loc><changefreq>weekly</changefreq><priority>%s</priority></url>'
        % (u, '1.0' if u.endswith(('/ru/', '/')) else '0.8') for u in urls)
    open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % body)
    open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8').write(
        'User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
    print('sitemap.xml и robots.txt — %d адресов' % len(urls))

    if total:
        print('\nТребует внимания:')
        for n in dict.fromkeys(total):
            print('  •', n)


if __name__ == '__main__':
    main()
