# -*- coding: utf-8 -*-
"""Тексты посадочных страниц.

Правило одно: ни один абзац отсюда не должен повторять главную страницу.
Две свои страницы с одинаковым текстом отнимают позиции друг у друга, а не
складываются.
"""

HREFLANG = {'ru': 'ru', 'cs': 'cs', 'ua': 'uk', 'en': 'en', 'pl': 'pl', 'de': 'de'}

CSS = '''<style id="lp-css">
.lp{padding:56px 0 8px}
.lp--tint{background:#f4f1e8}
.lp__lead{max-width:760px;margin:0 auto 28px;font-size:18px;line-height:1.75;color:var(--c-main-text);text-align:center}
.lp__text{max-width:760px;margin:0 auto}
.lp__text p{margin:0 0 16px;font-size:17px;line-height:1.8;color:var(--c-main-text)}
.lp__text p:last-child{margin-bottom:0}
.lp__text strong{color:var(--c-main)}
.lp__grid{display:grid;gap:18px;max-width:980px;margin:0 auto;grid-template-columns:repeat(2,minmax(0,1fr))}
.lp__card{background:#fff;border-radius:18px;padding:24px;box-shadow:0 18px 40px -30px rgba(17,63,54,.55)}
.lp__card h3{margin:0 0 10px;font-size:19px;line-height:1.3;color:var(--c-main)}
.lp__card p{margin:0;font-size:16px;line-height:1.7;color:var(--c-main-text)}
.lp__steps{counter-reset:s;max-width:760px;margin:0 auto;padding:0;list-style:none}
.lp__steps li{counter-increment:s;position:relative;padding:0 0 22px 52px;font-size:17px;line-height:1.75;color:var(--c-main-text)}
.lp__steps li::before{content:counter(s);position:absolute;left:0;top:0;width:34px;height:34px;border-radius:50%;
  background:var(--c-main);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:16px}
.lp__steps li:last-child{padding-bottom:0}
.lp__tags{display:flex;flex-wrap:wrap;gap:10px;max-width:860px;margin:0 auto;padding:0;list-style:none;justify-content:center}
.lp__tags li{background:#fff;border:1px solid rgba(17,63,54,.15);border-radius:999px;padding:9px 16px;font-size:15.5px;color:var(--c-main)}
.lp__tags a{text-decoration:none;font-weight:600}
.lp__price{max-width:760px;margin:0 auto;padding:0;list-style:none}
.lp__price li{display:flex;justify-content:space-between;gap:18px;align-items:baseline;
  padding:16px 0;border-bottom:1px solid rgba(17,63,54,.12)}
.lp__price li:last-child{border-bottom:0}
.lp__price b{font-size:17px;color:var(--c-main);font-weight:600}
.lp__price span{font-size:15px;line-height:1.55;color:var(--c-text-gray);display:block;margin-top:4px}
.lp__price i{font-style:normal;font-size:18px;font-weight:700;color:var(--c-main);white-space:nowrap}
.lp__cta{max-width:760px;margin:34px auto 0;text-align:center}
.lp__cta p{margin:0 0 16px;font-size:17px;line-height:1.7;color:var(--c-main-text)}
@media (max-width:767px){
  .lp{padding:40px 0 4px}
  .lp__grid{grid-template-columns:1fr}
  .lp__lead{font-size:17px;text-align:left}
  .lp__tags{justify-content:flex-start}
  .lp__price li{flex-direction:column;gap:6px}
}
</style>'''


def _ru_urolog_praha():
    body = '''
    <section class="lp" id="doctor">
      <div class="container">
        <h2 class="section-title">Кто вас примет</h2>
        <div class="lp__text">
          <p>Амбулаторию ведёт <strong>MUDr. Jiří Kočárek Ph.D., MBA</strong> — заведующий урологическим отделением Областной больницы Кладно, преподаватель 1-го и 3-го медицинских факультетов Карлова университета, член Европейской ассоциации урологов (EAU) и Международного общества андрологии (ISA). Более тридцати лет в одной специальности. Он консультирует сложные случаи, оперирует сам и решает, что делать, когда ответ неочевиден.</p>
          <p>Ежедневный приём ведёт <strong>MUDr. Kiryl Kuzmitski</strong> — уролог, говорящий по-русски без переводчика и без «медицинского чешского», который приходится переспрашивать. К нему приходят с эрекцией, простатой, инфекциями и всем, о чём неловко говорить через третьего человека.</p>
          <p>Это вся урология амбулатории — два врача, которые знают своих пациентов. Мы не передаём вас по кабинетам и не начинаем приём со слов «а кто вас направил».</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="about">
      <div class="container">
        <h2 class="section-title">Чем мы отличаемся от многопрофильной клиники</h2>
        <p class="lp__lead">В Праге много клиник, где уролог — одна строка в списке из пятнадцати специальностей. Мы устроены иначе.</p>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Только урология</h3>
            <p>Одна дисциплина, в которой врачи работают десятилетиями. Не «и терапевт, и педиатр, и уролог» — а мужское здоровье и мочеполовая система, и больше ничего.</p>
          </div>
          <div class="lp__card">
            <h3>45–60 минут на приём</h3>
            <p>Столько времени занимает нормальный разговор, осмотр и УЗИ. В клиниках, где на уролога отводят полчаса, что-то из этого придётся сократить.</p>
          </div>
          <div class="lp__card">
            <h3>Первичный приём 2 500 Kč</h3>
            <p>С консультацией, осмотром и УЗИ мочеполовой системы. Контрольный приём — 1 500 Kč. Приём у заведующего амбулатории — 3 500 Kč.</p>
          </div>
          <div class="lp__card">
            <h3>Телефон круглосуточно</h3>
            <p>Не «пн–сб с 8 до 20». Звоните ночью — ответят. И ответит человек, который помнит вас по имени, а не колл-центр.</p>
          </div>
          <div class="lp__card">
            <h3>Доведём до операции</h3>
            <p>Что можно сделать в амбулатории — делаем на месте. Операции организуем в Областной больнице Кладно и в партнёрских урологиях по Чехии. Искать хирурга и больницу самостоятельно вам не придётся.</p>
          </div>
          <div class="lp__card">
            <h3>Спросить можно заранее</h3>
            <p>Центральный телефон работает и как консультационная линия: скажем, нужен ли визит вообще, что взять с собой и что можно сделать уже сейчас, чтобы стало легче до приёма.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="visit">
      <div class="container">
        <h2 class="section-title">Как проходит первый приём</h2>
        <ol class="lp__steps">
          <li><strong>Звонок.</strong> Трубку берёт управляющий директор амбулатории, а не автоответчик. Подберём время, объясним, к кому записаться, и ответим на вопросы, которые беспокоят прямо сейчас. Если не дозвонились — перезвоним сами.</li>
          <li><strong>Подготовка.</strong> Приходите с полным мочевым пузырём: без этого УЗИ придётся переносить на другой день. Больше ничего не нужно — ни направления, ни анализов заранее.</li>
          <li><strong>Разговор.</strong> Врач расспрашивает подробно: жалобы, с какого момента, образ жизни, хронические болезни, лекарства. На русском, спокойно, без очереди за дверью.</li>
          <li><strong>Осмотр и УЗИ.</strong> Врачебный осмотр и ультразвук мочеполовой системы — почки, мочевой пузырь, простата, по показаниям мошонка. Всё на месте, в тот же приём.</li>
          <li><strong>План.</strong> Вы уходите не с бумажкой «обратитесь к специалисту», а с понятным ответом: что это, что делать сейчас, что проверить дополнительно и нужна ли операция.</li>
          <li><strong>Контроль.</strong> Через назначенное время — контрольный приём за 1 500 Kč. Живёте в другом городе — доктор позвонит сам, скорректирует лечение и при необходимости выпишет рецепт.</li>
        </ol>
      </div>
    </section>

    <section class="lp lp--tint" id="areas">
      <div class="container">
        <h2 class="section-title">С чем к нам приходят</h2>
        <p class="lp__lead">Самое частое — ниже. Если вашего в списке нет, позвоните: скажем, наш это вопрос или нет, бесплатно и до записи.</p>
        <ul class="lp__tags">
          <li><a href="../articles/erektilnaya-disfunkciya.html">Проблемы с эрекцией и потенцией</a></li>
          <li>Простата: простатит, аденома, ПСА</li>
          <li><a href="../articles/proverka-na-infekcii.html">Проверка на ЗППП после случайной связи</a></li>
          <li>Частое и болезненное мочеиспускание</li>
          <li>Камни в почках и мочевом пузыре</li>
          <li>Цистит и инфекции мочевых путей</li>
          <li><a href="../articles/varikocele.html">Варикоцеле</a></li>
          <li><a href="../articles/frenuloplastika.html">Короткая уздечка</a></li>
          <li>Фимоз и обрезание</li>
          <li>Мужское бесплодие</li>
          <li>Тестостерон и мужская гормональная сфера</li>
          <li>Профилактический осмотр после 40</li>
        </ul>
      </div>
    </section>

    <section class="lp" id="services">
      <div class="container">
        <h2 class="section-title">Сколько стоит</h2>
        <ul class="lp__price">
          <li><div><b>Приём уролога MUDr. Kiryl Kuzmitski</b><span>Консультация, врачебный осмотр и УЗИ мочеполовой системы · 45–60 минут · На русском</span></div><i>2 500 Kč</i></li>
          <li><div><b>Приём заведующего амбулатории MUDr. Jiří Kočárek Ph.D.</b><span>То же обследование у заведующего урологическим отделением больницы Кладно</span></div><i>3 500 Kč</i></li>
          <li><div><b>Контрольный приём</b><span>Для тех, кто уже был: оценка результата, корректировка лечения, рецепт</span></div><i>1 500 Kč</i></li>
          <li><div><b>Телефонная консультация</b><span>После очного осмотра: врач назначит лечение и при необходимости выпишет рецепт</span></div><i>1 000 Kč</i></li>
          <li><div><b>Мазок на ЗППП</b><span>Хламидии, гонорея, микоплазма, уреаплазма, трихомонада и другие · Оплачивается отдельно от приёма</span></div><i>3 500 Kč</i></li>
        </ul>
        <div class="lp__cta">
          <p>Амбулатория работает только на платной основе. При коммерческой страховке вы можете сами запросить компенсацию у страховой компании. <a href="../#services">Полный прайс, включая операции →</a></p>
          <button class="btn btn--primary" type="button" data-appointment-btn>Записаться онлайн</button>
        </div>
      </div>
    </section>

    <section class="lp lp--tint">
      <div class="container">
        <h2 class="section-title">Если понадобится операция</h2>
        <div class="lp__text">
          <p>Самое неприятное в частной амбулатории — услышать «вам нужна операция» и остаться с этим один на один. У нас этого не происходит.</p>
          <p>Операции и сложные исследования мы организуем в <strong>Областной больнице Кладно</strong>, где MUDr. Jiří Kočárek Ph.D. заведует урологическим отделением и оперирует в том числе на роботической системе Versius — он был среди первых в Чехии, кто ввёл роботическую хирургию в практику. Что-то делается в партнёрских урологиях по Чехии, если так быстрее или ближе к вам.</p>
          <p>Пластика короткой уздечки — 17 000 Kč. Обрезание при фимозе — 25 000 Kč. Операция при варикоцеле с госпитализацией — 27 000 Kč. Операции на почках и мочевом пузыре — от 30 000 Kč. Роботические операции — от 38 000 Kč.</p>
          <p>Решение об операции никогда не принимается на первом приёме сгоряча: сначала обследование, потом разговор, и только потом дата.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Нужно ли направление от врача?',
         'Нет. Мы частная амбулатория, направление не нужно, страховка не нужна, очереди нет. Достаточно позвонить и выбрать время: +420 733 55 11 33.'),
        ('Чем частная урологическая амбулатория лучше многопрофильной клиники?',
         'В многопрофильной клинике уролог — одна строка в списке из пятнадцати специальностей, и приём ему отводят полчаса. У нас только урология, на приём отводится 45–60 минут, а амбулаторию ведёт заведующий урологическим отделением больницы Кладно. Если понадобится операция, мы её организуем, а не отправим вас искать хирурга самому.'),
        ('Приём правда на русском или через переводчика?',
         'MUDr. Kiryl Kuzmitski говорит по-русски сам — переводчик не нужен и в кабинете нет лишних людей. На звонки тоже отвечают по-русски, круглосуточно. При приёме у заведующего амбулатории при необходимости помогает переводчик.'),
        ('Что взять с собой на первый приём?',
         'Документ и предыдущие результаты, если они есть, — но без них тоже примем. Главное: приходите с полным мочевым пузырём, иначе УЗИ придётся переносить на другой день. Направление и страховка не нужны.'),
        ('Можно ли попасть на приём сегодня или завтра?',
         'Как правило да: приём идёт строго по записи, поэтому свободное время видно сразу. Ближайшую свободную дату показывает кнопка записи на этой странице, а по телефону подскажут быстрее всего — +420 733 55 11 33, круглосуточно.'),
        ('Сколько стоит приём уролога в Праге у вас?',
         'Первичный приём с консультацией, осмотром и УЗИ мочеполовой системы — 2 500 Kč. Приём у заведующего амбулатории MUDr. Jiří Kočárek Ph.D. — 3 500 Kč. Контрольный приём — 1 500 Kč, телефонная консультация после очного осмотра — 1 000 Kč. Мазок на ЗППП оплачивается отдельно, 3 500 Kč.'),
    ]

    schema = '''{
  "@context": "https://schema.org",
  "@type": "MedicalClinic",
  "name": "MenCare clinic — урология в Праге",
  "medicalSpecialty": "Urologic",
  "url": "https://mencare.cz/ru/urolog-praha/",
  "telephone": "+420733551133",
  "email": "info@mencare.cz",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Pod Barvířkou 593/10",
    "addressLocality": "Praha",
    "addressRegion": "Praha 5 - Smíchov",
    "postalCode": "150 00",
    "addressCountry": "CZ"
  },
  "availableLanguage": ["Russian", "Czech", "English"],
  "medicalStaff": [
    {
      "@type": "Physician",
      "name": "MUDr. Jiří Kočárek Ph.D., MBA",
      "medicalSpecialty": "Urologic",
      "jobTitle": "Заведующий амбулатории"
    },
    {
      "@type": "Physician",
      "name": "MUDr. Kiryl Kuzmitski",
      "medicalSpecialty": "Urologic",
      "knowsLanguage": ["Russian", "Czech", "English"]
    }
  ],
  "makesOffer": [
    {
      "@type": "Offer",
      "itemOffered": { "@type": "Service", "name": "Приём уролога: консультация, осмотр и УЗИ" },
      "price": "2500",
      "priceCurrency": "CZK"
    },
    {
      "@type": "Offer",
      "itemOffered": { "@type": "Service", "name": "Приём заведующего амбулатории" },
      "price": "3500",
      "priceCurrency": "CZK"
    },
    {
      "@type": "Offer",
      "itemOffered": { "@type": "Service", "name": "Контрольный приём" },
      "price": "1500",
      "priceCurrency": "CZK"
    }
  ]
}'''

    return {
        'slug': 'urolog-praha',
        'title': 'Уролог в Праге на русском — приём 45–60 минут, 2 500 Kč | MenCare',
        'social': 'Уролог в Праге на русском — приём 45–60 минут',
        'desc': ('Частная урологическая амбулатория в Праге: только урология, приём на русском '
                 '45–60 минут за 2 500 Kč, контроль 1 500 Kč. Ведёт MUDr. Jiří Kočárek Ph.D. — '
                 'заведующий урологией больницы Кладно. Без направления и очередей. '
                 '📞 +420 733 55 11 33 круглосуточно.'),
        'keywords': ('уролог Прага, уролог в Праге на русском, русскоговорящий уролог Прага, '
                     'частный уролог Прага, урология Прага, приём уролога Прага цена, '
                     'уролог без направления Прага, уролог Прага 5, мужской врач Прага, '
                     'уролог для иностранцев Прага, записаться к урологу Прага, '
                     'MUDr. Jiří Kočárek, MUDr. Kiryl Kuzmitski, MenCare clinic'),
        'h1': 'Уролог в Праге — приём на русском, 45–60 минут',
        'lead': 'Только урология · Амбулаторию ведёт заведующий урологией больницы Кладно · Первичный приём 2 500 Kč · Звоните круглосуточно',
        'facts': [
            ('🗣', 'Приём на русском — без переводчика'),
            ('⏱', '45–60 минут на приём, врач не торопится'),
            ('💳', 'Первичный 2 500 Kč · контроль 1 500 Kč'),
            ('🏥', 'Операции — в больнице Кладно и у партнёров'),
        ],
        'body': body,
        'faq_title': 'Вопросы, которые задают по телефону',
        'faq': faq,
        'schema': schema,
    }


PAGES = {
    'urolog-praha': {
        'ru': _ru_urolog_praha(),
    },
}
