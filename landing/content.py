# -*- coding: utf-8 -*-
"""Тексты посадочных страниц.

Правило одно: ни один абзац отсюда не должен повторять главную страницу.
Две свои страницы с одинаковым текстом отнимают позиции друг у друга, а не
складываются.
"""

HOME = {'ru': 'Главная', 'cs': 'Hlavní stránka', 'ua': 'Головна',
        'en': 'Home', 'pl': 'Strona główna', 'de': 'Startseite'}

HREFLANG = {'ru': 'ru', 'cs': 'cs', 'ua': 'uk', 'en': 'en', 'pl': 'pl', 'de': 'de'}

CSS = '''<style id="lp-css">
.lp{padding:56px 0 8px}
/* На сайте заголовки секций везде по центру — у посадочных страниц они
   оставались слева, и подзаголовок под ними висел по центру отдельно */
.lp .section-title{text-align:center;margin:0 0 22px}
.lp--tint{background:#f4f1e8}
.lp__lead{max-width:760px;margin:0 auto 28px;font-size:18px;line-height:1.75;color:var(--c-main-text);text-align:center}
.lp__text{max-width:760px;margin:0 auto}
.lp__plate{max-width:900px;margin:0 auto 26px}
.lp__plate img{width:100%;height:auto;display:block;border-radius:14px}
.lp__plate figcaption{margin-top:8px;font-size:14px;color:var(--c-text-gray);text-align:center}
.lp__person{display:grid;grid-template-columns:260px minmax(0,1fr);gap:32px;align-items:start;max-width:980px;margin:0 auto}
.lp__person img{width:100%;height:auto;border-radius:18px;display:block;box-shadow:0 20px 44px -28px rgba(17,63,54,.6)}
.lp__person .lp__text{max-width:none;margin:0}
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
            <p>С консультацией, осмотром и УЗИ мочеполовой системы. Контрольный приём — 1 500 Kč. Хотите, чтобы принял заведующий амбулатории, — доплата 1 000 Kč.</p>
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
          <li><div><b>Доплата за приём у заведующего — MUDr. Jiří Kočárek Ph.D.</b><span>Обследование то же самое, ведёт заведующий урологическим отделением больницы Кладно · К приёму за 2 500 Kč</span></div><i>+1 000 Kč</i></li>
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


    <section class="lp" id="urgent">
      <div class="container">
        <h2 class="section-title">Если прихватило ночью</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/kladno-plate.webp" alt="Ночной фонарь, колокол и песочные часы — рисунок в стиле кодексов да Винчи" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Ночная служба — гравюра в стиле кодексов да Винчи</figcaption>
        </figure>
        <div class="lp__text">
          <p>Почечная колика, резь при мочеиспускании, кровь в моче, внезапная боль в мошонке, невозможность помочиться — это не те вещи, с которыми ждут до понедельника. <strong>Телефон +420 733 55 11 33 работает круглосуточно</strong>, и на той стороне отвечает человек, а не автоответчик.</p>
          <p>Что можно решить по телефону ещё до приёма: врач подскажет, что из обезболивающих уместно именно в вашем случае, сколько пить и чего избегать, чтобы состояние не ухудшилось; при необходимости назначит анализы заранее — и на приём вы придёте уже с результатами, не теряя второй визит.</p>
          <p>А когда по описанию понятно, что ждать нельзя, мы <strong>направим на острый урологический приём в Областной больнице Кладно — он работает круглосуточно, 24/7</strong>. Разница принципиальная: в большинстве больниц с почечной коликой вы попадаете в общий приёмный покой и ждёте, пока до вас дойдёт уролог. В Кладно ургентный приём именно урологический: по данным самой больницы, это единственное отделение с непрерывной круглосуточной урологической службой на всей территории между Прагой, Мостом, Карловыми Варами, Пльзенем и Писеком. Заведует им заведующий нашей амбулатории.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint">
      <div class="container">
        <h2 class="section-title">Если понадобится операция</h2>
        <div class="lp__text">
          <p>Самое неприятное в частной амбулатории — услышать «вам нужна операция» и остаться с этим один на один. У нас этого не происходит.</p>
          <p>Операции и сложные исследования мы организуем в <strong>Областной больнице Кладно</strong>, где MUDr. Jiří Kočárek Ph.D. заведует урологическим отделением и оперирует в том числе на роботической системе Versius. Что-то делается в партнёрских урологиях по Чехии, если так быстрее или ближе к вам.</p>
          <p>Пластика короткой уздечки — 17 000 Kč. Обрезание при фимозе — 25 000 Kč. Операция при варикоцеле с госпитализацией — 27 000 Kč. Операции на почках и мочевом пузыре — от 30 000 Kč. Роботические операции — от 38 000 Kč.</p>
          <p>Решение об операции никогда не принимается на первом приёме сгоряча: сначала обследование, потом разговор, и только потом дата.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Болит прямо сейчас — что делать?',
         'Звоните: +420 733 55 11 33, круглосуточно. По описанию врач поймёт, можно ли дотерпеть до приёма или ехать нужно немедленно. Подскажет, что из обезболивающих уместно, сколько пить и чего избегать, чтобы не стало хуже. Если ждать нельзя, направим на острый урологический приём в Областной больнице Кладно — он работает 24/7.'),
        ('Резь при мочеиспускании, кровь в моче — это срочно?',
         'Кровь в моче — всегда повод показаться урологу, даже если она появилась один раз и больше не повторялась. Резь и частые позывы чаще всего означают инфекцию, и чем раньше начато лечение, тем короче оно будет. Позвоните: уточним, нужен ли приём сегодня, и при необходимости назначим анализы заранее, чтобы вы пришли уже с результатами.'),
        ('Внезапная боль в яичке или в паху — можно подождать до завтра?',
         'Нет. Остро возникшая боль в мошонке — одна из немногих ситуаций в урологии, где счёт идёт на часы: при перекруте яичка промедление стоит органа. Звоните сразу, круглосуточно. Если по описанию картина похожа на неотложную, мы направим вас на острый урологический приём в больнице Кладно немедленно.'),
        ('Не могу помочиться — что это и куда ехать?',
         'Невозможность помочиться при полном мочевом пузыре — острая задержка мочи, и это неотложное состояние: ждать до утра нельзя. Позвоните, мы скажем, куда ехать, и направим на круглосуточный урологический приём в Кладно, где вам помогут в тот же час.'),
        ('Можно ли посоветоваться по телефону до приёма?',
         'Да, именно для этого центральный телефон работает как консультационная линия. Расскажете, что беспокоит, — ответим на вопросы, скажем, нужен ли визит вообще, что можно сделать уже сейчас, чтобы стало легче, и при необходимости назначим анализы заранее. Телефонная консультация с назначением лечения и рецептом стоит 1 000 Kč и доступна после очного осмотра.'),
        ('Сколько стоит приём уролога в Праге у вас?',
         'Первичный приём с консультацией, осмотром и УЗИ мочеполовой системы — 2 500 Kč, на него отводится 45–60 минут. Контрольный приём — 1 500 Kč. Хотите, чтобы принял заведующий амбулатории MUDr. Jiří Kočárek Ph.D., — доплата 1 000 Kč, обследование при этом то же самое. Мазок на ЗППП оплачивается отдельно, 3 500 Kč.'),
        ('Нужно ли направление от врача?',
         'Нет. Мы частная амбулатория: направление не нужно, страховка не нужна, очереди нет. Достаточно позвонить и выбрать время: +420 733 55 11 33.'),
        ('Приём правда на русском или через переводчика?',
         'MUDr. Kiryl Kuzmitski говорит по-русски сам — переводчик не нужен и в кабинете нет лишних людей. На звонки тоже отвечают по-русски, круглосуточно. При приёме у заведующего амбулатории при необходимости помогает переводчик.'),
        ('Что взять с собой на первый приём?',
         'Документ и предыдущие результаты, если они есть, — но без них тоже примем. Главное: приходите с полным мочевым пузырём, иначе УЗИ придётся переносить на другой день. Направление и страховка не нужны.'),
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
        'crumb': 'Уролог в Праге',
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
        'faq_title': 'Что спрашивают, когда болит',
        'faq': faq,
        'schema': schema,
    }


def _ru_kocarek():
    body = '''
    <section class="lp" id="doctor">
      <div class="container">
        <h2 class="section-title">Кто такой MUDr. Jiří Kočárek</h2>
        <div class="lp__person">
          <img src="../../assets/img/doctor-photo-jiri.jpg" alt="MUDr. Jiří Kočárek Ph.D., MBA — заведующий амбулатории MenCare" width="458" height="458" loading="lazy" decoding="async">
          <div class="lp__text">
          <p>Более тридцати лет в урологии — в одной специальности, без смены профиля. Он из врачебной семьи: дед был практикующим врачом, дядя — ортопедом, тётя — терапевтом. После военно-медицинской подготовки и работы в Центральном военном госпитале в Праге возглавил урологию в Областной больнице Кладно.</p>
          <p>С 2006 года преподаёт на <strong>1-м и 3-м медицинских факультетах Карлова университета</strong> — то есть учит тех, кто становится урологами в Чехии. Кандидатская степень Ph.D., управленческое образование MBA. Состоит в <strong>Европейской ассоциации урологов (EAU)</strong> и <strong>Международном обществе андрологии (ISA)</strong>.</p>
          <p>В октябре 2026 года в больнице Кладно прошёл четырёхдневный робот-урологический воркшоп, и <strong>главным преподавателем на нём был он</strong>: врачи со стороны смотрели его операции по видеотрансляции и из операционной, а потом отрабатывали приёмы на роботических тренажёрах. Проще говоря, роботической хирургии у него учатся другие урологи.</p>
          <p>В 2025 году он вошёл в «Vizita Deník.cz» — серию о 250 значимых врачах Чехии. Заголовок того интервью — «Роботическая хирургия должна быть ещё и человечной».</p>
          <p>В MenCare он заведующий амбулатории. Он ведёт приём сам, консультирует сложные случаи и решает, что делать, когда ответ неочевиден.</p>
        </div>
      </div>
    </div>
        </section>


    <section class="lp" id="kladno">
      <div class="container">
        <h2 class="section-title">Отделение, которым он заведует</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/kladno-plate.webp" alt="Больничный корпус, операционный зал с роботическим манипулятором и ночной фонарь — рисунок в стиле кодексов да Винчи" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Больница, операционный зал и ночная служба — гравюра в стиле кодексов да Винчи</figcaption>
        </figure>
        <div class="lp__text">
          <p>Урологическое отделение Областной больницы Кладно основано в 1965 году и входит в число старейших в Чехии. В год там около <strong>1 500 госпитализаций и 1 200 операций</strong>. У отделения свой операционный зал, работающий круглосуточно, и собственный Центр роботической медицины.</p>
          <p>И то, ради чего это всё важно пациенту MenCare: по данным самой больницы, это <strong>единственное отделение, которое обеспечивает непрерывную круглосуточную урологическую службу на всей территории между Прагой, Мостом, Карловыми Варами, Пльзенем и Писеком</strong>. Когда мы говорим, что направим вас на острый урологический приём, речь именно о нём.</p>
          <p>Там делают весь объём специальности: радикальную простатэктомию при раке простаты, радикальную цистэктомию при запущенной опухоли мочевого пузыря, удаление камней эндоскопически и чрескожно, лапароскопические операции на почке, эндоскопические вмешательства при аденоме.</p>
          <p>Там же — обратная сторона, о которой честно пишет сама больница: сроки записи в государственную амбулаторию растут, и пациентов всё больше. К тому же врачу в нашей частной амбулатории можно попасть на этой неделе.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="about">
      <div class="container">
        <h2 class="section-title">Что это значит для пациента</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Он сам оперирует</h3>
            <p>Если по результатам обследования понадобится операция, вы обсуждаете её с тем, кто будет её делать, а не с посредником, который перескажет чужое мнение.</p>
          </div>
          <div class="lp__card">
            <h3>За ним стоит больница</h3>
            <p>Операции и сложные исследования идут в Областной больнице Кладно, где он заведует отделением. Искать хирурга, больницу и дату самостоятельно вам не придётся.</p>
          </div>
          <div class="lp__card">
            <h3>Роботическая хирургия</h3>
            <p>В Кладно он оперирует в том числе на роботической системе Versius. Для части операций — прежде всего на простате и почке — это заметно меняет восстановление.</p>
          </div>
          <div class="lp__card">
            <h3>Ургент работает круглосуточно</h3>
            <p>Отделение в Кладно — единственное на всей территории между Прагой, Мостом, Карловыми Варами, Пльзенем и Писеком, где урологическая служба работает непрерывно. Станет плохо ночью — направим туда, и вас примет уролог, а не общий приёмный покой, где его ещё нужно дождаться.</p>
          </div>
          <div class="lp__card">
            <h3>Сложный случай — к нему</h3>
            <p>Неясный диагноз, противоречивые заключения, вопрос «оперировать или нет» — это ровно те ситуации, ради которых в амбулатории есть заведующий.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="services">
      <div class="container">
        <h2 class="section-title">Как попасть к нему на приём</h2>
        <ul class="lp__price">
          <li><div><b>Доплата за приём у заведующего</b><span>Обследование то же: консультация, осмотр и УЗИ мочеполовой системы, 45–60 минут · К приёму за 2 500 Kč · При необходимости ассистенция переводчика</span></div><i>+1 000 Kč</i></li>
          <li><div><b>Приём уролога — основа цены</b><span>Консультация, осмотр и УЗИ мочеполовой системы · У MUDr. Kiryl Kuzmitski на русском, без переводчика</span></div><i>2 500 Kč</i></li>
          <li><div><b>Контрольный приём</b><span>Оценка результата, корректировка лечения, при необходимости рецепт</span></div><i>1 500 Kč</i></li>
        </ul>
        <div class="lp__cta">
          <p>Приём только по предварительной записи. Приходите с полным мочевым пузырём — без этого УЗИ придётся переносить. Направление и страховка не нужны.</p>
          <button class="btn btn--primary" type="button" data-appointment-btn>Записаться онлайн</button>
        </div>
      </div>
    </section>

    <section class="lp lp--tint">
      <div class="container">
        <h2 class="section-title">К кому записываться — к нему или к Кузмицкому</h2>
        <div class="lp__text">
          <p>Честный ответ: в большинстве случаев разницы нет. Обычный урологический вопрос — эрекция, простата, инфекции, камни, профилактический осмотр — полностью закрывает <strong>MUDr. Kiryl Kuzmitski</strong>, и он говорит по-русски без переводчика. Это дешевле на тысячу крон — ровно на размер доплаты — и доступно чаще.</p>
          <p>К заведующему стоит идти, когда вопрос сложнее обычного: вам уже ставили диагноз, с которым вы не согласны; заключения разных врачей расходятся; обсуждается операция и хочется услышать того, кто оперирует; или случай просто не укладывается в типичную картину.</p>
          <p>И в том и в другом случае вы попадаете в одну амбулаторию с одной историей болезни. Если на приёме выяснится, что нужен второй взгляд, вас не отправят начинать всё заново — врачи работают вместе.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Кто ведёт амбулаторию MenCare?',
         'MUDr. Jiří Kočárek Ph.D., MBA — уролог с более чем 30-летним стажем, заведующий урологическим отделением Областной больницы Кладно, преподаватель 1-го и 3-го медицинских факультетов Карлова университета, член Европейской ассоциации урологов (EAU) и Международного общества андрологии (ISA).'),
        ('Сколько стоит приём у заведующего амбулатории?',
         'Приём стоит 2 500 Kč — консультация, врачебный осмотр и УЗИ мочеполовой системы, 45–60 минут. Чтобы принимал заведующий, к этому добавляется доплата 1 000 Kč. Обследование при этом то же самое, у русскоговорящего уролога MUDr. Kiryl Kuzmitski оно стоит 2 500 Kč без доплаты. Контрольный приём — 1 500 Kč. Запись: +420 733 55 11 33.'),
        ('Он говорит по-русски?',
         'Приём ведётся на чешском и английском, при необходимости помогает переводчик — об этом достаточно сказать при записи. Если вам важно говорить с врачом напрямую по-русски, записывайтесь к MUDr. Kiryl Kuzmitski: он говорит по-русски сам.'),
        ('Он сам делает операции?',
         'Да. Он заведует урологическим отделением Областной больницы Кладно и оперирует там, в том числе на роботической системе Versius. Поэтому разговор об операции идёт с тем, кто её и будет делать.'),
        ('Нужно ли направление, чтобы попасть к нему?',
         'Нет. MenCare — частная амбулатория: направление и страховка не нужны, очереди нет. Достаточно позвонить по телефону +420 733 55 11 33 или записаться онлайн.'),
    ]

    schema = '''{
  "@context": "https://schema.org",
  "@type": "Physician",
  "name": "MUDr. Jiří Kočárek Ph.D., MBA",
  "honorificPrefix": "MUDr.",
  "honorificSuffix": "Ph.D., MBA",
  "jobTitle": "Заведующий амбулатории MenCare clinic",
  "medicalSpecialty": "Urologic",
  "url": "https://mencare.cz/ru/kocarek/",
  "image": "https://mencare.cz/assets/img/doctor-photo-jiri.jpg",
  "telephone": "+420733551133",
  "knowsAbout": ["Урология", "Роботическая хирургия", "Versius Surgical Robotic System",
    "Радикальная простатэктомия", "Аденома простаты", "Опухоли почки", "Варикоцеле"],
  "memberOf": [
    { "@type": "Organization", "name": "European Association of Urology (EAU)" },
    { "@type": "Organization", "name": "International Society of Andrology (ISA)" }
  ],
  "worksFor": [
    {
      "@type": "Hospital",
      "name": "Oblastní nemocnice Kladno",
      "department": { "@type": "MedicalClinic", "name": "Urologické oddělení" }
    },
    { "@type": "MedicalClinic", "name": "MenCare clinic", "url": "https://mencare.cz/" }
  ],
  "affiliation": {
    "@type": "CollegeOrUniversity",
    "name": "Univerzita Karlova — 1. a 3. lékařská fakulta"
  },
  "makesOffer": {
    "@type": "Offer",
    "itemOffered": { "@type": "Service", "name": "Обследование у заведующего амбулатории" },
    "price": "3500",
    "priceCurrency": "CZK"
  }
}'''

    return {
        'slug': 'kocarek',
        'crumb': 'MUDr. Jiří Kočárek',
        'title': 'MUDr. Jiří Kočárek Ph.D. — уролог в Праге, заведующий амбулатории MenCare',
        'social': 'MUDr. Jiří Kočárek Ph.D. — уролог в Праге',
        'desc': ('MUDr. Jiří Kočárek Ph.D., MBA — уролог с 30-летним стажем, заведующий '
                 'урологическим отделением больницы Кладно, преподаватель Карлова университета, '
                 'член EAU и ISA. Ведёт амбулаторию MenCare в Праге, обследование 3 500 Kč. '
                 '📞 +420 733 55 11 33.'),
        'keywords': ('Jiří Kočárek, MUDr. Jiří Kočárek, Кочарек уролог, Кочарек Прага, '
                     'уролог Кладно, заведующий урологическим отделением Кладно, '
                     'роботическая простатэктомия Прага, Versius уролог, '
                     'уролог Прага, частный уролог Прага, MenCare clinic'),
        'h1': 'MUDr. Jiří Kočárek Ph.D., MBA',
        'lead': 'Заведующий амбулатории MenCare · Заведующий урологическим отделением Областной больницы Кладно · Преподаватель Карлова университета · 30+ лет в урологии',
        'facts': [
            ('🏥', 'Заведующий урологией больницы Кладно'),
            ('🏛', 'Карлов университет — 1-й и 3-й медфакультет'),
            ('🌍', 'Член EAU и ISA'),
            ('🤖', 'Учит роботической хирургии других урологов'),
        ],
        'body': body,
        'faq_title': 'Вопросы о приёме у заведующего',
        'faq': faq,
        'schema': schema,
    }


def _cs_kocarek():
    body = '''
    <section class="lp" id="doctor">
      <div class="container">
        <h2 class="section-title">Kdo je MUDr. Jiří Kočárek</h2>
        <div class="lp__person">
          <img src="../../assets/img/doctor-photo-jiri.jpg" alt="MUDr. Jiří Kočárek Ph.D., MBA — primář ambulance MenCare" width="458" height="458" loading="lazy" decoding="async">
          <div class="lp__text">
          <p>Přes třicet let v urologii — v jednom oboru, bez přeskakování. Pochází z lékařské rodiny: dědeček byl praktický lékař, strýc ortoped, teta internistka. Po vojenské lékařské přípravě a zkušenostech z Ústřední vojenské nemocnice v Praze převzal vedení urologie v Oblastní nemocnici Kladno.</p>
          <p>Od roku 2006 vyučuje na <strong>1. a 3. lékařské fakultě Univerzity Karlovy</strong> — učí tedy ty, z nichž se v Česku stávají urologové. Titul Ph.D., manažerské vzdělání MBA. Je členem <strong>Evropské urologické asociace (EAU)</strong> a <strong>Mezinárodní společnosti pro andrologii (ISA)</strong>.</p>
          <p>V říjnu 2026 proběhl v kladenské nemocnici čtyřdenní urologický robotický workshop a <strong>předním školitelem na něm byl právě on</strong>: lékaři odjinud sledovali jeho operace videopřenosem i přímo na sále a odpoledne trénovali na robotických trenažérech. Jinými slovy, robotickou chirurgii se u něj učí jiní urologové.</p>
          <p>V roce 2025 se dostal do série „Vizita Deník.cz" o 250 významných lékařích v Česku. Titulek toho rozhovoru zní „Robotická chirurgie musí být i lidská".</p>
          <p>V MenCare je primářem ambulance. Sám ordinuje, konzultuje složité případy a rozhoduje tam, kde odpověď není zřejmá.</p>
        </div>
      </div>
    </div>
        </section>


    <section class="lp" id="kladno">
      <div class="container">
        <h2 class="section-title">Oddělení, které vede</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/kladno-plate.webp" alt="Nemocniční budova, operační sál s robotickým ramenem a noční lucerna — kresba ve stylu da Vinciho kodexů" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Nemocnice, operační sál a noční služba — kresba ve stylu da Vinciho kodexů</figcaption>
        </figure>
        <div class="lp__text">
          <p>Urologické oddělení Oblastní nemocnice Kladno bylo založeno v roce 1965 a patří k nejstarším v České republice. Ročně tam proběhne zhruba <strong>1 500 hospitalizací a 1 200 operačních výkonů</strong>. Oddělení má vlastní operační sál v provozu 24 hodin denně a Centrum robotické medicíny.</p>
          <p>A to podstatné pro pacienta MenCare: podle samotné nemocnice je to <strong>jediné pracoviště, které nepřetržitě zajišťuje čtyřiadvacetihodinovou urologickou službu v celém okolí mezi Prahou, Mostem, Karlovými Vary, Plzní a Pískem</strong>. Když říkáme, že vás nasměrujeme na akutní urologický příjem, je řeč právě o něm.</p>
          <p>Dělá se tam celý rozsah oboru: radikální prostatektomie u karcinomu prostaty, radikální cystektomie u pokročilého nádoru měchýře, odstranění kamenů endoskopicky i perkutánně, laparoskopické operace ledviny, endoskopické výkony u zbytnělé prostaty.</p>
          <p>A druhá strana mince, o které nemocnice sama otevřeně informuje: objednací lhůty do státní ambulance se výrazně prodlužují a pacientů přibývá. K témuž lékaři se v naší soukromé ambulanci dostanete tento týden.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="about">
      <div class="container">
        <h2 class="section-title">Co to znamená pro pacienta</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Operuje osobně</h3>
            <p>Pokud z vyšetření vyjde operace, probíráte ji s tím, kdo ji bude dělat — ne s prostředníkem, který tlumočí cizí názor.</p>
          </div>
          <div class="lp__card">
            <h3>Za ním stojí nemocnice</h3>
            <p>Operace a složitější vyšetření probíhají v Oblastní nemocnici Kladno, kde vede oddělení. Shánět chirurga, nemocnici a termín nemusíte.</p>
          </div>
          <div class="lp__card">
            <h3>Robotická chirurgie</h3>
            <p>V Kladně operuje mimo jiné na robotickém systému Versius. U části výkonů — především na prostatě a ledvině — to znatelně mění rekonvalescenci.</p>
          </div>
          <div class="lp__card">
            <h3>Urgent funguje nonstop</h3>
            <p>Kladenské oddělení je jediné v celém okolí mezi Prahou, Mostem, Karlovými Vary, Plzní a Pískem, kde urologická služba běží nepřetržitě. Když se v noci přitíží, nasměrujeme vás tam a přijme vás urolog, ne obecný příjem, kde se na něj teprve čeká.</p>
          </div>
          <div class="lp__card">
            <h3>Složitý případ patří k němu</h3>
            <p>Nejasná diagnóza, rozporuplné nálezy, otázka „operovat, nebo ne" — přesně kvůli tomu má ambulance primáře.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="services">
      <div class="container">
        <h2 class="section-title">Jak se k němu objednat</h2>
        <ul class="lp__price">
          <li><div><b>Příplatek za vyšetření primářem</b><span>Vyšetření je stejné: konzultace, vyšetření a ultrazvuk močových cest, 45–60 minut · K vyšetření za 2 500 Kč</span></div><i>+1 000 Kč</i></li>
          <li><div><b>Vyšetření u urologa — základ ceny</b><span>Konzultace, vyšetření a ultrazvuk močových cest · MUDr. Kiryl Kuzmitski ordinuje každý den</span></div><i>2 500 Kč</i></li>
          <li><div><b>Kontrolní vyšetření</b><span>Zhodnocení výsledku, úprava léčby, v případě potřeby recept</span></div><i>1 500 Kč</i></li>
        </ul>
        <div class="lp__cta">
          <p>Pouze po předchozím objednání. Přijďte s plným močovým měchýřem — bez toho se ultrazvuk musí přeložit. Doporučení od praktika ani pojištění nepotřebujete.</p>
          <button class="btn btn--primary" type="button" data-appointment-btn>Objednat se online</button>
        </div>
      </div>
    </section>

    <section class="lp lp--tint">
      <div class="container">
        <h2 class="section-title">K primáři, nebo k doktoru Kuzmitskému</h2>
        <div class="lp__text">
          <p>Upřímná odpověď: ve většině případů v tom není rozdíl. Běžnou urologickou otázku — erekce, prostata, infekce, kameny, preventivní prohlídka — plně pokryje <strong>MUDr. Kiryl Kuzmitski</strong>, a je to o tisíc korun levnější — přesně o ten příplatek — a dostupnější.</p>
          <p>K primáři má smysl jít, když je věc složitější: už máte diagnózu, se kterou nesouhlasíte; nálezy různých lékařů se rozcházejí; řeší se operace a chcete slyšet toho, kdo operuje; nebo se případ prostě nevejde do běžného obrázku.</p>
          <p>Tak jako tak jste v jedné ambulanci s jednou dokumentací. Pokud se při vyšetření ukáže, že je potřeba druhý pohled, nezačínáte znovu od nuly — lékaři pracují společně.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Kdo vede ambulanci MenCare?',
         'MUDr. Jiří Kočárek Ph.D., MBA — urolog s více než třicetiletou praxí, primář urologického oddělení Oblastní nemocnice Kladno, vyučující na 1. a 3. lékařské fakultě Univerzity Karlovy, člen Evropské urologické asociace (EAU) a Mezinárodní společnosti pro andrologii (ISA).'),
        ('Kolik stojí vyšetření u primáře ambulance?',
         'Vyšetření stojí 2 500 Kč — konzultace, vyšetření a ultrazvuk močových cest, 45–60 minut. Pokud vás má vyšetřit primář, připočítává se příplatek 1 000 Kč; vyšetření je přitom úplně stejné. U MUDr. Kiryla Kuzmitského je to 2 500 Kč bez příplatku, kontrolní vyšetření 1 500 Kč. Objednání: +420 733 55 11 33.'),
        ('Operuje osobně?',
         'Ano. Vede urologické oddělení Oblastní nemocnice Kladno a operuje tam, mimo jiné na robotickém systému Versius. Operaci tedy probíráte s tím, kdo ji provede.'),
        ('Potřebuji doporučení od praktického lékaře?',
         'Ne. MenCare je soukromá ambulance: doporučení ani pojištění nepotřebujete a nestojí se fronta. Stačí zavolat na +420 733 55 11 33 nebo se objednat online.'),
        ('Jak dlouho vyšetření trvá?',
         'Na vyšetření je vyhrazeno 45–60 minut — dost času na rozhovor o potížích, vyšetření, ultrazvuk a klidné vysvětlení nálezu.'),
    ]

    schema = '''{
  "@context": "https://schema.org",
  "@type": "Physician",
  "name": "MUDr. Jiří Kočárek Ph.D., MBA",
  "honorificPrefix": "MUDr.",
  "honorificSuffix": "Ph.D., MBA",
  "jobTitle": "Primář ambulance MenCare clinic",
  "medicalSpecialty": "Urologic",
  "url": "https://mencare.cz/cs/kocarek/",
  "image": "https://mencare.cz/assets/img/doctor-photo-jiri.jpg",
  "telephone": "+420733551133",
  "knowsAbout": ["Urologie", "Robotická chirurgie", "Versius Surgical Robotic System",
    "Radikální prostatektomie", "Adenom prostaty", "Nádory ledviny", "Varikokéla"],
  "memberOf": [
    { "@type": "Organization", "name": "European Association of Urology (EAU)" },
    { "@type": "Organization", "name": "International Society of Andrology (ISA)" }
  ],
  "worksFor": [
    {
      "@type": "Hospital",
      "name": "Oblastní nemocnice Kladno",
      "department": { "@type": "MedicalClinic", "name": "Urologické oddělení" }
    },
    { "@type": "MedicalClinic", "name": "MenCare clinic", "url": "https://mencare.cz/" }
  ],
  "affiliation": {
    "@type": "CollegeOrUniversity",
    "name": "Univerzita Karlova — 1. a 3. lékařská fakulta"
  },
  "makesOffer": {
    "@type": "Offer",
    "itemOffered": { "@type": "Service", "name": "Vyšetření primářem ambulance" },
    "price": "3500",
    "priceCurrency": "CZK"
  }
}'''

    return {
        'slug': 'kocarek',
        'crumb': 'MUDr. Jiří Kočárek',
        'title': 'MUDr. Jiří Kočárek Ph.D. — urolog Praha, primář ambulance MenCare',
        'social': 'MUDr. Jiří Kočárek Ph.D. — urolog v Praze',
        'desc': ('MUDr. Jiří Kočárek Ph.D., MBA — urolog s třicetiletou praxí, primář '
                 'urologického oddělení Oblastní nemocnice Kladno, vyučující na Univerzitě '
                 'Karlově, člen EAU a ISA. Vede ambulanci MenCare v Praze, vyšetření 3 500 Kč. '
                 '📞 +420 733 55 11 33.'),
        'keywords': ('Jiří Kočárek, MUDr. Jiří Kočárek, Kočárek urolog, urolog Praha, '
                     'primář urologie Kladno, urologické oddělení Kladno, '
                     'robotická prostatektomie Praha, Versius urolog, '
                     'soukromý urolog Praha, MenCare clinic'),
        'h1': 'MUDr. Jiří Kočárek Ph.D., MBA',
        'lead': 'Primář ambulance MenCare · Primář urologického oddělení Oblastní nemocnice Kladno · Vyučující na Univerzitě Karlově · 30+ let v urologii',
        'facts': [
            ('🏥', 'Primář urologie Oblastní nemocnice Kladno'),
            ('🏛', 'Univerzita Karlova — 1. a 3. lékařská fakulta'),
            ('🌍', 'Člen EAU a ISA'),
            ('🤖', 'Robotickou chirurgii u něj učí jiní urologové'),
        ],
        'body': body,
        'faq_title': 'Časté dotazy k vyšetření u primáře',
        'faq': faq,
        'schema': schema,
    }


def _cs_urolog_praha():
    body = '''
    <section class="lp" id="doctor">
      <div class="container">
        <h2 class="section-title">Kdo vás vyšetří</h2>
        <div class="lp__text">
          <p>Ambulanci vede <strong>MUDr. Jiří Kočárek Ph.D., MBA</strong> — primář urologického oddělení Oblastní nemocnice Kladno, vyučující na 1. a 3. lékařské fakultě Univerzity Karlovy, člen Evropské urologické asociace (EAU) a Mezinárodní společnosti pro andrologii (ISA). Přes třicet let v jednom oboru. Konzultuje složité případy, sám operuje a rozhoduje tam, kde odpověď není zřejmá.</p>
          <p>Každodenní ordinaci vede <strong>MUDr. Kiryl Kuzmitski</strong> — urolog, který mluví česky, anglicky i rusky. Chodí se k němu s erekcí, prostatou, infekcemi a vším, o čem se mluví nerado.</p>
          <p>To je celá urologie ambulance — dva lékaři, kteří své pacienty znají. Nepředáváme vás mezi ordinacemi a nezačínáme vyšetření větou „a kdo vás posílá".</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="about">
      <div class="container">
        <h2 class="section-title">Proč k nám místo čekání na termín</h2>
        <p class="lp__lead">Na urologii se běžně čeká týdny až měsíce a bez doporučení od praktického lékaře se člověk často neobjedná vůbec. U nás to funguje jinak.</p>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Bez doporučení a bez fronty</h3>
            <p>Jsme soukromá ambulance: doporučení od praktika nepotřebujete, pojišťovnu neřešíme, čekací listina neexistuje. Stačí zavolat a vybrat si termín.</p>
          </div>
          <div class="lp__card">
            <h3>45–60 minut na vyšetření</h3>
            <p>Tolik zabere pořádný rozhovor, vyšetření a ultrazvuk. Tam, kde je na urologa vyhrazeno půl hodiny, se něco z toho musí zkrátit.</p>
          </div>
          <div class="lp__card">
            <h3>Jen urologie</h3>
            <p>Jeden obor, ve kterém lékaři pracují desítky let. Ne „praktik, pediatr a k tomu urolog" — ale mužské zdraví a močové cesty, a nic jiného.</p>
          </div>
          <div class="lp__card">
            <h3>Ceny víte dopředu</h3>
            <p>Vyšetření 2 500 Kč včetně ultrazvuku, kontrola 1 500 Kč. Žádné doúčtování po návštěvě a žádné „to vám řekneme potom".</p>
          </div>
          <div class="lp__card">
            <h3>Telefon nonstop</h3>
            <p>Ne „po–so od 8 do 20". Zavolejte v noci — někdo to zvedne, a je to člověk, ne call centrum.</p>
          </div>
          <div class="lp__card">
            <h3>Dovedeme vás k operaci</h3>
            <p>Co jde udělat v ambulanci, uděláme na místě. Operace organizujeme v Oblastní nemocnici Kladno a v partnerských urologiích. Shánět chirurga a nemocnici sami nemusíte.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="visit">
      <div class="container">
        <h2 class="section-title">Jak probíhá první vyšetření</h2>
        <ol class="lp__steps">
          <li><strong>Telefon.</strong> Zvedá ho vedoucí ambulance, ne automat. Domluvíme termín, řekneme, ke komu se objednat, a odpovíme na to, co vás trápí právě teď. Když se nedovoláte, zavoláme zpátky sami.</li>
          <li><strong>Příprava.</strong> Přijďte s plným močovým měchýřem — bez toho se ultrazvuk musí přeložit na jiný den. Nic dalšího není potřeba: ani doporučení, ani odběry předem.</li>
          <li><strong>Rozhovor.</strong> Lékař se vyptá podrobně: potíže, odkdy, způsob života, chronické nemoci, léky. V klidu a bez fronty za dveřmi.</li>
          <li><strong>Vyšetření a ultrazvuk.</strong> Fyzikální vyšetření a ultrazvuk močových cest — ledviny, měchýř, prostata, podle potřeby šourek. Vše na místě, při téže návštěvě.</li>
          <li><strong>Plán.</strong> Neodcházíte s papírkem „obraťte se na specialistu", ale se srozumitelnou odpovědí: co to je, co dělat teď, co ještě ověřit a jestli je na místě operace.</li>
          <li><strong>Kontrola.</strong> Za domluvenou dobu kontrolní vyšetření za 1 500 Kč. Bydlíte-li jinde, lékař zavolá sám, upraví léčbu a v případě potřeby vystaví recept.</li>
        </ol>
      </div>
    </section>

    <section class="lp lp--tint" id="areas">
      <div class="container">
        <h2 class="section-title">S čím k nám lidé chodí</h2>
        <p class="lp__lead">To nejčastější je níže. Pokud tam to vaše není, zavolejte: řekneme, jestli je to na urologa, zdarma a ještě před objednáním.</p>
        <ul class="lp__tags">
          <li><a href="../articles/erektilnaya-disfunkciya.html">Poruchy erekce</a></li>
          <li><a href="../articles/prostata-posle-40.html">Prostata: zánět, adenom, PSA</a></li>
          <li><a href="../articles/proverka-na-infekcii.html">Vyšetření na pohlavní nemoci</a></li>
          <li>Časté a bolestivé močení</li>
          <li>Kameny v ledvinách a měchýři</li>
          <li>Záněty močových cest</li>
          <li><a href="../articles/varikocele.html">Varikokéla</a></li>
          <li><a href="../articles/frenuloplastika.html">Krátká uzdička</a></li>
          <li><a href="../articles/obrezanie-fimoz.html">Fimóza a obřízka</a></li>
          <li>Mužská neplodnost</li>
          <li>Testosteron a hormonální potíže</li>
          <li>Preventivní prohlídka po čtyřicítce</li>
        </ul>
      </div>
    </section>

    <section class="lp" id="services">
      <div class="container">
        <h2 class="section-title">Ceník</h2>
        <ul class="lp__price">
          <li><div><b>Vyšetření u urologa MUDr. Kiryla Kuzmitského</b><span>Konzultace, vyšetření a ultrazvuk močových cest · 45–60 minut</span></div><i>2 500 Kč</i></li>
          <li><div><b>Příplatek za vyšetření primářem MUDr. Jiřím Kočárkem Ph.D.</b><span>Vyšetření je stejné, vede ho primář urologického oddělení nemocnice Kladno · K vyšetření za 2 500 Kč</span></div><i>+1 000 Kč</i></li>
          <li><div><b>Kontrolní vyšetření</b><span>Zhodnocení výsledku, úprava léčby, v případě potřeby recept</span></div><i>1 500 Kč</i></li>
          <li><div><b>Telefonická konzultace</b><span>Po osobním vyšetření: lékař nasadí léčbu a v případě potřeby vystaví recept</span></div><i>1 000 Kč</i></li>
          <li><div><b>Stěr na pohlavně přenosné nemoci</b><span>Chlamydie, kapavka, mykoplazma, ureaplazma, trichomonáda a další · Hradí se zvlášť od vyšetření</span></div><i>3 500 Kč</i></li>
        </ul>
        <div class="lp__cta">
          <p>Ambulance pracuje pouze za přímou úhradu. S komerčním pojištěním si můžete o proplacení požádat sami u své pojišťovny. <a href="../#services">Celý ceník včetně operací →</a></p>
          <button class="btn btn--primary" type="button" data-appointment-btn>Objednat se online</button>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="urgent">
      <div class="container">
        <h2 class="section-title">Když to chytne v noci</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/kladno-plate.webp" alt="Noční lucerna, zvonek a přesýpací hodiny — kresba ve stylu da Vinciho kodexů" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Noční služba — kresba ve stylu da Vinciho kodexů</figcaption>
        </figure>
        <div class="lp__text">
          <p>Ledvinová kolika, řezání při močení, krev v moči, náhlá bolest v šourku, nemožnost se vymočit — to nejsou věci, se kterými se čeká do pondělí. <strong>Telefon +420 733 55 11 33 funguje nonstop</strong> a zvedá ho člověk, ne automat.</p>
          <p>Co se dá vyřešit po telefonu ještě před návštěvou: lékař poradí, co z léků proti bolesti je ve vašem případě na místě, kolik pít a čemu se vyhnout, aby se stav nezhoršil; v případě potřeby naordinuje odběry předem — a na vyšetření přijdete rovnou s výsledky, bez druhé cesty.</p>
          <p>A když je z popisu jasné, že čekat nelze, <strong>nasměrujeme vás na akutní urologický příjem Oblastní nemocnice Kladno, který funguje nonstop, 24/7</strong>. Rozdíl je zásadní: ve většině nemocnic skončíte s ledvinovou kolikou na obecném příjmu a čekáte, až na vás urolog dojde. V Kladně je urgentní příjem přímo urologický: podle samotné nemocnice je to jediné pracoviště s nepřetržitou čtyřiadvacetihodinovou urologickou službou v celém okolí mezi Prahou, Mostem, Karlovými Vary, Plzní a Pískem. Oddělení vede primář naší ambulance.</p>
        </div>
      </div>
    </section>

    <section class="lp">
      <div class="container">
        <h2 class="section-title">Když bude potřeba operace</h2>
        <div class="lp__text">
          <p>Nejhorší na soukromé ambulanci je slyšet „budete potřebovat operaci" a zůstat s tím sám. U nás se to nestává.</p>
          <p>Operace a složitější vyšetření organizujeme v <strong>Oblastní nemocnici Kladno</strong>, kde MUDr. Jiří Kočárek Ph.D. vede urologické oddělení a operuje mimo jiné na robotickém systému Versius. Něco se dělá v partnerských urologiích po Česku, pokud je to rychlejší nebo blíž k vám.</p>
          <p>Plastika krátké uzdičky 17 000 Kč. Obřízka při fimóze 25 000 Kč. Operace varikokély s hospitalizací 27 000 Kč. Operace ledvin a močového měchýře od 30 000 Kč. Robotické operace od 38 000 Kč.</p>
          <p>O operaci se nikdy nerozhoduje na prvním vyšetření ve spěchu: nejdřív vyšetření, pak rozhovor, a teprve potom termín.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Bolí to právě teď — co mám dělat?',
         'Zavolejte: +420 733 55 11 33, nonstop. Z popisu lékař pozná, jestli to vydrží do ordinace, nebo je potřeba jet hned. Poradí, co z léků proti bolesti je na místě, kolik pít a čemu se vyhnout. Když čekat nelze, nasměrujeme vás na akutní urologický příjem Oblastní nemocnice Kladno — funguje 24/7.'),
        ('Řezání při močení, krev v moči — je to akutní?',
         'Krev v moči je vždy důvod ukázat se urologovi, i když se objevila jednou a víc se neopakovala. Řezání a časté nucení nejčastěji znamená infekci a čím dřív se začne léčit, tím kratší léčba bude. Zavolejte: řekneme, jestli je potřeba termín ještě dnes, a v případě potřeby naordinujeme odběry předem.'),
        ('Náhlá bolest ve varleti — může to počkat do zítřka?',
         'Ne. Náhle vzniklá bolest v šourku je jedna z mála situací v urologii, kde jde o hodiny: při torzi varlete znamená odklad ztrátu orgánu. Volejte hned, nonstop. Pokud popis odpovídá akutnímu stavu, nasměrujeme vás na urologický příjem v Kladně okamžitě.'),
        ('Potřebuji doporučení od praktického lékaře?',
         'Ne. Jsme soukromá ambulance: doporučení nepotřebujete, pojištění neřešíme a čekací listina neexistuje. Stačí zavolat a vybrat si termín: +420 733 55 11 33.'),
        ('Jak rychle se k vám dá objednat?',
         'Zpravidla v řádu dnů, ne měsíců — ordinujeme striktně na objednání, takže volné termíny jsou vidět hned. Nejbližší volný termín ukazuje tlačítko objednání na této stránce, po telefonu to ale zjistíte nejrychleji: +420 733 55 11 33, nonstop.'),
        ('Kolik stojí vyšetření u urologa v Praze?',
         'První vyšetření s konzultací, vyšetřením a ultrazvukem močových cest stojí 2 500 Kč a je na něj vyhrazeno 45–60 minut. Kontrolní vyšetření 1 500 Kč. Pokud vás má vyšetřit primář ambulance MUDr. Jiří Kočárek Ph.D., připočítává se příplatek 1 000 Kč; vyšetření je přitom stejné. Stěr na pohlavní nemoci se hradí zvlášť, 3 500 Kč.'),
        ('Co si mám vzít s sebou na první vyšetření?',
         'Doklad a předchozí výsledky, pokud je máte — ale i bez nich vás vyšetříme. Hlavní věc: přijďte s plným močovým měchýřem, jinak se ultrazvuk musí přeložit na jiný den. Doporučení ani pojištění nepotřebujete.'),
        ('Mluví u vás lékař anglicky nebo rusky?',
         'Ano. MUDr. Kiryl Kuzmitski ordinuje česky, anglicky i rusky, takže tlumočníka nepotřebujete a v ordinaci nejsou lidé navíc. Na telefonu je to stejné.'),
    ]

    schema = '''{
  "@context": "https://schema.org",
  "@type": "MedicalClinic",
  "name": "MenCare clinic — urologie Praha",
  "medicalSpecialty": "Urologic",
  "url": "https://mencare.cz/cs/urolog-praha/",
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
  "availableLanguage": ["Czech", "English", "Russian"],
  "medicalStaff": [
    {
      "@type": "Physician",
      "name": "MUDr. Jiří Kočárek Ph.D., MBA",
      "medicalSpecialty": "Urologic",
      "jobTitle": "Primář ambulance"
    },
    {
      "@type": "Physician",
      "name": "MUDr. Kiryl Kuzmitski",
      "medicalSpecialty": "Urologic",
      "knowsLanguage": ["Czech", "English", "Russian"]
    }
  ],
  "makesOffer": [
    {
      "@type": "Offer",
      "itemOffered": { "@type": "Service", "name": "Vyšetření u urologa: konzultace, vyšetření a ultrazvuk" },
      "price": "2500",
      "priceCurrency": "CZK"
    },
    {
      "@type": "Offer",
      "itemOffered": { "@type": "Service", "name": "Kontrolní vyšetření" },
      "price": "1500",
      "priceCurrency": "CZK"
    }
  ]
}'''

    return {
        'slug': 'urolog-praha',
        'crumb': 'Urolog Praha',
        'title': 'Urolog Praha — bez doporučení a bez čekání, vyšetření 2 500 Kč | MenCare',
        'social': 'Urolog Praha — bez doporučení a bez čekání',
        'desc': ('Soukromá urologická ambulance v Praze 5: jen urologie, vyšetření 45–60 minut '
                 'za 2 500 Kč včetně ultrazvuku, kontrola 1 500 Kč. Bez doporučení od praktika '
                 'a bez čekací listiny. Vede MUDr. Jiří Kočárek Ph.D., primář urologie nemocnice '
                 'Kladno. 📞 +420 733 55 11 33 nonstop.'),
        'keywords': ('urolog Praha, urologie Praha, soukromý urolog Praha, urolog bez doporučení, '
                     'urolog bez objednání Praha, urolog Praha 5, urologická ambulance Praha, '
                     'vyšetření u urologa cena, urolog Smíchov, urolog ihned Praha, '
                     'MUDr. Jiří Kočárek, MUDr. Kiryl Kuzmitski, MenCare clinic'),
        'h1': 'Urolog v Praze — bez doporučení a bez čekání',
        'lead': 'Jen urologie · Ambulanci vede primář urologie nemocnice Kladno · Vyšetření 2 500 Kč včetně ultrazvuku · Telefon nonstop',
        'facts': [
            ('🚫', 'Bez doporučení od praktika a bez fronty'),
            ('⏱', '45–60 minut na vyšetření, lékař nespěchá'),
            ('💳', 'Vyšetření 2 500 Kč · kontrola 1 500 Kč'),
            ('🏥', 'Operace v nemocnici Kladno a u partnerů'),
        ],
        'body': body,
        'faq_title': 'Na co se ptáte, když to bolí',
        'faq': faq,
        'schema': schema,
    }


def _ru_zppp():
    body = '''
    <section class="lp" id="when">
      <div class="container">
        <h2 class="section-title">Когда идти, чтобы анализ что-то показал</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/zppp-plate.webp" alt="Песочные часы, лабораторная посуда, микроскоп и восковая печать — рисунок в стиле кодексов да Винчи" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Сроки, стекло и печать на записи — гравюра в стиле кодексов да Винчи</figcaption>
        </figure>
        <div class="lp__text">
          <p>Самая частая ошибка — побежать сдавать мазок на следующее утро. Слишком рано: инфекции нужно время, чтобы её стало видно, и отрицательный результат в первые дни не значит ничего.</p>
          <p><strong>Через 3–7 дней</strong> после контакта имеет смысл мазок на бактерии: хламидии, гонорею, микоплазму, уреаплазму, трихомонаду. Если появились выделения, резь или боль — идите сразу, не дожидаясь срока: это уже не скрининг, а лечение.</p>
          <p><strong>Через 4–6 недель</strong> — кровь на ВИЧ, сифилис, гепатиты B и C. Раньше анализ может быть отрицательным при том, что заражение произошло, поэтому врач на приёме обычно расписывает два захода: мазок сейчас, кровь позже.</p>
          <p>И отдельно: если контакт был в последние 72 часа и риск ВИЧ реальный, счёт идёт на часы — существует постконтактная профилактика, и начинать её нужно немедленно. Позвоните, не ждите утра.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="about">
      <div class="container">
        <h2 class="section-title">Как это устроено у нас</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Никто не узнает</h3>
            <p>Приём частный, страховая не участвует, в её системе ничего не появляется. Результат вы получаете лично. Никаких уведомлений ни работодателю, ни семейному врачу.</p>
          </div>
          <div class="lp__card">
            <h3>Телефон ночью отвечает</h3>
            <p>Этот вопрос редко возникает в рабочее время. Звоните когда угодно: скажем, когда идти, нужно ли бежать прямо сейчас и что делать до приёма.</p>
          </div>
          <div class="lp__card">
            <h3>Без осуждения</h3>
            <p>Врач расспрашивает, чтобы понять, что именно проверять, а не чтобы дать оценку. Мужчины приходят с этим постоянно — для нас это обычный приём.</p>
          </div>
          <div class="lp__card">
            <h3>Лечение тут же</h3>
            <p>Если что-то нашли, лечение назначают здесь же, а не отправляют искать другого врача. Контрольный приём после курса — 1 500 Kč.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="what">
      <div class="container">
        <h2 class="section-title">Что именно проверяют</h2>
        <div class="lp__text">
          <p><strong>Мазок из уретры — 3 500 Kč.</strong> Хламидии, гонорея, микоплазма, уреаплазма, трихомонада и другие бактерии. Это основной анализ после случайной связи, и обычно его достаточно, чтобы закрыть вопрос.</p>
          <p><strong>Кровь по показаниям.</strong> ВИЧ, сифилис, гепатиты B и C — врач решает на приёме, нужны ли они в вашем случае и когда их сдавать. Лабораторные анализы оплачиваются отдельно.</p>
          <p><strong>Приём уролога — 2 500 Kč</strong> и оплачивается отдельно от мазка: это консультация, врачебный осмотр и УЗИ мочеполовой системы, 45–60 минут. Без приёма мазок не берут — врач должен видеть, что происходит, иначе проверять можно не то.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="signs">
      <div class="container">
        <h2 class="section-title">Когда ждать уже нельзя</h2>
        <div class="lp__text">
          <p>Эти признаки означают, что инфекция уже есть и развивается. Тут вопрос не в сроках анализа, а в том, чтобы начать лечение:</p>
          <p>• выделения из уретры, особенно по утрам;<br>
             • резь или жжение при мочеиспускании;<br>
             • покраснение, сыпь, язвочки или пузырьки на половом члене;<br>
             • боль в яичке или в промежности;<br>
             • увеличенные лимфоузлы в паху;<br>
             • боль при сексе.</p>
          <p>Если покраснение есть, а инфекции не нашли, причина бывает другой — разбор всех видов воспаления мы собрали отдельно: <a href="../balanit-praha/">почему краснеет головка</a>.</p>
          <p>Нелеченая инфекция не проходит сама. Хламидиоз и гонорея у мужчин часто текут почти без симптомов и всплывают уже осложнениями: простатит, воспаление придатка яичка, проблемы с зачатием. Именно поэтому проверяются и те, у кого ничего не болит.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Через сколько дней после случайной связи идти сдавать анализы?',
         'На бактериальные инфекции — хламидии, гонорею, микоплазму, уреаплазму, трихомонаду — мазок имеет смысл через 3–7 дней. Раньше анализ может не показать ничего, хотя заражение произошло. Кровь на ВИЧ, сифилис и гепатиты сдают через 4–6 недель. Если уже появились выделения, резь или боль — идите сразу, не дожидаясь срока. Запись: +420 733 55 11 33, круглосуточно.'),
        ('Узнает ли кто-нибудь, что я проверялся?',
         'Нет. Приём частный и оплачивается напрямую, страховая компания в нём не участвует, и в её системе ничего не появляется. Результат вы получаете лично. Ни работодателю, ни семейному врачу ничего не уходит.'),
        ('Сколько стоит проверка на ЗППП в Праге?',
         'Мазок на инфекции, передающиеся половым путём, — 3 500 Kč. Приём уролога с консультацией, осмотром и УЗИ оплачивается отдельно, 2 500 Kč. Без приёма мазок не берётся: врач должен видеть картину, иначе можно проверять не то. Анализы крови по показаниям оплачиваются отдельно.'),
        ('Был незащищённый контакт вчера ночью — что делать прямо сейчас?',
         'Позвоните: +420 733 55 11 33 работает круглосуточно. Если риск ВИЧ реальный и прошло меньше 72 часов, существует постконтактная профилактика, и начинать её нужно немедленно — тут счёт идёт на часы, а не на дни. Если такого риска нет, врач скажет, через сколько дней идти сдавать мазок, чтобы результат что-то значил.'),
        ('У меня ничего не болит, но контакт был. Проверяться?',
         'Да. У мужчин хламидиоз и гонорея часто протекают почти без симптомов и дают о себе знать уже осложнениями: простатитом, воспалением придатка яичка, проблемами с зачатием. Отсутствие жалоб не означает отсутствия инфекции.'),
        ('Нужно ли приходить с партнёршей или партнёром?',
         'На приём — нет. Но если инфекцию находят, лечиться нужно обоим одновременно, иначе вы передадите её друг другу снова. Врач объяснит, что именно сказать партнёру и какие анализы ему сдать.'),
    ]

    return {
        'slug': 'analizy-zppp-praha',
        'crumb': 'Анализы на ЗППП',
        'title': 'Анализы на ЗППП в Праге на русском — мазок 3 500 Kč, анонимно | MenCare',
        'social': 'Анализы на ЗППП в Праге — анонимно, на русском',
        'desc': ('Проверка на инфекции после случайной связи в Праге: мазок на хламидии, '
                 'гонорею, микоплазму, уреаплазму и трихомонаду — 3 500 Kč, приём уролога '
                 '2 500 Kč. Без страховой, конфиденциально, приём на русском. Телефон '
                 'круглосуточно: +420 733 55 11 33.'),
        'keywords': ('анализы на ЗППП Прага, мазок на ЗППП Прага, проверка на инфекции Прага, '
                     'ЗППП после случайной связи, анонимные анализы Прага, STD тест Прага, '
                     'хламидии гонорея Прага, венеролог Прага на русском, уролог ЗППП Прага, '
                     'анализ на ВИЧ Прага, MenCare clinic'),
        'h1': 'Анализы на ЗППП в Праге — без страховой и без лишних вопросов',
        'lead': 'Мазок на инфекции 3 500 Kč · Приём уролога на русском 2 500 Kč · Страховая не участвует · Телефон отвечает ночью',
        'facts': [
            ('🔒', 'Конфиденциально — страховая не участвует'),
            ('🗣', 'Приём на русском, без переводчика'),
            ('📞', 'Телефон круглосуточно — звоните ночью'),
            ('💊', 'Нашли — лечим здесь же, не пересылаем'),
        ],
        'body': body,
        'faq_title': 'Что спрашивают в первую очередь',
        'faq': faq,
        'schema': None,
    }


def _cs_zppp():
    body = '''
    <section class="lp" id="when">
      <div class="container">
        <h2 class="section-title">Kdy jít, aby test vůbec něco ukázal</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/zppp-plate.webp" alt="Přesýpací hodiny, laboratorní sklo, mikroskop a vosková pečeť — kresba ve stylu da Vinciho kodexů" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Lhůty, sklo a pečeť na záznamu — kresba ve stylu da Vinciho kodexů</figcaption>
        </figure>
        <div class="lp__text">
          <p>Nejčastější chyba je běžet na stěr hned druhé ráno. Je to příliš brzy: infekce potřebuje čas, než je vidět, a negativní výsledek v prvních dnech neznamená nic.</p>
          <p><strong>Za 3–7 dní</strong> po styku má smysl stěr na bakterie: chlamydie, kapavku, mykoplazmu, ureaplazmu, trichomonádu. Pokud už se objevil výtok, řezání nebo bolest, jděte hned a na lhůtu nečekejte — to už není screening, ale léčba.</p>
          <p><strong>Za 4–6 týdnů</strong> krev na HIV, syfilis a hepatitidy B a C. Dřív může vyjít negativní, i když k nákaze došlo, a proto lékař obvykle rozepíše dvě kola: stěr teď, krev později.</p>
          <p>A zvlášť: pokud ke styku došlo v posledních 72 hodinách a riziko HIV je reálné, jde o hodiny — existuje postexpoziční profylaxe a začít se musí okamžitě. Volejte, nečekejte do rána.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="about">
      <div class="container">
        <h2 class="section-title">Jak to u nás funguje</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Nikdo se to nedozví</h3>
            <p>Vyšetření je soukromé a hradí se přímo, pojišťovna v něm nefiguruje a v jejím systému se nic neobjeví. Výsledek dostanete osobně — zaměstnavateli ani praktickému lékaři nejde nic.</p>
          </div>
          <div class="lp__card">
            <h3>Telefon zvedáme i v noci</h3>
            <p>Tahle otázka málokdy vznikne v pracovní době. Volejte kdykoli: řekneme, kdy přijít, jestli je potřeba jet hned, a co dělat do té doby.</p>
          </div>
          <div class="lp__card">
            <h3>Bez hodnocení</h3>
            <p>Lékař se ptá proto, aby věděl, co přesně testovat, ne aby cokoli komentoval. Muži s tím chodí běžně — pro nás je to obyčejné vyšetření.</p>
          </div>
          <div class="lp__card">
            <h3>Léčba rovnou tady</h3>
            <p>Když se něco najde, léčbu nasadíme na místě a neposíláme vás shánět jiného lékaře. Kontrolní vyšetření po léčbě stojí 1 500 Kč.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="what">
      <div class="container">
        <h2 class="section-title">Co se přesně vyšetřuje</h2>
        <div class="lp__text">
          <p><strong>Stěr z močové trubice — 3 500 Kč.</strong> Chlamydie, kapavka, mykoplazma, ureaplazma, trichomonáda a další bakterie. To je základní vyšetření po náhodném styku a obvykle stačí, aby byla věc uzavřená.</p>
          <p><strong>Krev podle potřeby.</strong> HIV, syfilis, hepatitidy B a C — lékař na vyšetření rozhodne, zda jsou ve vašem případě na místě a kdy je odebrat. Laboratorní testy se hradí zvlášť.</p>
          <p><strong>Vyšetření u urologa — 2 500 Kč</strong>, hradí se zvlášť od stěru: konzultace, vyšetření a ultrazvuk močových cest, 45–60 minut. Bez vyšetření se stěr nedělá — lékař musí vidět, co se děje, jinak se může testovat něco jiného, než je potřeba.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="signs">
      <div class="container">
        <h2 class="section-title">Kdy už čekat nelze</h2>
        <div class="lp__text">
          <p>Tyhle příznaky znamenají, že infekce už je a rozvíjí se. Tady nejde o lhůtu testu, ale o to začít léčit:</p>
          <p>• výtok z močové trubice, hlavně ráno;<br>
             • řezání nebo pálení při močení;<br>
             • zarudnutí, vyrážka, vřídky nebo puchýřky na penisu;<br>
             • bolest ve varleti nebo v hrázi;<br>
             • zvětšené uzliny v tříslech;<br>
             • bolest při sexu.</p>
          <p>Pokud zarudnutí je, ale infekce se nenajde, bývá příčina jiná — rozbor všech druhů zánětu máme zvlášť: <a href="../balanitida-praha/">proč žalud červená</a>.</p>
          <p>Neléčená infekce sama neodejde. Chlamydie a kapavka probíhají u mužů často skoro bez příznaků a ozvou se až komplikacemi: zánětem prostaty, zánětem nadvarlete, potížemi s početím. Právě proto se testují i ti, koho nic nebolí.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Za jak dlouho po náhodném styku jít na testy?',
         'Na bakteriální infekce — chlamydie, kapavku, mykoplazmu, ureaplazmu, trichomonádu — má stěr smysl za 3–7 dní. Dřív nemusí ukázat nic, i když k nákaze došlo. Krev na HIV, syfilis a hepatitidy se odebírá za 4–6 týdnů. Pokud už je výtok, řezání nebo bolest, jděte hned. Objednání: +420 733 55 11 33, nonstop.'),
        ('Dozví se někdo, že jsem byl na testech?',
         'Ne. Vyšetření je soukromé a hradí se přímo, pojišťovna v něm nefiguruje a v jejím systému se nic neobjeví. Výsledek dostanete osobně. Zaměstnavateli ani praktickému lékaři nejde nic.'),
        ('Kolik stojí vyšetření na pohlavní nemoci v Praze?',
         'Stěr na pohlavně přenosné nemoci stojí 3 500 Kč. Vyšetření u urologa s konzultací, vyšetřením a ultrazvukem se hradí zvlášť, 2 500 Kč. Bez vyšetření se stěr nedělá: lékař musí vidět, co se děje. Krevní testy podle potřeby se hradí zvlášť.'),
        ('Měl jsem nechráněný styk včera v noci — co teď hned?',
         'Zavolejte: +420 733 55 11 33 je nonstop. Pokud je riziko HIV reálné a neuplynulo víc než 72 hodin, existuje postexpoziční profylaxe a začít se musí okamžitě — tam jde o hodiny, ne o dny. Pokud takové riziko není, lékař řekne, za kolik dní přijít na stěr, aby výsledek něco znamenal.'),
        ('Nic mě nebolí, ale styk byl. Mám jít?',
         'Ano. Chlamydie a kapavka u mužů často probíhají téměř bez příznaků a projeví se až komplikacemi: zánětem prostaty, zánětem nadvarlete, potížemi s početím. Chybějící potíže neznamenají, že infekce není.'),
        ('Musí přijít i partnerka nebo partner?',
         'Na vyšetření ne. Pokud se ale infekce najde, léčit se musí oba současně, jinak si ji předáte znovu. Lékař vysvětlí, co přesně partnerovi říct a jaké testy má podstoupit.'),
    ]

    return {
        'slug': 'vysetreni-pohlavni-nemoci-praha',
        'crumb': 'Vyšetření na pohlavní nemoci',
        'title': 'Vyšetření na pohlavní nemoci Praha — stěr 3 500 Kč, diskrétně | MenCare',
        'social': 'Vyšetření na pohlavní nemoci v Praze — diskrétně',
        'desc': ('Testy po náhodném styku v Praze 5: stěr na chlamydie, kapavku, mykoplazmu, '
                 'ureaplazmu a trichomonádu za 3 500 Kč, vyšetření u urologa 2 500 Kč. '
                 'Bez pojišťovny a bez doporučení, diskrétně. Telefon nonstop: '
                 '+420 733 55 11 33.'),
        'keywords': ('vyšetření na pohlavní nemoci Praha, test na pohlavní choroby Praha, '
                     'stěr na STD Praha, chlamydie test Praha, kapavka vyšetření, '
                     'anonymní testy pohlavní nemoci, STD testy bez pojišťovny, '
                     'venerolog Praha, urolog pohlavní nemoci Praha, MenCare clinic'),
        'h1': 'Vyšetření na pohlavní nemoci v Praze — diskrétně a bez pojišťovny',
        'lead': 'Stěr na infekce 3 500 Kč · Vyšetření u urologa 2 500 Kč · Pojišťovna v tom nefiguruje · Telefon zvedáme i v noci',
        'facts': [
            ('🔒', 'Diskrétně — pojišťovna v tom nefiguruje'),
            ('⏱', 'Stěr za 3–7 dní, krev za 4–6 týdnů'),
            ('📞', 'Telefon nonstop — volejte i v noci'),
            ('💊', 'Když se něco najde, léčíme hned tady'),
        ],
        'body': body,
        'faq_title': 'Na co se ptáte nejdřív',
        'faq': faq,
        'schema': None,
    }


def _ru_erekce():
    body = '''
    <section class="lp" id="why">
      <div class="container">
        <h2 class="section-title">Почему это вопрос не только к постели</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/erekce-plate.webp" alt="Трубопровод, поршневой насос, манометр и аптекарские весы — рисунок в стиле кодексов да Винчи" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Давление, ток и равновесие — гравюра в стиле кодексов да Винчи</figcaption>
        </figure>
        <div class="lp__text">
          <p>Эрекция — это кровоток. Сосуды полового члена узкие, и когда в сосудах тела начинаются проблемы, страдают они первыми: раньше, чем сердечные, раньше, чем сосуды ног.</p>
          <p>Поэтому ухудшение эрекции у мужчины за сорок — это нередко <strong>первый видимый признак, который появляется за несколько лет до сердечно-сосудистых проблем</strong>. Не единственная причина, но достаточно частая, чтобы врач всегда проверял давление, сахар и холестерин.</p>
          <p>Так что приходят не «из-за неловкости». Приходят, потому что организм подал сигнал, и это редкий случай, когда его видно заранее и есть время что-то сделать.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="reasons">
      <div class="container">
        <h2 class="section-title">Из-за чего это бывает</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Сосуды и обмен веществ</h3>
            <p>Высокое давление, диабет, повышенный холестерин, лишний вес, курение. Самая частая группа причин после сорока — и самая поддающаяся лечению.</p>
          </div>
          <div class="lp__card">
            <h3>Гормоны</h3>
            <p>Низкий тестостерон, щитовидная железа, пролактин. Проверяется анализом крови, и если дело в этом, лечение совсем другое, чем при сосудистой причине.</p>
          </div>
          <div class="lp__card">
            <h3>Голова</h3>
            <p>Стресс, усталость, тревога, конфликт в паре. Чаще у молодых. Характерный признак — утренние эрекции сохранены, а в ситуации близости ничего не выходит.</p>
          </div>
          <div class="lp__card">
            <h3>Лекарства</h3>
            <p>Некоторые препараты от давления, антидепрессанты, лекарства для простаты. Иногда достаточно сменить препарат — об этом стоит спросить до того, как начинать лечиться.</p>
          </div>
          <div class="lp__card">
            <h3>Простата</h3>
            <p>Хронический простатит и аденома часто идут вместе с ухудшением эрекции. УЗИ на приёме сразу показывает, есть ли тут связь.</p>
          </div>
          <div class="lp__card">
            <h3>Болезнь Пейрони и местные причины</h3>
            <p>Искривление, рубцовая ткань, короткая уздечка, фимоз. Это видно на осмотре, и решается отдельно от всего остального.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="visit">
      <div class="container">
        <h2 class="section-title">Что делают на приёме</h2>
        <ol class="lp__steps">
          <li><strong>Разговор.</strong> Когда началось, постепенно или резко, бывают ли утренние эрекции, что с давлением и сахаром, какие лекарства принимаете. На русском, 45–60 минут, без спешки. Ответы на эти вопросы сужают круг причин сильнее, чем любой анализ.</li>
          <li><strong>Осмотр.</strong> Врачебный осмотр полового члена и яичек — искривление, рубцы, состояние уздечки и крайней плоти, размер и плотность яичек.</li>
          <li><strong>УЗИ.</strong> Ультразвук мочеполовой системы: простата, мочевой пузырь, почки, по показаниям мошонка. Входит в стоимость приёма.</li>
          <li><strong>Анализы по показаниям.</strong> Тестостерон и другие гормоны, сахар, холестерин. Оплачиваются отдельно. Врач назначает то, что нужно в вашем случае, а не «полный мужской пакет».</li>
          <li><strong>План.</strong> Что это, почему и что с этим делать. Иногда это таблетки, иногда смена лекарства от давления, иногда гормональная терапия, иногда работа с весом и сахаром. Нередко несколько вещей сразу.</li>
        </ol>
      </div>
    </section>

    <section class="lp lp--tint">
      <div class="container">
        <h2 class="section-title">Чего мы не делаем</h2>
        <div class="lp__text">
          <p>Не выписываем рецепт по телефону человеку, которого ни разу не видели. Таблетки этой группы влияют на давление и несовместимы с нитратами — назначать их вслепую опасно, а не «быстро».</p>
          <p>Не продаём «курсы» и не назначаем процедуры пачками. Если причина в давлении и сахаре, честный ответ — заняться давлением и сахаром, а не купить десять сеансов.</p>
          <p>И не делаем вид, что всё решает одна таблетка. Она хорошо помогает многим — и при этом не лечит причину. Разбираться с причиной выгоднее: она же отвечает за то, что будет с сердцем через десять лет.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Сколько стоит приём по поводу эрекции в Праге?',
         'Приём уролога MUDr. Kiryl Kuzmitski — 2 500 Kč: консультация, врачебный осмотр и УЗИ мочеполовой системы, 45–60 минут, на русском языке. Контрольный приём — 1 500 Kč. Анализы крови на гормоны оплачиваются отдельно и назначаются по показаниям. Хотите, чтобы принял заведующий амбулатории MUDr. Jiří Kočárek Ph.D., — доплата 1 000 Kč.'),
        ('Мне 30, а проблемы уже есть. Это нормально?',
         'Это бывает чаще, чем принято думать, и в молодом возрасте причина обычно другая, чем после сорока: стресс, усталость, тревога, конфликт в паре, иногда гормоны. Характерный признак психогенной причины — утренние эрекции сохранены. Разбираться всё равно стоит, потому что лечение в этих случаях совершенно разное.'),
        ('Можно просто выписать рецепт без приёма?',
         'Нет. Препараты этой группы влияют на давление и несовместимы с нитратами, которые принимают при болезнях сердца, поэтому назначать их человеку, которого врач ни разу не видел, опасно. После очного осмотра телефонная консультация с назначением и рецептом возможна — 1 000 Kč.'),
        ('Правда ли, что это связано с сердцем?',
         'Эрекция зависит от кровотока, а сосуды полового члена уже сердечных. Поэтому ухудшение эрекции у мужчины за сорок нередко оказывается первым заметным признаком сосудистых проблем — за несколько лет до того, как они проявятся иначе. Это не обязательная связь, но достаточно частая, чтобы врач проверил давление, сахар и холестерин.'),
        ('Что взять с собой на приём?',
         'Список лекарств, которые принимаете постоянно, — часть из них сама по себе влияет на эрекцию, и иногда достаточно сменить препарат. Если есть свежие анализы, возьмите. И приходите с полным мочевым пузырём: без этого УЗИ придётся переносить.'),
        ('Нужно ли приходить с партнёршей?',
         'Не обязательно, но если причина психогенная, разговор вдвоём часто продвигает дело быстрее. Решаете вы — на приёме никто не настаивает.'),
    ]

    return {
        'slug': 'erekciya-praha',
        'crumb': 'Проблемы с эрекцией',
        'title': 'Лечение эректильной дисфункции в Праге — уролог на русском, 2 500 Kč | MenCare',
        'social': 'Проблемы с эрекцией — уролог в Праге на русском',
        'desc': ('Проблемы с эрекцией и потенцией в Праге: приём уролога на русском 2 500 Kč — '
                 'консультация, осмотр и УЗИ, 45–60 минут. Ищем причину, а не выписываем '
                 'таблетку: сосуды, гормоны, лекарства, простата. 📞 +420 733 55 11 33 '
                 'круглосуточно.'),
        'keywords': ('эректильная дисфункция Прага, лечение эрекции Прага, проблемы с потенцией Прага, '
                     'уролог эрекция Прага на русском, андролог Прага, тестостерон Прага, '
                     'слабая эрекция что делать, мужское здоровье Прага, MenCare clinic'),
        'h1': 'Проблемы с эрекцией — разбираемся с причиной',
        'lead': 'Приём на русском 2 500 Kč · Консультация, осмотр и УЗИ за 45–60 минут · Ищем причину, а не выписываем таблетку',
        'facts': [
            ('🫀', 'Эрекция — это сосуды, а значит и сердце'),
            ('🔬', 'Осмотр и УЗИ входят в приём'),
            ('⚕️', 'Гормоны проверяем по показаниям'),
            ('🗣', 'Разговор на русском, без переводчика'),
        ],
        'body': body,
        'faq_title': 'Вопросы, которые задают на приёме',
        'faq': faq,
        'schema': None,
    }


def _cs_erekce():
    body = '''
    <section class="lp" id="why">
      <div class="container">
        <h2 class="section-title">Proč to není jen otázka ložnice</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/erekce-plate.webp" alt="Potrubí, pístové čerpadlo, manometr a lékárnické váhy — kresba ve stylu da Vinciho kodexů" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Tlak, proudění a rovnováha — kresba ve stylu da Vinciho kodexů</figcaption>
        </figure>
        <div class="lp__text">
          <p>Erekce je průtok krve. Cévy penisu jsou úzké, a když se v cévách těla začne něco kazit, odnesou to jako první — dřív než cévy srdeční, dřív než cévy na nohou.</p>
          <p>Zhoršení erekce u muže po čtyřicítce proto bývá <strong>prvním viditelným signálem, který se objeví roky před srdečně-cévními potížemi</strong>. Není to jediná možná příčina, ale je dost častá na to, aby lékař vždy prověřil tlak, cukr a cholesterol.</p>
          <p>Nechodí se tedy „kvůli ostychu". Chodí se proto, že tělo dalo signál — a tohle je vzácný případ, kdy je vidět včas a je čas s tím něco udělat.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="reasons">
      <div class="container">
        <h2 class="section-title">Čím to bývá</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Cévy a metabolismus</h3>
            <p>Vysoký tlak, cukrovka, zvýšený cholesterol, nadváha, kouření. Po čtyřicítce nejčastější skupina příčin — a zároveň ta nejlépe ovlivnitelná.</p>
          </div>
          <div class="lp__card">
            <h3>Hormony</h3>
            <p>Nízký testosteron, štítná žláza, prolaktin. Zjistí se z krve, a pokud je příčina tady, léčba vypadá úplně jinak než u cévní příčiny.</p>
          </div>
          <div class="lp__card">
            <h3>Hlava</h3>
            <p>Stres, únava, úzkost, napětí ve vztahu. Častější u mladších. Typické znamení: ranní erekce jsou zachované, ale v situaci intimity to nejde.</p>
          </div>
          <div class="lp__card">
            <h3>Léky</h3>
            <p>Některé léky na tlak, antidepresiva, léky na prostatu. Někdy stačí preparát vyměnit — má smysl se na to zeptat dřív, než se začne cokoli léčit.</p>
          </div>
          <div class="lp__card">
            <h3>Prostata</h3>
            <p>Chronický zánět prostaty a adenom jdou často ruku v ruce se zhoršenou erekcí. Ultrazvuk při vyšetření hned ukáže, jestli tu souvislost je.</p>
          </div>
          <div class="lp__card">
            <h3>Peyronieova nemoc a místní příčiny</h3>
            <p>Zakřivení, jizevnatá tkáň, krátká uzdička, fimóza. To je vidět při vyšetření a řeší se zvlášť od všeho ostatního.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="visit">
      <div class="container">
        <h2 class="section-title">Co se na vyšetření děje</h2>
        <ol class="lp__steps">
          <li><strong>Rozhovor.</strong> Kdy to začalo, postupně nebo náhle, jsou ranní erekce, jak jste na tom s tlakem a cukrem, jaké berete léky. V klidu, 45–60 minut. Odpovědi na tyhle otázky zúží okruh příčin spolehlivěji než jakýkoli odběr.</li>
          <li><strong>Vyšetření.</strong> Fyzikální vyšetření penisu a varlat — zakřivení, jizvy, stav uzdičky a předkožky, velikost a konzistence varlat.</li>
          <li><strong>Ultrazvuk.</strong> Ultrazvuk močových cest: prostata, měchýř, ledviny, podle potřeby šourek. Je součástí ceny vyšetření.</li>
          <li><strong>Odběry podle potřeby.</strong> Testosteron a další hormony, cukr, cholesterol. Hradí se zvlášť. Lékař indikuje to, co dává smysl ve vašem případě, ne „kompletní mužský balíček".</li>
          <li><strong>Plán.</strong> Co to je, proč a co s tím. Někdy léky, někdy výměna preparátu na tlak, někdy hormonální léčba, někdy práce s váhou a cukrem. Nezřídka několik věcí najednou.</li>
        </ol>
      </div>
    </section>

    <section class="lp lp--tint">
      <div class="container">
        <h2 class="section-title">Co neděláme</h2>
        <div class="lp__text">
          <p>Nepředepisujeme recept po telefonu někomu, koho jsme nikdy neviděli. Léky této skupiny ovlivňují tlak a nesnášejí se s nitráty — předepsat je naslepo je nebezpečné, ne „rychlé".</p>
          <p>Neprodáváme „kúry" a neindikujeme zákroky po balíčcích. Je-li příčina v tlaku a cukru, poctivá odpověď je zabývat se tlakem a cukrem, ne koupit si deset sezení.</p>
          <p>A netváříme se, že všechno vyřeší jedna tableta. Mnoha mužům dobře pomáhá — ale příčinu neléčí. Zabývat se příčinou se vyplatí víc: je to totiž tatáž příčina, která rozhodne, co bude se srdcem za deset let.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Kolik stojí vyšetření kvůli erekci v Praze?',
         'Vyšetření u urologa stojí 2 500 Kč: konzultace, vyšetření a ultrazvuk močových cest, 45–60 minut. Kontrolní vyšetření 1 500 Kč. Odběry na hormony se hradí zvlášť a indikují se podle potřeby. Pokud vás má vyšetřit primář ambulance MUDr. Jiří Kočárek Ph.D., připočítává se příplatek 1 000 Kč.'),
        ('Je mi třicet a problém už mám. Je to normální?',
         'Je to častější, než se myslí, a v mladším věku bývá příčina jiná než po čtyřicítce: stres, únava, úzkost, napětí ve vztahu, občas hormony. Typickým znamením psychogenní příčiny jsou zachované ranní erekce. Prověřit to stojí za to, protože léčba se v těchto případech zásadně liší.'),
        ('Můžete jen předepsat recept bez vyšetření?',
         'Ne. Léky této skupiny ovlivňují krevní tlak a nesnášejí se s nitráty, které se užívají při srdečních onemocněních, takže předepsat je někomu, koho lékař nikdy neviděl, je nebezpečné. Po osobním vyšetření je telefonická konzultace s nasazením léčby a receptem možná — 1 000 Kč.'),
        ('Je pravda, že to souvisí se srdcem?',
         'Erekce závisí na průtoku krve a cévy penisu jsou užší než srdeční. Zhoršení erekce u muže po čtyřicítce se proto nezřídka ukáže jako první patrný signál cévních potíží — roky předtím, než se projeví jinak. Není to nutná souvislost, ale je dost častá na to, aby lékař prověřil tlak, cukr a cholesterol.'),
        ('Co si vzít s sebou?',
         'Seznam léků, které berete trvale — část z nich sama o sobě erekci ovlivňuje a někdy stačí preparát vyměnit. Máte-li čerstvé odběry, vezměte je. A přijďte s plným močovým měchýřem, jinak se ultrazvuk musí přeložit.'),
        ('Má přijít i partnerka?',
         'Není to nutné, ale pokud je příčina psychogenní, rozhovor ve dvou věc často posune rychleji. Rozhodnutí je na vás — nikdo na tom při vyšetření netrvá.'),
    ]

    return {
        'slug': 'poruchy-erekce-praha',
        'crumb': 'Poruchy erekce',
        'title': 'Poruchy erekce Praha — urolog, vyšetření 2 500 Kč včetně ultrazvuku | MenCare',
        'social': 'Poruchy erekce — urolog v Praze',
        'desc': ('Erektilní dysfunkce v Praze 5: vyšetření u urologa 2 500 Kč — konzultace, '
                 'vyšetření a ultrazvuk, 45–60 minut. Hledáme příčinu, nepředepisujeme jen '
                 'tabletu: cévy, hormony, léky, prostata. Bez doporučení. '
                 '📞 +420 733 55 11 33 nonstop.'),
        'keywords': ('poruchy erekce Praha, erektilní dysfunkce Praha, léčba erekce, '
                     'urolog erekce Praha, androlog Praha, testosteron vyšetření Praha, '
                     'slabá erekce příčiny, mužské zdraví Praha, soukromý urolog Praha, '
                     'MenCare clinic'),
        'h1': 'Poruchy erekce — hledáme příčinu, ne jen recept',
        'lead': 'Vyšetření 2 500 Kč včetně ultrazvuku · 45–60 minut · Cévy, hormony, léky, prostata — všechno se prověří',
        'facts': [
            ('🫀', 'Erekce je o cévách, a tedy i o srdci'),
            ('🔬', 'Vyšetření i ultrazvuk jsou v ceně'),
            ('⚕️', 'Hormony prověříme podle potřeby'),
            ('🚫', 'Bez doporučení a bez čekací listiny'),
        ],
        'body': body,
        'faq_title': 'Na co se ptáte při vyšetření',
        'faq': faq,
        'schema': None,
    }



def _ru_frenulo():
    body = '''
    <section class="lp" id="what">
      <div class="container">
        <h2 class="section-title">Что такое короткая уздечка и почему она рвётся</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/frenulo-plate.webp" alt="Хирургическая игла, нить и анатомический набросок — рисунок в стиле кодексов да Винчи" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Поперечный разрез и продольный шов — гравюра в стиле кодексов да Винчи</figcaption>
        </figure>
        <div class="lp__text">
          <p>Уздечка — складка кожи на нижней стороне головки. Если она короче, чем нужно, при эрекции она натягивается: головка тянется вниз, появляется боль, а при резком движении уздечка надрывается. Кровь останавливается быстро, но на месте надрыва остаётся рубец, и рубцовая ткань короче и жёстче прежней. Поэтому второй надрыв происходит легче первого, третий — легче второго.</p>
          <p>Это не редкость и не повод стесняться: короткая уздечка — обычная анатомическая особенность, с которой мужчина живёт, пока она не начинает мешать. Чаще всего к врачу приходят после второго или третьего эпизода, когда становится ясно, что само это не пройдёт.</p>
          <p>Отдельно: страх повторного надрыва работает не хуже самого надрыва. Мужчина начинает беречься, сдерживается, и из механической проблемы вырастает проблема с эрекцией. Это одна из частых причин, по которым операцию лучше не откладывать на годы.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="when">
      <div class="container">
        <h2 class="section-title">Когда это к нам</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Уздечка уже рвалась</h3>
            <p>Один раз — повод прийти, два и больше — повод оперировать. Каждый надрыв оставляет рубец и укорачивает уздечку ещё сильнее.</p>
          </div>
          <div class="lp__card">
            <h3>Больно при эрекции</h3>
            <p>Натяжение, тянущая боль, головка загибается вниз. Если это происходит постоянно, дело в длине уздечки, а не в технике.</p>
          </div>
          <div class="lp__card">
            <h3>Кровь после секса</h3>
            <p>Небольшое кровотечение с характерным местом — почти всегда уздечка. Заживёт, но рубцом, и в следующий раз порвётся быстрее.</p>
          </div>
          <div class="lp__card">
            <h3>Страх мешает</h3>
            <p>Когда начинаешь думать о том, как бы не порвать, вместо самого секса. Это обратимо, и починить лучше механику, чем голову.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="how">
      <div class="container">
        <h2 class="section-title">Как проходит операция</h2>
        <div class="lp__text">
          <p><strong>Сначала осмотр.</strong> Уролог смотрит, в чём именно дело: короткая уздечка и суженная крайняя плоть — это разные вещи и разные операции. Если проблема в крайней плоти, френулопластика не поможет и нужно обрезание. Это решается на приёме, а не по телефону.</p>
          <p><strong>Сама операция — амбулаторная, под местной анестезией.</strong> Укол обезболивающего, уздечку рассекают поперёк и зашивают вдоль — за счёт этого она становится длиннее. Занимает около получаса, в больницу ложиться не нужно, домой вы уходите своими ногами в тот же день.</p>
          <p><strong>Операционный день — раз в месяц.</strong> Мы делаем френулопластику в MenCare на Smíchově, собирая операции в один день, поэтому записываться стоит заранее. <strong>Стоимость — 17 000 Kč.</strong> Приём уролога, на котором принимают решение, оплачивается отдельно — 2 500 Kč.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="after">
      <div class="container">
        <h2 class="section-title">После</h2>
        <div class="lp__text">
          <p>Первые дни — отёк и неприятные ощущения, это нормально. Швы рассасывающиеся, снимать их не нужно. Работать можно почти сразу, если работа не физическая.</p>
          <p><strong>Воздержание — около месяца.</strong> Это главное условие: шов должен окрепнуть. Все осложнения, которые мы видим, связаны почти исключительно с тем, что мужчина не дотерпел.</p>
          <p>Чувствительность не теряется — в отличие от обрезания, головка остаётся прикрытой, и ничего, кроме натяжения, не меняется. Контрольный осмотр после заживления входит в стоимость.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Чем френулопластика отличается от обрезания?',
         'Это операции на разных местах и при разных проблемах. Френулопластика удлиняет уздечку — складку на нижней стороне головки; крайняя плоть остаётся на месте, вид члена не меняется. Обрезание убирает саму крайнюю плоть и делается, когда сужена она (фимоз). Какая операция нужна, уролог решает на осмотре: по описанию по телефону это не определяется.'),
        ('Сколько стоит френулопластика в Праге?',
         'Операция — 17 000 Kč, под местной анестезией, амбулаторно, без госпитализации. Приём уролога, на котором ставят показания, оплачивается отдельно — 2 500 Kč. Контрольный осмотр после заживления входит в стоимость операции.'),
        ('Это больно?',
         'Операция идёт под местной анестезией: чувствуется только укол обезболивающего, дальше — нет. После, когда анестезия отходит, несколько дней бывает дискомфорт и отёк, обычного обезболивающего достаточно.'),
        ('Сколько нельзя заниматься сексом после операции?',
         'Около месяца. Это не перестраховка: шов на уздечке должен окрепнуть, а нагрузка на него приходится именно при эрекции. Практически все осложнения, которые мы видим, — у тех, кто не дотерпел этот срок.'),
        ('Потеряется ли чувствительность?',
         'Нет. Уздечку удлиняют, а не убирают, крайняя плоть остаётся на месте, головка по-прежнему прикрыта. После заживления исчезает натяжение — и обычно это воспринимается как улучшение, а не как потеря.'),
        ('Нужно ли ложиться в больницу?',
         'Нет. Френулопластику мы делаем амбулаторно в MenCare на Smíchově: вы приходите, вас оперируют под местной анестезией и в тот же день вы уходите домой. Операционный день — раз в месяц, поэтому записываться нужно заранее: +420 733 55 11 33.'),
    ]

    return {
        'slug': 'frenuloplastika-praha',
        'crumb': 'Френулопластика',
        'title': 'Френулопластика в Праге — короткая уздечка, 17 000 Kč | MenCare',
        'social': 'Френулопластика в Праге — 17 000 Kč, амбулаторно',
        'desc': ('Операция при короткой уздечке в Праге: амбулаторно, под местной анестезией, '
                 '17 000 Kč. Если уздечка рвётся или болит при эрекции. Приём уролога на '
                 'русском 2 500 Kč. Запись: +420 733 55 11 33.'),
        'keywords': ('френулопластика Прага, короткая уздечка операция, порвалась уздечка, '
                     'пластика уздечки Прага, уздечка полового члена операция, уролог Прага '
                     'на русском, операция уздечки цена Прага, MenCare clinic'),
        'h1': 'Френулопластика в Праге — когда уздечка короткая и рвётся',
        'lead': 'Операция 17 000 Kč · Амбулаторно, под местной анестезией · Без госпитализации · Приём уролога на русском 2 500 Kč',
        'facts': [
            ('✂️', 'Амбулаторно — домой в тот же день'),
            ('💉', 'Местная анестезия, около 30 минут'),
            ('🗣', 'Приём и операция на русском'),
            ('📞', 'Телефон круглосуточно'),
        ],
        'body': body,
        'faq_title': 'Что спрашивают перед операцией',
        'faq': faq,
        'schema': None,
    }


def _cs_frenulo():
    body = '''
    <section class="lp" id="what">
      <div class="container">
        <h2 class="section-title">Krátká uzdička a proč se trhá</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/frenulo-plate.webp" alt="Chirurgická jehla, nit a anatomická skica — kresba ve stylu kodexů da Vinciho" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Příčný řez a podélný steh — rytina ve stylu kodexů da Vinciho</figcaption>
        </figure>
        <div class="lp__text">
          <p>Uzdička je kožní řasa na spodní straně žaludu. Když je kratší, než by měla být, při erekci se napíná: žalud se stahuje dolů, objeví se bolest a při prudším pohybu uzdička nadtrhne. Krvácení rychle ustane, ale v místě trhliny zůstane jizva — a jizevnatá tkáň je kratší a tužší než ta původní. Proto k druhému natržení dojde snáz než k prvnímu a ke třetímu snáz než k druhému.</p>
          <p>Není to nic vzácného ani ostudného: krátká uzdička je běžná anatomická odchylka, se kterou muž žije, dokud mu nezačne překážet. Většina pacientů přichází po druhé nebo třetí příhodě, když je jasné, že samo to nepřejde.</p>
          <p>A ještě něco: strach z dalšího natržení dokáže napáchat stejnou škodu jako natržení samo. Muž se začne hlídat, drží se zpátky — a z mechanického problému vyroste problém s erekcí. To je jeden z důvodů, proč zákrok nemá smysl odkládat roky.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="when">
      <div class="container">
        <h2 class="section-title">Kdy k nám</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Uzdička se už trhala</h3>
            <p>Jednou — důvod přijít, dvakrát a víc — důvod operovat. Každé natržení zanechá jizvu a uzdičku ještě zkrátí.</p>
          </div>
          <div class="lp__card">
            <h3>Bolest při erekci</h3>
            <p>Napětí, tahavá bolest, žalud se ohýbá dolů. Pokud se to děje pokaždé, jde o délku uzdičky, ne o techniku.</p>
          </div>
          <div class="lp__card">
            <h3>Krvácení po sexu</h3>
            <p>Drobné krvácení vždy na stejném místě je téměř jistě uzdička. Zahojí se, ale jizvou — a příště se natrhne rychleji.</p>
          </div>
          <div class="lp__card">
            <h3>Strach překáží</h3>
            <p>Když místo sexu přemýšlíte, abyste to zase neroztrhli. Je to vratné a jednodušší je spravit mechaniku než hlavu.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="how">
      <div class="container">
        <h2 class="section-title">Jak zákrok probíhá</h2>
        <div class="lp__text">
          <p><strong>Nejdřív vyšetření.</strong> Urolog zjistí, o co přesně jde: krátká uzdička a zúžená předkožka jsou dvě různé věci a dva různé zákroky. Pokud je problém v předkožce, frenuloplastika nepomůže a je potřeba obřízka. Rozhoduje se to při vyšetření, ne po telefonu.</p>
          <p><strong>Samotný zákrok je ambulantní, v místním znecitlivění.</strong> Injekce anestetika, uzdička se příčně protne a podélně sešije — tím se prodlouží. Trvá asi půl hodiny, do nemocnice se nelehá, domů odcházíte po svých týž den.</p>
          <p><strong>Operační den je jednou měsíčně.</strong> Frenuloplastiku děláme v MenCare na Smíchově a zákroky soustřeďujeme do jednoho dne, proto se objednávejte s předstihem. <strong>Cena je 17 000 Kč.</strong> Vyšetření urologem, při kterém se o zákroku rozhoduje, se hradí zvlášť — 2 500 Kč.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="after">
      <div class="container">
        <h2 class="section-title">Po zákroku</h2>
        <div class="lp__text">
          <p>První dny otok a nepříjemné pocity — to je normální. Stehy jsou vstřebatelné, nevytahují se. Do práce lze prakticky hned, pokud není fyzická.</p>
          <p><strong>Pohlavní klid asi měsíc.</strong> To je hlavní podmínka: steh musí zesílit. Všechny komplikace, které vídáme, souvisejí téměř výhradně s tím, že to pacient nevydržel.</p>
          <p>Citlivost se neztrácí — na rozdíl od obřízky zůstává žalud krytý a kromě napětí se nemění nic. Kontrolní vyšetření po zhojení je v ceně.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Jaký je rozdíl mezi frenuloplastikou a obřízkou?',
         'Jsou to zákroky na jiném místě a na jiný problém. Frenuloplastika prodlužuje uzdičku — řasu na spodní straně žaludu; předkožka zůstává, vzhled penisu se nemění. Obřízka odstraňuje samotnou předkožku a dělá se, když je zúžená ona (fimóza). Který zákrok je potřeba, rozhodne urolog při vyšetření — podle popisu po telefonu to určit nelze.'),
        ('Kolik stojí frenuloplastika v Praze?',
         'Zákrok stojí 17 000 Kč, v místním znecitlivění, ambulantně, bez hospitalizace. Vyšetření urologem, při kterém se stanoví indikace, se hradí zvlášť — 2 500 Kč. Kontrolní vyšetření po zhojení je v ceně zákroku.'),
        ('Bolí to?',
         'Zákrok probíhá v místním znecitlivění: cítit je jen vpich anestetika, dál ne. Potom, když znecitlivění odezní, bývá několik dní diskomfort a otok — běžné analgetikum stačí.'),
        ('Jak dlouho nesmím mít sex?',
         'Asi měsíc. Není to přehnaná opatrnost: steh na uzdičce musí zesílit a zátěž na něj přichází právě při erekci. Prakticky všechny komplikace, které vídáme, jsou u těch, kdo tuto dobu nevydrželi.'),
        ('Ztratím citlivost?',
         'Ne. Uzdička se prodlužuje, neodstraňuje, předkožka zůstává a žalud je dál krytý. Po zhojení zmizí napětí — a to se obvykle vnímá jako zlepšení, ne jako ztráta.'),
        ('Musím do nemocnice?',
         'Ne. Frenuloplastiku děláme ambulantně v MenCare na Smíchově: přijdete, zákrok proběhne v místním znecitlivění a týž den odcházíte domů. Operační den je jednou měsíčně, proto se objednávejte s předstihem: +420 733 55 11 33.'),
    ]

    return {
        'slug': 'frenuloplastika-praha',
        'crumb': 'Frenuloplastika',
        'title': 'Frenuloplastika Praha — krátká uzdička, 17 000 Kč | MenCare',
        'social': 'Frenuloplastika v Praze — 17 000 Kč, ambulantně',
        'desc': ('Zákrok při krátké uzdičce v Praze: ambulantně, v místním znecitlivění, '
                 '17 000 Kč. Když se uzdička trhá nebo bolí při erekci. Vyšetření urologem '
                 '2 500 Kč. Objednání: +420 733 55 11 33.'),
        'keywords': ('frenuloplastika Praha, krátká uzdička, natržená uzdička, plastika uzdičky, '
                     'uzdička penisu zákrok, frenulum breve Praha, urolog Praha, '
                     'frenuloplastika cena, MenCare clinic'),
        'h1': 'Frenuloplastika v Praze — když je uzdička krátká a trhá se',
        'lead': 'Zákrok 17 000 Kč · Ambulantně, v místním znecitlivění · Bez hospitalizace · Vyšetření urologem 2 500 Kč',
        'facts': [
            ('✂️', 'Ambulantně — domů týž den'),
            ('💉', 'Místní znecitlivění, asi 30 minut'),
            ('🏥', 'Zákrok přímo v MenCare na Smíchově'),
            ('📞', 'Telefon nepřetržitě'),
        ],
        'body': body,
        'faq_title': 'Na co se pacienti ptají nejčastěji',
        'faq': faq,
        'schema': None,
    }


def _ru_obrizka():
    body = '''
    <section class="lp" id="when">
      <div class="container">
        <h2 class="section-title">Когда обрезание действительно нужно</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/obrizka-plate.webp" alt="Хирургические инструменты и анатомический набросок с зеркальными пометками — рисунок в стиле кодексов да Винчи" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Инструмент, мерная шкала и восковая печать — гравюра в стиле кодексов да Винчи</figcaption>
        </figure>
        <div class="lp__text">
          <p>Медицинское показание одно и понятное: <strong>фимоз</strong> — крайняя плоть сужена настолько, что головка не открывается или открывается с болью и надрывами. Это не вопрос вкуса и не косметика: суженная крайняя плоть мешает гигиене, под ней держится воспаление, секс становится болезненным.</p>
          <p>Отдельная ситуация — <strong>парафимоз</strong>: головка открылась, а узкое кольцо крайней плоти зажало её и обратно не пускает. Отёк нарастает, и это уже неотложное состояние. Не ждите утра — звоните сразу, телефон отвечает ночью.</p>
          <p>К обрезанию приводят и <a href="../balanit-praha/">повторяющиеся воспаления головки и крайней плоти</a>, и рубцовые изменения после них: каждое воспаление оставляет рубец, рубец сужает кольцо ещё сильнее, и круг замыкается.</p>
          <p>А вот короткая уздечка — это не про обрезание. Там нужна френулопластика, другая операция и в полтора раза дешевле. Поэтому первым идёт осмотр: по описанию в мессенджере эти две вещи не различаются.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="how">
      <div class="container">
        <h2 class="section-title">Как это проходит</h2>
        <div class="lp__text">
          <p><strong>Осмотр у уролога.</strong> Врач смотрит, действительно ли дело в крайней плоти, насколько выражено сужение и нет ли воспаления прямо сейчас — на воспалённых тканях не оперируют, сначала снимают воспаление. Приём — 2 500 Kč.</p>
          <p><strong>Операция — в больнице.</strong> В отличие от френулопластики, обрезание мы не делаем амбулаторно в клинике: нужен операционный зал. <strong>Стоимость — 25 000 Kč</strong>, в неё входит организация операции и ведение пациента до и после.</p>
          <p><strong>Заживление — около месяца.</strong> Первые дни отёк, дальше — постепенно. Швы рассасывающиеся. Воздержание на месяц обязательно, и это не формальность: шов проходит по месту, которое при эрекции натягивается сильнее всего.</p>
        </div>
      </div>
    </section>

    <section class="lp" id="truth">
      <div class="container">
        <h2 class="section-title">Что честно сказать заранее</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Вид изменится</h3>
            <p>Головка остаётся открытой постоянно. Это необратимо, и об этом нужно думать до операции, а не после.</p>
          </div>
          <div class="lp__card">
            <h3>Ощущения меняются</h3>
            <p>Постоянно открытая головка со временем становится менее чувствительной. Кому-то это мешает, кому-то наоборот помогает при преждевременной эякуляции.</p>
          </div>
          <div class="lp__card">
            <h3>Это не лечит всё</h3>
            <p>Обрезание решает проблему крайней плоти. Эрекцию, преждевременную эякуляцию или инфекции оно само по себе не лечит.</p>
          </div>
          <div class="lp__card">
            <h3>Иногда можно иначе</h3>
            <p>При мягком фимозе без рубцов иногда помогают мази и растяжение. Врач обязан сказать об этом, прежде чем предлагать операцию.</p>
          </div>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Сколько стоит обрезание в Праге?',
         'Операция — 25 000 Kč. Она делается в больнице, в стоимость входит организация операции и ведение пациента до и после неё. Приём уролога, на котором ставят показания, оплачивается отдельно — 2 500 Kč.'),
        ('Чем обрезание отличается от френулопластики?',
         'Обрезание убирает крайнюю плоть и делается при фимозе — когда она сужена. Френулопластика удлиняет уздечку, крайняя плоть при этом остаётся на месте, и стоит она 17 000 Kč. Это разные проблемы: какая из них у вас, уролог определяет на осмотре.'),
        ('Делают ли обрезание не по медицинским показаниям?',
         'Решение в любом случае принимается на приёме. Врач обязан сначала сказать, есть ли медицинская необходимость и существуют ли менее радикальные варианты — при мягком фимозе без рубцов иногда достаточно мази и растяжения. Операция необратима, поэтому разговор начинается с показаний, а не с даты.'),
        ('Сколько длится восстановление?',
         'Отёк и дискомфорт — первые дни, полное заживление — около месяца. Швы рассасывающиеся, снимать их не нужно. Воздержание на месяц обязательно: шов проходит там, где при эрекции натяжение самое сильное.'),
        ('Головку зажало и она не задвигается обратно — что делать?',
         'Это парафимоз, и это неотложная ситуация: отёк нарастает со временем, и чем дольше ждать, тем хуже. Звоните сразу — +420 733 55 11 33, телефон работает круглосуточно, в том числе ночью.'),
        ('Изменится ли чувствительность?',
         'Да, со временем. Постоянно открытая головка грубеет и становится менее чувствительной. Это стоит учитывать заранее: для части мужчин это минус, а для тех, у кого есть преждевременная эякуляция, иногда плюс.'),
    ]

    return {
        'slug': 'obrezanie-praha',
        'crumb': 'Обрезание',
        'title': 'Обрезание в Праге при фимозе — 25 000 Kč, на русском | MenCare',
        'social': 'Обрезание в Праге — 25 000 Kč, при фимозе',
        'desc': ('Обрезание (циркумцизия) в Праге при фимозе — 25 000 Kč, операция в больнице, '
                 'ведение до и после. Приём уролога на русском 2 500 Kč. При парафимозе '
                 'звоните сразу: +420 733 55 11 33, круглосуточно.'),
        'keywords': ('обрезание Прага, циркумцизия Прага, фимоз операция Прага, парафимоз, '
                     'обрезание цена Прага, уролог Прага на русском, крайняя плоть операция, '
                     'обрезание по медицинским показаниям, MenCare clinic'),
        'h1': 'Обрезание в Праге — когда дело в фимозе',
        'lead': 'Операция 25 000 Kč · В больнице, ведение до и после · Приём уролога на русском 2 500 Kč · При парафимозе звоните немедленно',
        'facts': [
            ('🏥', 'Операция в больнице, не амбулаторно'),
            ('🚨', 'Парафимоз — звоните сразу, не ждите утра'),
            ('🗣', 'Приём и ведение на русском'),
            ('📞', 'Телефон круглосуточно'),
        ],
        'body': body,
        'faq_title': 'Что спрашивают про обрезание',
        'faq': faq,
        'schema': None,
    }


def _cs_obrizka():
    body = '''
    <section class="lp" id="when">
      <div class="container">
        <h2 class="section-title">Kdy je obřízka skutečně na místě</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/obrizka-plate.webp" alt="Chirurgické nástroje a anatomická skica se zrcadlovými poznámkami — kresba ve stylu kodexů da Vinciho" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Nástroj, měřítko a vosková pečeť — rytina ve stylu kodexů da Vinciho</figcaption>
        </figure>
        <div class="lp__text">
          <p>Lékařská indikace je jedna a srozumitelná: <strong>fimóza</strong> — předkožka je zúžená natolik, že se žalud neobnaží vůbec, nebo jen s bolestí a drobnými trhlinkami. Nejde o vkus ani o kosmetiku: zúžená předkožka brání hygieně, drží se pod ní zánět a sex začne bolet.</p>
          <p>Samostatná situace je <strong>parafimóza</strong>: žalud se obnažil a úzký prstenec předkožky ho sevřel a nepustí zpět. Otok narůstá a je to akutní stav. Nečekejte do rána — volejte hned, telefon bereme i v noci.</p>
          <p>K obřízce vedou také <a href="../balanitida-praha/">opakované záněty žaludu a předkožky</a> a jizevnaté změny po nich: každý zánět zanechá jizvu, jizva prstenec ještě zúží a kruh se uzavírá.</p>
          <p>Krátká uzdička ale obřízka není. Na tu je frenuloplastika — jiný zákrok a o třetinu levnější. Proto je první vyšetření: podle popisu ve zprávě se tyhle dvě věci rozlišit nedají.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="how">
      <div class="container">
        <h2 class="section-title">Jak to probíhá</h2>
        <div class="lp__text">
          <p><strong>Vyšetření urologem.</strong> Lékař posoudí, zda je problém opravdu v předkožce, jak výrazné je zúžení a zda právě neprobíhá zánět — na zanícené tkáni se neoperuje, nejdřív se zánět zklidní. Vyšetření stojí 2 500 Kč.</p>
          <p><strong>Zákrok se provádí v nemocnici.</strong> Na rozdíl od frenuloplastiky obřízku neděláme ambulantně v ordinaci: je potřeba operační sál. <strong>Cena je 25 000 Kč</strong> a zahrnuje zprostředkování zákroku a péči o pacienta před ním i po něm.</p>
          <p><strong>Hojení trvá asi měsíc.</strong> První dny otok, dál postupně. Stehy jsou vstřebatelné. Měsíc pohlavního klidu je povinný a není to formalita: steh vede místem, které se při erekci napíná nejvíc.</p>
        </div>
      </div>
    </section>

    <section class="lp" id="truth">
      <div class="container">
        <h2 class="section-title">Co je férové říct předem</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Vzhled se změní</h3>
            <p>Žalud zůstane trvale obnažený. Je to nevratné a přemýšlet o tom je potřeba před zákrokem, ne po něm.</p>
          </div>
          <div class="lp__card">
            <h3>Vjemy se změní</h3>
            <p>Trvale obnažený žalud časem zhrubne a je méně citlivý. Někomu to vadí, jinému naopak pomáhá při předčasné ejakulaci.</p>
          </div>
          <div class="lp__card">
            <h3>Neléčí všechno</h3>
            <p>Obřízka řeší problém předkožky. Erekci, předčasnou ejakulaci ani infekce sama o sobě neléčí.</p>
          </div>
          <div class="lp__card">
            <h3>Někdy to jde jinak</h3>
            <p>U mírné fimózy bez jizev občas pomohou masti a rozvolňování. Lékař to má říct dřív, než navrhne operaci.</p>
          </div>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Kolik stojí obřízka v Praze?',
         'Zákrok stojí 25 000 Kč. Provádí se v nemocnici a cena zahrnuje zprostředkování zákroku a péči o pacienta před ním i po něm. Vyšetření urologem, při kterém se stanoví indikace, se hradí zvlášť — 2 500 Kč.'),
        ('Jaký je rozdíl mezi obřízkou a frenuloplastikou?',
         'Obřízka odstraňuje předkožku a dělá se při fimóze — když je zúžená. Frenuloplastika prodlužuje uzdičku, předkožka přitom zůstává, a stojí 17 000 Kč. Jsou to dva různé problémy: který z nich máte, určí urolog při vyšetření.'),
        ('Provádíte obřízku i bez lékařské indikace?',
         'O zákroku se tak jako tak rozhoduje při vyšetření. Lékař má nejdřív říct, zda je lékařský důvod a zda neexistuje méně radikální cesta — u mírné fimózy bez jizev někdy stačí mast a rozvolňování. Zákrok je nevratný, proto rozhovor začíná indikací, ne termínem.'),
        ('Jak dlouho trvá rekonvalescence?',
         'Otok a diskomfort první dny, úplné zhojení asi měsíc. Stehy jsou vstřebatelné, nevytahují se. Měsíc pohlavního klidu je povinný: steh vede tam, kde je při erekci napětí největší.'),
        ('Žalud se sevřel a nejde vrátit zpět — co dělat?',
         'To je parafimóza a je to akutní stav: otok s časem narůstá a čím déle se čeká, tím hůř. Volejte hned — +420 733 55 11 33, telefon funguje nepřetržitě, i v noci.'),
        ('Změní se citlivost?',
         'Ano, postupně. Trvale obnažený žalud zhrubne a je méně citlivý. Počítejte s tím dopředu: pro část mužů je to mínus, pro ty s předčasnou ejakulací občas plus.'),
    ]

    return {
        'slug': 'obrizka-fimoza-praha',
        'crumb': 'Obřízka',
        'title': 'Obřízka Praha při fimóze — 25 000 Kč | MenCare clinic',
        'social': 'Obřízka v Praze — 25 000 Kč, při fimóze',
        'desc': ('Obřízka (cirkumcize) v Praze při fimóze — 25 000 Kč, zákrok v nemocnici, '
                 'péče před i po. Vyšetření urologem 2 500 Kč. Při parafimóze volejte ihned: '
                 '+420 733 55 11 33, nepřetržitě.'),
        'keywords': ('obřízka Praha, cirkumcize Praha, fimóza operace, parafimóza, '
                     'obřízka cena Praha, urolog Praha, zúžená předkožka, '
                     'obřízka dospělých Praha, MenCare clinic'),
        'h1': 'Obřízka v Praze — když je problém ve fimóze',
        'lead': 'Zákrok 25 000 Kč · V nemocnici, péče před i po · Vyšetření urologem 2 500 Kč · Při parafimóze volejte ihned',
        'facts': [
            ('🏥', 'Zákrok na sále, ne ambulantně'),
            ('🚨', 'Parafimóza — volejte hned, nečekejte do rána'),
            ('🩺', 'Péče před zákrokem i po něm'),
            ('📞', 'Telefon nepřetržitě'),
        ],
        'body': body,
        'faq_title': 'Na co se pacienti ptají',
        'faq': faq,
        'schema': None,
    }



def _ru_varikokela():
    body = '''
    <section class="lp" id="what">
      <div class="container">
        <h2 class="section-title">Что такое варикоцеле и почему это не косметика</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/varikokela-plate.webp" alt="Схема ветвящихся сосудов и клапанов с мерной шкалой — рисунок в стиле кодексов да Винчи" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Ветвление сосудов и устройство клапана — гравюра в стиле кодексов да Винчи</figcaption>
        </figure>
        <div class="lp__text">
          <p>Варикоцеле — расширение вен внутри мошонки, по сути варикоз, только в другом месте. Клапаны в вене перестают держать, кровь застаивается, вены раздуваются. Почти всегда слева: там вена впадает под прямым углом и давление в ней выше.</p>
          <p>Главное, что стоит понимать: дело не во внешнем виде и не в «тяжести к вечеру». Застоявшаяся кровь греет яичко, а сперматогенезу нужна температура чуть ниже температуры тела. <strong>Варикоцеле — самая частая устранимая причина мужского бесплодия.</strong> Именно поэтому его ищут у мужчин, которые долго не могут зачать ребёнка, даже когда ничего не болит.</p>
          <p>Находят его либо на осмотре — вены прощупываются, особенно стоя и при натуживании, — либо на УЗИ с допплером, которое показывает обратный ток крови. И то и другое делается на обычном приёме, отдельно никуда ехать не нужно.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="when">
      <div class="container">
        <h2 class="section-title">Когда оперировать, а когда наблюдать</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Не получается зачать</h3>
            <p>Главное показание. Если в спермограмме есть отклонения и найдено варикоцеле, операция часто улучшает показатели — но не мгновенно, а за несколько месяцев.</p>
          </div>
          <div class="lp__card">
            <h3>Болит и тянет</h3>
            <p>Тупая боль, тяжесть к вечеру, хуже после нагрузки и в жару. Если это мешает жить, одного этого достаточно для операции.</p>
          </div>
          <div class="lp__card">
            <h3>Яичко уменьшается</h3>
            <p>Разница в размере между яичками — тревожный признак, особенно у подростков и молодых мужчин. Тут тянуть не стоит.</p>
          </div>
          <div class="lp__card">
            <h3>Нашли случайно</h3>
            <p>Небольшое варикоцеле без боли, с нормальной спермограммой и без планов на детей — повод наблюдать, а не оперировать. Врач обязан это сказать.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="how">
      <div class="container">
        <h2 class="section-title">Как проходит операция</h2>
        <div class="lp__text">
          <p><strong>Сначала — приём и обследование.</strong> Осмотр, УЗИ с допплером, и, если вопрос в зачатии, спермограмма. Приём уролога — 2 500 Kč. Решение об операции принимают, когда картина ясна, а не по одной жалобе.</p>
          <p><strong>Операция — с госпитализацией.</strong> Расширенные вены перевязывают, и кровь уходит по здоровым путям. Оперирует <a href="../kocarek/">MUDr. Jiří Kočárek Ph.D.</a>, заведующий урологическим отделением Областной больницы в Кладно. <strong>Стоимость — 27 000 Kč.</strong></p>
          <p><strong>Организацию берём на себя.</strong> Искать больницу, договариваться и объясняться по-чешски вам не придётся: запись, подготовка, госпитализация и наблюдение после — всё ведём мы, на вашем языке.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="after">
      <div class="container">
        <h2 class="section-title">Чего ждать после</h2>
        <div class="lp__text">
          <p>К обычной жизни возвращаются за несколько дней, к спорту и тяжёлому — через несколько недель, точный срок скажет оперировавший врач. Отёк и синяк в первые дни — нормально.</p>
          <p><strong>Про спермограмму честно: улучшение приходит не сразу.</strong> Сперматозоиду нужно около трёх месяцев, чтобы созреть, поэтому контрольную спермограмму имеет смысл сдавать через три–шесть месяцев после операции, а не через две недели. И улучшение бывает не у всех — операция убирает одну причину, а их может быть несколько.</p>
          <p>Боль, если она была, обычно уходит. Вены могут остаться слегка заметными — это не значит, что операция не удалась: убирают не вид, а застой.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Сколько стоит операция при варикоцеле в Праге?',
         'Операция — 27 000 Kč, с госпитализацией. Оперирует заведующий урологическим отделением MUDr. Jiří Kočárek Ph.D. Приём уролога с осмотром и УЗИ, на котором ставят показания, оплачивается отдельно — 2 500 Kč.'),
        ('Варикоцеле обязательно оперировать?',
         'Нет. Небольшое варикоцеле без боли, с нормальной спермограммой и без планов на детей обычно просто наблюдают. Оперировать имеет смысл, когда есть боль, когда уменьшается яичко или когда не получается зачать ребёнка и спермограмма плохая. Решение принимают после осмотра и УЗИ.'),
        ('Правда ли, что варикоцеле мешает зачатию?',
         'Да, это самая частая устранимая причина мужского бесплодия. Застоявшаяся кровь нагревает яичко, а созреванию сперматозоидов нужна температура ниже температуры тела. Поэтому при длительных неудачах с зачатием уролог проверяет вены даже тогда, когда мужчину ничего не беспокоит.'),
        ('Когда после операции улучшится спермограмма?',
         'Не раньше чем через три месяца: столько зреет сперматозоид. Контрольную спермограмму обычно сдают через три–шесть месяцев. Улучшение наступает не у всех — операция убирает одну причину, а причин может быть несколько.'),
        ('Нужно ли ложиться в больницу?',
         'Да, операция при варикоцеле делается с госпитализацией, в отличие от, например, френулопластики. Всю организацию — запись, подготовку, саму госпитализацию и наблюдение после — берём на себя, искать больницу самостоятельно не придётся.'),
        ('На каком языке будет проходить лечение?',
         'Приём, подготовку и наблюдение ведём на русском. В больнице, если нужно, помогаем с переводом. Телефон +420 733 55 11 33 работает круглосуточно, позвонить можно и до записи.'),
    ]

    return {
        'slug': 'varikotsele-praha',
        'crumb': 'Варикоцеле',
        'title': 'Операция при варикоцеле в Праге — 27 000 Kč, на русском | MenCare',
        'social': 'Варикоцеле в Праге — операция 27 000 Kč',
        'desc': ('Операция при варикоцеле в Праге — 27 000 Kč с госпитализацией, оперирует '
                 'заведующий отделением MUDr. Jiří Kočárek. Приём с УЗИ на русском 2 500 Kč. '
                 'Частая устранимая причина мужского бесплодия. +420 733 55 11 33.'),
        'keywords': ('варикоцеле Прага, операция варикоцеле Прага, варикоцеле цена, '
                     'варикоцеле и бесплодие, расширение вен мошонки, уролог Прага на русском, '
                     'мужское бесплодие Прага, УЗИ мошонки Прага, MenCare clinic'),
        'h1': 'Операция при варикоцеле в Праге',
        'lead': 'Операция 27 000 Kč · С госпитализацией · Оперирует заведующий отделением MUDr. Jiří Kočárek · Приём с УЗИ на русском 2 500 Kč',
        'facts': [
            ('🩺', 'Оперирует заведующий отделением'),
            ('👶', 'Устранимая причина мужского бесплодия'),
            ('📋', 'Организацию и больницу берём на себя'),
            ('🗣', 'Ведение на русском, с переводом в больнице'),
        ],
        'body': body,
        'faq_title': 'Что спрашивают про варикоцеле',
        'faq': faq,
        'schema': None,
    }


def _cs_varikokela():
    body = '''
    <section class="lp" id="what">
      <div class="container">
        <h2 class="section-title">Co je varikokéla a proč nejde o kosmetiku</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/varikokela-plate.webp" alt="Schéma větvících se cév a chlopní s měřítkem — kresba ve stylu kodexů da Vinciho" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Větvení cév a stavba chlopně — rytina ve stylu kodexů da Vinciho</figcaption>
        </figure>
        <div class="lp__text">
          <p>Varikokéla je rozšíření žil uvnitř šourku — v podstatě křečové žíly, jen na jiném místě. Chlopně v žíle přestanou držet, krev se městná a žíly se rozšíří. Téměř vždy vlevo: tam žíla ústí v pravém úhlu a tlak v ní je vyšší.</p>
          <p>Podstatné je tohle: nejde o vzhled ani o „tíhu k večeru“. Městnající krev varle ohřívá, a tvorba spermií potřebuje teplotu o něco nižší, než je teplota těla. <strong>Varikokéla je nejčastější odstranitelná příčina mužské neplodnosti.</strong> Proto se po ní pátrá u mužů, kterým se dlouho nedaří počít dítě, i když je nic nebolí.</p>
          <p>Zjistí se buď při vyšetření — žíly jsou hmatné, zvlášť vestoje a při zatlačení — nebo na ultrazvuku s dopplerem, který ukáže zpětný tok krve. Obojí se dělá při běžném vyšetření, nikam se kvůli tomu jezdit nemusí.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="when">
      <div class="container">
        <h2 class="section-title">Kdy operovat a kdy jen sledovat</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Nedaří se počít</h3>
            <p>Hlavní indikace. Pokud má spermiogram odchylky a nález svědčí pro varikokélu, zákrok často parametry zlepší — ne hned, ale během několika měsíců.</p>
          </div>
          <div class="lp__card">
            <h3>Bolest a tíha</h3>
            <p>Tupá bolest, tíha k večeru, horší po zátěži a v horku. Pokud to omezuje běžný život, stačí to samo o sobě jako důvod k operaci.</p>
          </div>
          <div class="lp__card">
            <h3>Varle se zmenšuje</h3>
            <p>Rozdíl ve velikosti varlat je varovný nález, zvlášť u dospívajících a mladých mužů. Tady se s rozhodnutím nečeká.</p>
          </div>
          <div class="lp__card">
            <h3>Náhodný nález</h3>
            <p>Malá varikokéla bez bolesti, s normálním spermiogramem a bez plánu na děti je důvod sledovat, ne operovat. To má lékař říct.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="how">
      <div class="container">
        <h2 class="section-title">Jak zákrok probíhá</h2>
        <div class="lp__text">
          <p><strong>Nejdřív vyšetření.</strong> Pohmat, ultrazvuk s dopplerem a — jde-li o plodnost — spermiogram. Vyšetření urologem stojí 2 500 Kč. O operaci se rozhoduje, až je obraz jasný, ne podle jedné stížnosti.</p>
          <p><strong>Operace je s hospitalizací.</strong> Rozšířené žíly se podvážou a krev odtéká zdravými cestami. Operuje <a href="../kocarek/">MUDr. Jiří Kočárek Ph.D.</a>, primář urologického oddělení Oblastní nemocnice Kladno. <strong>Cena je 27 000 Kč.</strong></p>
          <p><strong>Organizaci bereme na sebe.</strong> Shánět nemocnici a domlouvat termíny nebudete: objednání, příprava, hospitalizace i sledování po zákroku vedeme my.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="after">
      <div class="container">
        <h2 class="section-title">Co čekat potom</h2>
        <div class="lp__text">
          <p>K běžnému životu se vrací během několika dní, ke sportu a těžké práci po několika týdnech — přesnou dobu určí operatér. Otok a modřina v prvních dnech jsou normální.</p>
          <p><strong>Ke spermiogramu férově: zlepšení nepřijde hned.</strong> Spermie zraje asi tři měsíce, kontrolní spermiogram má proto smysl za tři až šest měsíců po operaci, ne za dva týdny. A nezlepší se to u každého — zákrok odstraní jednu příčinu a příčin může být víc.</p>
          <p>Bolest, pokud byla, obvykle ustoupí. Žíly mohou zůstat mírně patrné — to neznamená, že zákrok nevyšel: neodstraňuje se vzhled, ale městnání.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Kolik stojí operace varikokély v Praze?',
         'Zákrok stojí 27 000 Kč a je s hospitalizací. Operuje primář urologického oddělení MUDr. Jiří Kočárek Ph.D. Vyšetření urologem s ultrazvukem, při kterém se stanoví indikace, se hradí zvlášť — 2 500 Kč.'),
        ('Musí se varikokéla vždycky operovat?',
         'Ne. Malá varikokéla bez bolesti, s normálním spermiogramem a bez plánu na děti se obvykle jen sleduje. Operovat má smysl při bolesti, při zmenšování varlete nebo když se nedaří počít dítě a spermiogram je zhoršený. Rozhoduje se po vyšetření a ultrazvuku.'),
        ('Je pravda, že varikokéla brání početí?',
         'Ano, je to nejčastější odstranitelná příčina mužské neplodnosti. Městnající krev ohřívá varle, a zrání spermií potřebuje teplotu nižší, než je tělesná. Proto urolog žíly kontroluje i u mužů, kteří žádné potíže nemají, když se dlouho nedaří počít.'),
        ('Kdy se po operaci zlepší spermiogram?',
         'Ne dřív než za tři měsíce — tak dlouho zraje spermie. Kontrolní spermiogram se obvykle dělá za tři až šest měsíců. Zlepšení nenastane u každého: zákrok odstraní jednu příčinu, příčin ale může být víc.'),
        ('Musím do nemocnice?',
         'Ano, operace varikokély se provádí s hospitalizací, na rozdíl třeba od frenuloplastiky. Celou organizaci — objednání, přípravu, hospitalizaci i sledování po zákroku — zajišťujeme my, nemocnici si shánět nemusíte.'),
        ('Kdo bude operovat?',
         'MUDr. Jiří Kočárek Ph.D., primář urologického oddělení Oblastní nemocnice Kladno, který u nás zároveň ordinuje. Objednat se lze na +420 733 55 11 33, telefon bereme nepřetržitě.'),
    ]

    return {
        'slug': 'operace-varikokely-praha',
        'crumb': 'Varikokéla',
        'title': 'Operace varikokély Praha — 27 000 Kč, operuje primář | MenCare',
        'social': 'Varikokéla v Praze — operace 27 000 Kč',
        'desc': ('Operace varikokély v Praze — 27 000 Kč s hospitalizací, operuje primář '
                 'MUDr. Jiří Kočárek. Vyšetření s ultrazvukem 2 500 Kč. Nejčastější '
                 'odstranitelná příčina mužské neplodnosti. +420 733 55 11 33.'),
        'keywords': ('varikokéla Praha, operace varikokély, varikokéla cena, '
                     'varikokéla a neplodnost, rozšířené žíly v šourku, urolog Praha, '
                     'mužská neplodnost Praha, ultrazvuk šourku, MenCare clinic'),
        'h1': 'Operace varikokély v Praze',
        'lead': 'Zákrok 27 000 Kč · S hospitalizací · Operuje primář MUDr. Jiří Kočárek · Vyšetření s ultrazvukem 2 500 Kč',
        'facts': [
            ('🩺', 'Operuje primář oddělení'),
            ('👶', 'Odstranitelná příčina mužské neplodnosti'),
            ('📋', 'Organizaci i nemocnici zajistíme'),
            ('📞', 'Telefon nepřetržitě'),
        ],
        'body': body,
        'faq_title': 'Na co se pacienti ptají',
        'faq': faq,
        'schema': None,
    }


def _ru_robot():
    body = '''
    <section class="lp" id="what">
      <div class="container">
        <h2 class="section-title">Что такое роботическая операция на самом деле</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/versius-plate.webp" alt="Механические сочленения манипулятора в разрезе — рисунок в стиле кодексов да Винчи" width="1200" height="900" loading="lazy" decoding="async">
          <figcaption>Устройство манипулятора — гравюра в стиле кодексов да Винчи</figcaption>
        </figure>
        <div class="lp__text">
          <p>Робот не оперирует сам. Оперирует хирург — он сидит за консолью в нескольких метрах от стола и управляет манипуляторами, которые повторяют движения его рук. Робот убирает дрожь, уменьшает движение в несколько раз и поворачивает инструмент так, как человеческое запястье внутри живота повернуться не может. Камера даёт объёмную картинку с большим увеличением.</p>
          <p>Что это даёт пациенту: инструменты входят через несколько проколов вместо разреза. Меньше кровопотеря, меньше боль, короче госпитализация, быстрее возвращение к обычной жизни и маленькие шрамы вместо одного большого.</p>
          <p>В урологии это особенно важно там, где работать приходится в тесноте и рядом с нервами — прежде всего при операциях на простате, а также на почке и мочевом пузыре. Именно от точности в этих миллиметрах зависит, сохранится ли удержание мочи и эрекция.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="who">
      <div class="container">
        <h2 class="section-title">Кто оперирует и где</h2>
        <div class="lp__text">
          <p><a href="../kocarek/">MUDr. Jiří Kočárek Ph.D., MBA</a> — один из пионеров роботической хирургии в Чехии, заведующий урологическим отделением Областной больницы в Кладно. Он оперирует на системе <strong>Versius</strong> и обучает хирургов работе на ней.</p>
          <p>Операции проходят в Кладно, где он заведует отделением, а также в партнёрских урологиях по Чехии — в зависимости от того, что именно нужно. Приём и подготовка — у нас в Праге на Smíchově.</p>
          <p>Скажем прямо: робот стоит не у нас в амбулатории, и мы этого не скрываем. Наша часть — довести вас до нужного хирурга и нужной операционной и остаться рядом до и после.</p>
        </div>
      </div>
    </section>

    <section class="lp" id="how">
      <div class="container">
        <h2 class="section-title">Что входит в 38 000 Kč</h2>
        <div class="lp__text">
          <p><strong>Организация операции и ведение заведующим отделением — 38 000 Kč.</strong> Это не цена самой операции в больнице, а цена того, что всё организовано и что вас ведёт конкретный врач, а не очередь.</p>
          <p>Сюда входит: разбор вашего случая и решение, нужна ли вообще роботическая операция; подготовка и дообследование; запись и согласование с больницей; передача под ведение заведующего отделением; <strong>наблюдение после операции</strong> — то, где обычно и теряются пациенты, попавшие в систему самостоятельно.</p>
          <p>Приём уролога, на котором всё начинается, — 2 500 Kč. Если нужен именно приём заведующего, к нему добавляется 1 000 Kč, включая переводчика.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="honest">
      <div class="container">
        <h2 class="section-title">Чего робот не делает</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Не нужен всем</h3>
            <p>Множество урологических операций прекрасно делаются обычным способом. Если роботическая не нужна, врач так и скажет.</p>
          </div>
          <div class="lp__card">
            <h3>Не заменяет хирурга</h3>
            <p>Результат зависит от того, кто сидит за консолью. Робот — инструмент, а не гарантия.</p>
          </div>
          <div class="lp__card">
            <h3>Не отменяет рисков</h3>
            <p>Операция остаётся операцией. Роботическая техника уменьшает травму доступа, но не делает вмешательство безрисковым.</p>
          </div>
          <div class="lp__card">
            <h3>Не решается по телефону</h3>
            <p>Нужна ли она вам — видно по обследованию. Поэтому начинается всё с приёма, а не с записи на операцию.</p>
          </div>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Что входит в стоимость 38 000 Kč?',
         'Организация операции и ведение заведующим урологическим отделением, включая наблюдение после операции: разбор случая, подготовка и дообследование, согласование с больницей, передача под его ведение и сопровождение после вмешательства. Приём уролога оплачивается отдельно — 2 500 Kč, приём заведующего — плюс 1 000 Kč, включая переводчика.'),
        ('Робот оперирует сам?',
         'Нет. Оперирует хирург: он сидит за консолью и управляет манипуляторами, которые в уменьшенном масштабе повторяют движения его рук. Робот убирает дрожь и позволяет повернуть инструмент так, как запястье внутри живота повернуться не может. Результат по-прежнему зависит от хирурга.'),
        ('Чем роботическая операция лучше обычной?',
         'Инструменты входят через несколько проколов вместо разреза: меньше кровопотеря, меньше боль, короче госпитализация и быстрее возвращение к обычной жизни. В урологии это особенно важно при операциях на простате, где от точности зависит удержание мочи и сохранение эрекции.'),
        ('Где проходит операция?',
         'В Областной больнице в Кладно, где MUDr. Jiří Kočárek Ph.D. заведует урологическим отделением и оперирует на системе Versius, либо в партнёрских урологиях по Чехии — в зависимости от того, что именно требуется. Приём и подготовка проходят у нас в Праге на Smíchově.'),
        ('Мне точно нужна роботическая операция?',
         'Возможно, нет. Многие урологические вмешательства прекрасно выполняются обычным способом, и врач скажет об этом прямо. Нужна ли роботическая операция, видно по обследованию, а не по описанию жалоб — поэтому всё начинается с приёма.'),
        ('Нужно ли самому искать больницу и договариваться по-чешски?',
         'Нет, в этом и смысл услуги. Запись, согласование, госпитализацию и наблюдение после операции ведём мы, на вашем языке. Телефон +420 733 55 11 33 работает круглосуточно.'),
    ]

    return {
        'slug': 'robot-hirurgiya-praha',
        'crumb': 'Роботические операции',
        'title': 'Роботические операции в Праге — Versius, MUDr. Kočárek | MenCare',
        'social': 'Роботическая урология в Праге — система Versius',
        'desc': ('Роботические урологические операции на системе Versius: оперирует '
                 'MUDr. Jiří Kočárek Ph.D., пионер роботической хирургии в Чехии. '
                 'Организация и ведение — 38 000 Kč. Приём на русском 2 500 Kč. '
                 '+420 733 55 11 33.'),
        'keywords': ('роботическая операция Прага, робот Versius Чехия, роботическая '
                     'простатэктомия Прага, Kočárek уролог, малоинвазивная урология Прага, '
                     'операция простаты Прага, уролог Прага на русском, MenCare clinic'),
        'h1': 'Роботические операции в урологии — система Versius',
        'lead': 'Организация и ведение заведующим отделением 38 000 Kč · Оперирует MUDr. Jiří Kočárek Ph.D. · Приём на русском 2 500 Kč',
        'facts': [
            ('🤖', 'Система Versius, операции в Кладно'),
            ('🏅', 'Пионер роботической хирургии в Чехии'),
            ('🩹', 'Проколы вместо разреза, быстрее восстановление'),
            ('📋', 'Наблюдение после операции входит'),
        ],
        'body': body,
        'faq_title': 'Что спрашивают про робота',
        'faq': faq,
        'schema': None,
    }


def _cs_robot():
    body = '''
    <section class="lp" id="what">
      <div class="container">
        <h2 class="section-title">Co robotická operace ve skutečnosti je</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/versius-plate.webp" alt="Mechanické klouby manipulátoru v řezu — kresba ve stylu kodexů da Vinciho" width="1200" height="900" loading="lazy" decoding="async">
          <figcaption>Stavba manipulátoru — rytina ve stylu kodexů da Vinciho</figcaption>
        </figure>
        <div class="lp__text">
          <p>Robot neoperuje sám. Operuje chirurg — sedí u konzole pár metrů od stolu a ovládá manipulátory, které opakují pohyby jeho rukou. Robot odstraní třes, pohyb zmenší v daném poměru a otočí nástrojem tak, jak se lidské zápěstí uvnitř břicha otočit nedokáže. Kamera dává prostorový obraz ve velkém zvětšení.</p>
          <p>Co z toho má pacient: nástroje vstupují několika vpichy místo řezu. Menší krevní ztráta, menší bolest, kratší hospitalizace, rychlejší návrat k běžnému životu a drobné jizvy místo jedné velké.</p>
          <p>V urologii to platí hlavně tam, kde se pracuje v těsném prostoru a blízko nervů — především při operacích prostaty, dále na ledvině a močovém měchýři. Právě na přesnosti v těchto milimetrech závisí, zda zůstane zachováno udržení moči a erekce.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="who">
      <div class="container">
        <h2 class="section-title">Kdo operuje a kde</h2>
        <div class="lp__text">
          <p><a href="../kocarek/">MUDr. Jiří Kočárek Ph.D., MBA</a> patří k průkopníkům robotické chirurgie v Česku a je primářem urologického oddělení Oblastní nemocnice Kladno. Operuje na systému <strong>Versius</strong> a práci na něm učí další chirurgy.</p>
          <p>Zákroky probíhají v Kladně, kde vede oddělení, případně na partnerských urologických pracovištích v Česku — podle toho, co je potřeba. Vyšetření a příprava jsou u nás v Praze na Smíchově.</p>
          <p>Řekněme to rovnou: robot nestojí v naší ambulanci a netajíme to. Naše část je dovést vás ke správnému chirurgovi a na správný sál a zůstat u toho před zákrokem i po něm.</p>
        </div>
      </div>
    </section>

    <section class="lp" id="how">
      <div class="container">
        <h2 class="section-title">Co je v ceně 38 000 Kč</h2>
        <div class="lp__text">
          <p><strong>Zprostředkování zdravotních služeb a převzetí do péče pana primáře — 38 000 Kč.</strong> Není to cena samotné operace v nemocnici, ale cena za to, že je všechno zařízené a že vás vede konkrétní lékař, ne pořadník.</p>
          <p>Patří sem: posouzení vašeho případu a rozhodnutí, zda je robotický zákrok vůbec na místě; příprava a došetření; objednání a domluva s nemocnicí; převzetí do péče primáře; <strong>následná péče po operačním výkonu</strong> — tedy ta část, kde se pacienti, kteří si to zařizovali sami, obvykle ztrácejí.</p>
          <p>Vyšetření urologem, kterým vše začíná, stojí 2 500 Kč. Je-li potřeba vyšetření přímo primářem, připočítává se 1 000 Kč.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="honest">
      <div class="container">
        <h2 class="section-title">Co robot nedělá</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Není pro každého</h3>
            <p>Řada urologických operací se bez problémů dělá klasicky. Pokud robotický zákrok potřeba není, lékař to řekne.</p>
          </div>
          <div class="lp__card">
            <h3>Nenahradí chirurga</h3>
            <p>Výsledek stojí na tom, kdo sedí u konzole. Robot je nástroj, ne záruka.</p>
          </div>
          <div class="lp__card">
            <h3>Neruší rizika</h3>
            <p>Operace zůstává operací. Robotická technika zmenší poranění přístupem, bezrizikový zákrok z ní nedělá.</p>
          </div>
          <div class="lp__card">
            <h3>Nerozhodne se po telefonu</h3>
            <p>Zda ji potřebujete, ukáže vyšetření. Proto se začíná vyšetřením, ne objednáním na sál.</p>
          </div>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Co je v ceně 38 000 Kč?',
         'Zprostředkování zdravotních služeb a převzetí do péče primáře urologického oddělení včetně následné péče po operačním výkonu: posouzení případu, příprava a došetření, domluva s nemocnicí, převzetí do péče a sledování po zákroku. Vyšetření urologem se hradí zvlášť — 2 500 Kč, vyšetření primářem je o 1 000 Kč víc.'),
        ('Operuje robot sám?',
         'Ne. Operuje chirurg: sedí u konzole a ovládá manipulátory, které ve zmenšeném měřítku opakují pohyby jeho rukou. Robot odstraní třes a umožní otočit nástrojem tak, jak se zápěstí uvnitř břicha otočit nedokáže. Výsledek pořád závisí na chirurgovi.'),
        ('Čím je robotická operace lepší než klasická?',
         'Nástroje vstupují několika vpichy místo řezu: menší krevní ztráta, menší bolest, kratší hospitalizace a rychlejší návrat k běžnému životu. V urologii to platí hlavně u operací prostaty, kde na přesnosti závisí udržení moči i zachování erekce.'),
        ('Kde zákrok probíhá?',
         'V Oblastní nemocnici Kladno, kde MUDr. Jiří Kočárek Ph.D. vede urologické oddělení a operuje na systému Versius, případně na partnerských urologických pracovištích v Česku — podle toho, co je potřeba. Vyšetření a příprava probíhají u nás v Praze na Smíchově.'),
        ('Potřebuji opravdu robotickou operaci?',
         'Možná ne. Řada urologických zákroků se dobře provádí klasicky a lékař to řekne na rovinu. Zda je robotický výkon na místě, ukáže vyšetření, ne popis potíží — proto se začíná vyšetřením.'),
        ('Musím si nemocnici shánět sám?',
         'Ne, v tom ta služba spočívá. Objednání, domluvu, hospitalizaci i následnou péči vedeme my. Telefon +420 733 55 11 33 funguje nepřetržitě.'),
    ]

    return {
        'slug': 'roboticke-operace-praha',
        'crumb': 'Robotické operace',
        'title': 'Robotické operace Praha — Versius, MUDr. Kočárek | MenCare',
        'social': 'Robotická urologie v Praze — systém Versius',
        'desc': ('Robotické urologické operace na systému Versius: operuje MUDr. Jiří '
                 'Kočárek Ph.D., průkopník robotické chirurgie v Česku. Zprostředkování '
                 'a převzetí do péče 38 000 Kč. Vyšetření urologem 2 500 Kč. '
                 '+420 733 55 11 33.'),
        'keywords': ('robotická operace Praha, robot Versius Česko, robotická prostatektomie, '
                     'Kočárek urolog, miniinvazivní urologie Praha, operace prostaty Praha, '
                     'urolog Praha, MenCare clinic'),
        'h1': 'Robotické operace v urologii — systém Versius',
        'lead': 'Zprostředkování a převzetí do péče primáře 38 000 Kč · Operuje MUDr. Jiří Kočárek Ph.D. · Vyšetření urologem 2 500 Kč',
        'facts': [
            ('🤖', 'Systém Versius, zákroky v Kladně'),
            ('🏅', 'Průkopník robotické chirurgie v Česku'),
            ('🩹', 'Vpichy místo řezu, rychlejší zotavení'),
            ('📋', 'Následná péče po výkonu je součástí'),
        ],
        'body': body,
        'faq_title': 'Na co se pacienti ptají',
        'faq': faq,
        'schema': None,
    }



def _ru_balanit():
    body = '''
    <section class="lp" id="what">
      <div class="container">
        <h2 class="section-title">Почему краснеет именно там</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/balanit-plate.webp" alt="Микроскоп, предметное стекло и четыре поля зрения с разными возбудителями — рисунок в стиле кодексов да Винчи" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Под микроскопом видно, кто именно виноват — гравюра в стиле кодексов да Винчи</figcaption>
        </figure>
        <div class="lp__text">
          <p>Воспаление головки называют <strong>баланитом</strong>, воспаление крайней плоти — <strong>поститом</strong>. На практике они почти всегда идут вместе, потому что соприкасаются, и врач пишет <strong>баланопостит</strong>.</p>
          <p>Место выбрано не случайно. Под крайней плотью тепло, влажно и темно — лучшей среды для бактерий и грибка не придумаешь. Туда же попадают остатки мочи, смегма, мыло, стиральный порошок с белья, смазка и латекс. Если крайняя плоть к тому же узкая и головка открывается плохо, всё это не вымывается, а копится.</p>
          <p>Поэтому покраснение почти никогда не бывает «просто раздражением, которое пройдёт». Оно бывает шести–семи разных природ, и лечатся они по-разному: то, что помогает при грибке, бесполезно при бактериях и прямо вредно при некоторых хронических формах. Отсюда и главное правило: сначала выяснить, кто виноват, потом мазать.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="types">
      <div class="container">
        <h2 class="section-title">Какие баланиты бывают</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Ирритационный</h3>
            <p>Самый частый и самый безобидный. Реакция на мыло, гель, порошок, латекс, смазку, трение или на застой под крайней плотью. Ровное покраснение, зуд, жжение — без налёта, гноя и запаха. Проходит, когда убирают причину.</p>
          </div>
          <div class="lp__card">
            <h3>Кандидозный (грибковый)</h3>
            <p>Candida. Ярко-красные пятна, белый творожистый налёт, мелкие точечные высыпания, зуд. Часто — после курса антибиотиков, при диабете или от партнёрши с молочницей. Важный сигнал: повторяющийся кандидозный баланит нередко оказывается первым проявлением сахарного диабета.</p>
          </div>
          <div class="lp__card">
            <h3>Бактериальный</h3>
            <p>Стрептококки, стафилококк, анаэробы. Отёк, боль, гнойное отделяемое, резкий запах, иногда температура. Анаэробная форма почти всегда у мужчин с узкой крайней плотью. Нужен посев: антибиотик наугад тут подводит.</p>
          </div>
          <div class="lp__card">
            <h3>На фоне ЗППП</h3>
            <p>Хламидии, гонорея, трихомонада, микоплазма, герпес, сифилис, ВПЧ — каждая даёт свою картину. Лечить при этом нужно не головку, а инфекцию, и обязательно вместе с партнёром. Отсюда мазок на ЗППП при любом нетипичном покраснении.</p>
          </div>
          <div class="lp__card">
            <h3>Циркинарный</h3>
            <p>Кольцевидные белесоватые очаги с чёткой границей. Часто часть реактивного артрита после кишечной или хламидийной инфекции — то есть к урологу приходит кожа, а болезнь системная. Лечат первопричину.</p>
          </div>
          <div class="lp__card">
            <h3>Баланит Зоона</h3>
            <p>Хронический, у немолодых необрезанных мужчин. Блестящие рыжевато-красные пятна, которые упорно не отвечают на обычное лечение, месяцами и годами. Обрезание убирает его радикально — это как раз тот случай.</p>
          </div>
          <div class="lp__card">
            <h3>Склерозирующий лихен</h3>
            <p>Самый серьёзный. Белые плотные рубцовые участки, крайняя плоть и отверстие уретры сужаются, появляются трещины. Сам не проходит, прогрессирует и относится к предраковым состояниям. Требует лечения и наблюдения, а при рубцевании — обрезания.</p>
          </div>
          <div class="lp__card">
            <h3>То, что только выглядит баланитом</h3>
            <p>Стойкое бархатистое красное пятно, которое не меняется больше месяца-полутора, может оказаться предраковым изменением. Именно поэтому «ещё помажу, вдруг пройдёт» — плохая стратегия: тут нужна биопсия, а не крем.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="tests">
      <div class="container">
        <h2 class="section-title">Что сдают, чтобы понять причину</h2>
        <div class="lp__text">
          <p><strong>Осмотр уролога — 2 500 Kč.</strong> Половину вопросов закрывает он: врач смотрит характер покраснения, налёт, границы очага и отдельно — открывается ли головка свободно. Многое видно сразу, и часть пациентов уходит с ответом уже после осмотра.</p>
          <p><strong>Мазок с головки и из препуциального мешка.</strong> Микроскопия плюс посев на бактерии и грибы с определением чувствительности — чтобы антибиотик или противогрибковое подбирали не наугад, а по результату.</p>
          <p><strong><a href="../analizy-zppp-praha/">Мазок на ЗППП</a> — 3 500 Kč.</strong> Хламидии, гонорея, микоплазма, уреаплазма, трихомонада. Делается при любом покраснении с нетипичной картиной, после нового партнёра и при повторах.</p>
          <p><strong>Сахар крови и гликированный гемоглобин.</strong> Обязательно при рецидивирующем грибковом баланите: это один из тех случаев, когда уролог первым находит диабет.</p>
          <p><strong>Биопсия.</strong> Если очаг держится дольше месяца-полутора, не отвечает на лечение или выглядит как лихен, Зоон или предраковое изменение. Небольшая процедура, которая закрывает самый неприятный вопрос однозначно.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="risk">
      <div class="container">
        <h2 class="section-title">Чем это кончается, если тянуть</h2>
        <div class="lp__text">
          <p>Каждое воспаление заживает рубцом, а рубец короче и жёстче здоровой ткани. Кольцо крайней плоти сужается, головка открывается хуже, под ней копится больше — и следующее воспаление приходит быстрее предыдущего. Это и есть тот круг, в котором мужчины живут годами.</p>
          <p>Что из этого вырастает:</p>
          <p>• <strong>рубцовый фимоз</strong> — крайняя плоть перестаёт открываться совсем;<br>
             • <strong>парафимоз</strong> — головка открылась, а узкое кольцо зажало её и не пускает обратно. Это неотложное состояние: отёк нарастает, звонить нужно сразу, не дожидаясь утра;<br>
             • <strong>сужение наружного отверстия уретры</strong> — струя слабеет, мочеиспускание затягивается;<br>
             • <strong>восходящая инфекция</strong> — уретрит, цистит, простатит;<br>
             • <strong>трещины и боль при сексе</strong>, кровь после него, и, как следствие, избегание;<br>
             • при склерозирующем лихене — <strong>повышенный риск рака полового члена</strong>, поэтому он требует наблюдения, а не только мази.</p>
          <p>Отдельно про самолечение: гормональные мази из аптеки снимают красноту быстро и этим маскируют картину. Грибок под ними разрастается, а врач через месяц видит уже не ту болезнь, которая была. Если мазь всё-таки использовалась, скажите об этом на приёме — это меняет трактовку.</p>
        </div>
      </div>
    </section>

    <section class="lp" id="obrizka">
      <div class="container">
        <h2 class="section-title">Когда обрезание действительно решает вопрос</h2>
        <div class="lp__text">
          <p>У повторяющихся воспалений часто одна общая причина — не конкретный микроб, а <strong>сам карман под узкой крайней плотью</strong>. Пока он есть, влага, смегма и бактерии копятся снова, и любое лечение даёт передышку, а не результат. <a href="../obrezanie-praha/">Обрезание</a> убирает этот карман вместе с тканью: головка остаётся открытой и сухой, промывается сама, и рецидивы прекращаются.</p>
          <p>Это разумное решение, когда:</p>
          <p>• воспаления возвращаются по нескольку раз в год, сколько ни лечи;<br>
             • крайняя плоть уже сужена рубцами после прежних воспалений;<br>
             • есть склерозирующий лихен с рубцеванием;<br>
             • это баланит Зоона — его обрезание излечивает радикально.</p>
          <p>И честно о том, когда не нужно: при <strong>первом</strong> эпизоде, при свободно открывающейся головке и при явной внешней причине — мыло, новый гель, партнёр с молочницей — сначала лечат причину. Обрезание необратимо, и предлагать его вместо разбора было бы нечестно. Какой из этих случаев ваш, видно на осмотре.</p>
          <p>Операция при фимозе — <strong>25 000 Kč</strong>, делается в больнице, ведение до и после берём на себя. Решение принимают после осмотра, а не по телефону.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Покраснела головка — это опасно?',
         'Чаще всего нет: самая частая причина — раздражение от мыла, геля, стирального порошка, латекса или от застоя под крайней плотью, и оно проходит, когда убирают причину. Но под тем же покраснением скрываются грибок, бактерии, инфекции, передающиеся половым путём, и хронические кожные формы, которые лечатся совсем иначе. Если покраснение держится больше нескольких дней, повторяется или появилось после нового партнёра — нужен осмотр.'),
        ('Какие бывают виды баланита?',
         'Ирритационный — реакция на мыло, порошок, латекс, трение или застой. Кандидозный (грибковый) — белый творожистый налёт и зуд, часто после антибиотиков или при диабете. Бактериальный — отёк, боль, гной, резкий запах. Баланит на фоне ЗППП — хламидии, гонорея, трихомонада, герпес, сифилис. Циркинарный — кольцевидные очаги при реактивном артрите. Баланит Зоона — хронические блестящие рыжевато-красные пятна у немолодых необрезанных мужчин. Склерозирующий лихен — белые рубцовые участки с сужением крайней плоти, предраковое состояние. Какой именно у вас — определяют по осмотру и мазку.'),
        ('Какие анализы сдают при баланите?',
         'Мазок с головки и из препуциального мешка: микроскопия и посев на бактерии и грибы с чувствительностью, чтобы лечение подбирали по результату, а не наугад. Мазок на ЗППП — 3 500 Kč. При повторяющемся грибковом баланите обязательно сахар крови и гликированный гемоглобин: рецидивирующая кандида часто оказывается первым проявлением диабета. Если очаг держится дольше месяца-полутора или не отвечает на лечение — биопсия.'),
        ('Правда ли, что обрезание решает проблему навсегда?',
         'При повторяющихся воспалениях у мужчины с узкой крайней плотью — да, и это главный аргумент в его пользу: обрезание убирает сам карман, где копятся влага, смегма и бактерии, и рецидивы прекращаются. Но при первом эпизоде, при свободно открывающейся головке и при явной внешней причине сначала лечат причину. Операция необратима, поэтому решение принимают после осмотра. Обрезание при фимозе — 25 000 Kč.'),
        ('Можно ли помазать чем-нибудь из аптеки и подождать?',
         'Лучше не гормональной мазью. Она быстро снимает красноту и этим маскирует картину, а грибок под ней разрастается — через месяц врач видит уже не ту болезнь, которая была. Пока не выяснена причина, разумнее мягкая гигиена без мыла и отказ от возможного раздражителя. Если мазь всё-таки использовалась, скажите об этом на приёме.'),
        ('Нужно ли лечиться партнёру?',
         'Если нашли грибок или инфекцию, передающуюся половым путём, — да, и одновременно, иначе вы передадите её друг другу снова. При ирритационном баланите партнёр ни при чём. Что именно у вас, показывает мазок.'),
        ('Головку зажало, и она не задвигается обратно — что делать?',
         'Это парафимоз, и это неотложная ситуация: отёк нарастает со временем, и чем дольше ждать, тем хуже. Звоните сразу — +420 733 55 11 33, телефон работает круглосуточно, в том числе ночью.'),
        ('Сколько стоит приём и на каком языке он идёт?',
         'Приём уролога с осмотром — 2 500 Kč, на русском, без переводчика. Мазок на ЗППП — 3 500 Kč, оплачивается отдельно. Запись: +420 733 55 11 33 круглосуточно или info@mencare.cz.'),
    ]

    return {
        'slug': 'balanit-praha',
        'crumb': 'Баланит',
        'title': 'Баланит: покраснение головки — виды, анализы, лечение в Праге | MenCare',
        'social': 'Покраснение головки: какие бывают баланиты и что с этим делать',
        'desc': ('Покраснение и воспаление головки в Праге: ирритационный, кандидозный, '
                 'бактериальный баланит, ЗППП, лихен и баланит Зоона — чем различаются, '
                 'какие анализы нужны, чем опасны и когда помогает обрезание. '
                 'Приём на русском 2 500 Kč, +420 733 55 11 33.'),
        'keywords': ('баланит Прага, баланопостит, покраснение головки, воспаление головки '
                     'полового члена, кандидозный баланит, грибок на головке, бактериальный '
                     'баланит, баланит Зоона, склерозирующий лихен, зуд на головке, '
                     'уролог Прага на русском, обрезание при баланите, MenCare clinic'),
        'h1': 'Покраснение и воспаление головки: какие бывают баланиты',
        'lead': 'Семь разных причин под одним симптомом · Мазок и посев вместо лечения наугад · Приём уролога на русском 2 500 Kč · Телефон круглосуточно',
        'facts': [
            ('🔬', 'Посев с чувствительностью — лечение по результату'),
            ('🩺', 'Повторная кандида — проверяем сахар крови'),
            ('🚨', 'Парафимоз — звоните сразу, не ждите утра'),
            ('🗣', 'Приём на русском, без переводчика'),
        ],
        'body': body,
        'faq_title': 'Что спрашивают при покраснении',
        'faq': faq,
        'schema': None,
    }


def _cs_balanit():
    body = '''
    <section class="lp" id="what">
      <div class="container">
        <h2 class="section-title">Proč to zčervená právě tam</h2>
        <figure class="lp__plate">
          <img src="../../assets/img/balanit-plate.webp" alt="Mikroskop, podložní sklíčko a čtyři zorná pole s různými původci — kresba ve stylu kodexů da Vinciho" width="1200" height="675" loading="lazy" decoding="async">
          <figcaption>Pod mikroskopem je vidět, kdo za to může — rytina ve stylu kodexů da Vinciho</figcaption>
        </figure>
        <div class="lp__text">
          <p>Zánětu žaludu se říká <strong>balanitida</strong>, zánětu předkožky <strong>postitida</strong>. V praxi jdou skoro vždy spolu, protože na sebe naléhají, a lékař napíše <strong>balanopostitida</strong>.</p>
          <p>To místo není náhodné. Pod předkožkou je teplo, vlhko a tma — lepší prostředí pro bakterie a kvasinky si vymyslet nelze. Dostane se tam i zbytek moči, smegma, mýdlo, prací prášek z prádla, lubrikant a latex. A když je předkožka navíc úzká a žalud se obnažuje špatně, nic z toho se nevyplaví, ale hromadí.</p>
          <p>Proto zarudnutí skoro nikdy není „jen podráždění, co samo přejde“. Má šest až sedm různých příčin a každá se léčí jinak: co pomůže na kvasinky, je k ničemu na bakterie a u některých chronických forem přímo škodí. Z toho plyne hlavní pravidlo — nejdřív zjistit, kdo za to může, pak mazat.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="types">
      <div class="container">
        <h2 class="section-title">Jaké balanitidy existují</h2>
        <div class="lp__grid">
          <div class="lp__card">
            <h3>Iritační</h3>
            <p>Nejčastější a nejméně zlá. Reakce na mýdlo, sprchový gel, prací prášek, latex, lubrikant, tření nebo na městnání pod předkožkou. Rovnoměrné zarudnutí, svědění, pálení — bez povlaku, hnisu a zápachu. Odezní, jakmile se odstraní příčina.</p>
          </div>
          <div class="lp__card">
            <h3>Kvasinková</h3>
            <p>Candida. Sytě červené skvrny, bílý tvarohovitý povlak, drobné pupínky, svědění. Často po antibiotikách, u diabetiků nebo od partnerky s kvasinkami. Důležitý signál: opakovaná kvasinková balanitida bývá prvním projevem cukrovky.</p>
          </div>
          <div class="lp__card">
            <h3>Bakteriální</h3>
            <p>Streptokoky, stafylokok, anaeroby. Otok, bolest, hnisavá sekrece, pronikavý zápach, někdy teplota. Anaerobní forma je téměř vždy u mužů s úzkou předkožkou. Je potřeba kultivace: antibiotikum naslepo tu selhává.</p>
          </div>
          <div class="lp__card">
            <h3>Při pohlavní nemoci</h3>
            <p>Chlamydie, kapavka, trichomonáda, mykoplazma, herpes, syfilis, HPV — každá má svůj obraz. Léčit se přitom nemá žalud, ale infekce, a vždy spolu s partnerem. Proto stěr na pohlavní nemoci při každém netypickém zarudnutí.</p>
          </div>
          <div class="lp__card">
            <h3>Circinátní</h3>
            <p>Prstenčitá bělavá ložiska s ostrým okrajem. Často součást reaktivní artritidy po střevní nebo chlamydiové infekci — k urologovi přijde kůže, ale nemoc je systémová. Léčí se vyvolávající příčina.</p>
          </div>
          <div class="lp__card">
            <h3>Zoonova balanitida</h3>
            <p>Chronická, u starších neobřezaných mužů. Lesklé oranžovočervené skvrny, které měsíce i roky nereagují na běžnou léčbu. Obřízka ji odstraní definitivně — tady je to přesně ten případ.</p>
          </div>
          <div class="lp__card">
            <h3>Lichen sclerosus</h3>
            <p>Nejzávažnější. Bílá tuhá jizevnatá ložiska, předkožka i ústí močové trubice se zužují, objevují se trhlinky. Sama neodezní, progreduje a patří mezi prekancerózy. Vyžaduje léčbu a sledování, a při jizvení obřízku.</p>
          </div>
          <div class="lp__card">
            <h3>Co jen vypadá jako balanitida</h3>
            <p>Trvalá sametově červená skvrna, která se přes měsíc a půl nemění, může být přednádorová změna. Právě proto je „ještě to pomažu, třeba to přejde“ špatná strategie: tady je na místě biopsie, ne krém.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="lp" id="tests">
      <div class="container">
        <h2 class="section-title">Co se vyšetřuje, aby se zjistila příčina</h2>
        <div class="lp__text">
          <p><strong>Vyšetření urologem — 2 500 Kč.</strong> Polovinu otázek uzavře ono: lékař posoudí charakter zarudnutí, povlak, ohraničení ložiska a zvlášť to, zda se žalud volně obnaží. Hodně je vidět hned a část pacientů odchází s odpovědí už po vyšetření.</p>
          <p><strong>Stěr ze žaludu a z předkožkového vaku.</strong> Mikroskopie a kultivace na bakterie i kvasinky s citlivostí — aby se antibiotikum nebo antimykotikum vybíralo podle výsledku, ne naslepo.</p>
          <p><strong><a href="../vysetreni-pohlavni-nemoci-praha/">Stěr na pohlavní nemoci</a> — 3 500 Kč.</strong> Chlamydie, kapavka, mykoplazma, ureaplazma, trichomonáda. Dělá se při každém netypickém zarudnutí, po novém partnerovi a při opakování.</p>
          <p><strong>Glykémie a glykovaný hemoglobin.</strong> Povinně při opakované kvasinkové balanitidě: je to jeden z případů, kdy cukrovku najde jako první urolog.</p>
          <p><strong>Biopsie.</strong> Pokud ložisko trvá déle než měsíc a půl, nereaguje na léčbu nebo vypadá jako lichen, Zoon či přednádorová změna. Drobný zákrok, který tu nejnepříjemnější otázku uzavře jednoznačně.</p>
        </div>
      </div>
    </section>

    <section class="lp lp--tint" id="risk">
      <div class="container">
        <h2 class="section-title">Jak to dopadne, když se to odkládá</h2>
        <div class="lp__text">
          <p>Každý zánět se hojí jizvou a jizva je kratší a tužší než zdravá tkáň. Prstenec předkožky se zúží, žalud se obnažuje hůř, hromadí se pod ním víc — a další zánět přijde rychleji než ten předchozí. Právě v tomhle kruhu žijí muži celé roky.</p>
          <p>Co z toho vyroste:</p>
          <p>• <strong>jizevnatá fimóza</strong> — předkožka přestane jít přetáhnout vůbec;<br>
             • <strong>parafimóza</strong> — žalud se obnažil a úzký prstenec ho sevřel a nepustí zpět. Akutní stav: otok narůstá, volat je potřeba hned, ne až ráno;<br>
             • <strong>zúžení ústí močové trubice</strong> — proud slábne, močení se protahuje;<br>
             • <strong>vzestupná infekce</strong> — uretritida, cystitida, prostatitida;<br>
             • <strong>trhlinky a bolest při sexu</strong>, krvácení po něm a následně vyhýbání;<br>
             • u lichen sclerosus <strong>zvýšené riziko nádoru penisu</strong>, proto vyžaduje sledování, ne jen mast.</p>
          <p>A zvlášť k samoléčbě: kortikoidní masti z lékárny zarudnutí rychle potlačí a tím zastřou obraz. Kvasinky se pod nimi rozbují a lékař za měsíc vidí už jinou nemoc, než jaká byla na začátku. Pokud jste mast přesto použili, řekněte to při vyšetření — mění to výklad nálezu.</p>
        </div>
      </div>
    </section>

    <section class="lp" id="obrizka">
      <div class="container">
        <h2 class="section-title">Kdy obřízka opravdu věc vyřeší</h2>
        <div class="lp__text">
          <p>Opakované záněty mívají jednu společnou příčinu — ne konkrétní mikrob, ale <strong>samotný prostor pod úzkou předkožkou</strong>. Dokud existuje, vlhkost, smegma a bakterie se tam hromadí znovu a každá léčba přinese úlevu, ne výsledek. <a href="../obrizka-fimoza-praha/">Obřízka</a> tento prostor odstraní i s tkání: žalud zůstane obnažený a suchý, omývá se sám a recidivy skončí.</p>
          <p>Má to smysl, když:</p>
          <p>• se záněty vracejí několikrát do roka, ať se léčí jakkoli;<br>
             • je předkožka už zúžená jizvami po předchozích zánětech;<br>
             • jde o lichen sclerosus s jizvením;<br>
             • jde o Zoonovu balanitidu — tu obřízka odstraní definitivně.</p>
          <p>A férově i o tom, kdy na místě není: při <strong>prvním</strong> zánětu, při volně přetažitelné předkožce a při zjevné vnější příčině — mýdlo, nový gel, partnerka s kvasinkami — se nejdřív léčí příčina. Zákrok je nevratný a nabízet ho místo rozboru by bylo nepoctivé. Který z těch případů je ten váš, ukáže vyšetření.</p>
          <p>Zákrok při fimóze stojí <strong>25 000 Kč</strong>, provádí se v nemocnici, péči před ním i po něm zajišťujeme. Rozhoduje se po vyšetření, ne po telefonu.</p>
        </div>
      </div>
    </section>
'''

    faq = [
        ('Zčervenal mi žalud — je to nebezpečné?',
         'Většinou ne: nejčastější příčinou je podráždění od mýdla, gelu, pracího prášku, latexu nebo městnání pod předkožkou a odezní, jakmile se příčina odstraní. Pod stejným zarudnutím se ale skrývají kvasinky, bakterie, pohlavně přenosné infekce i chronické kožní formy, které se léčí úplně jinak. Pokud zarudnutí trvá déle než pár dní, opakuje se nebo přišlo po novém partnerovi, je na místě vyšetření.'),
        ('Jaké druhy balanitidy existují?',
         'Iritační — reakce na mýdlo, prášek, latex, tření nebo městnání. Kvasinková — bílý tvarohovitý povlak a svědění, často po antibiotikách nebo při cukrovce. Bakteriální — otok, bolest, hnis, pronikavý zápach. Balanitida při pohlavní nemoci — chlamydie, kapavka, trichomonáda, herpes, syfilis. Circinátní — prstenčitá ložiska při reaktivní artritidě. Zoonova — chronické lesklé oranžovočervené skvrny u starších neobřezaných mužů. Lichen sclerosus — bílá jizevnatá ložiska se zúžením předkožky, prekanceróza. Která z nich to je, určí vyšetření a stěr.'),
        ('Jaká vyšetření se při balanitidě dělají?',
         'Stěr ze žaludu a z předkožkového vaku: mikroskopie a kultivace na bakterie i kvasinky s citlivostí, aby se léčba vybírala podle výsledku, ne naslepo. Stěr na pohlavní nemoci — 3 500 Kč. Při opakované kvasinkové balanitidě povinně glykémie a glykovaný hemoglobin: opakovaná kandida bývá prvním projevem cukrovky. Pokud ložisko trvá déle než měsíc a půl nebo nereaguje na léčbu — biopsie.'),
        ('Je pravda, že obřízka problém vyřeší nadobro?',
         'Při opakovaných zánětech u muže s úzkou předkožkou ano, a je to hlavní argument v její prospěch: obřízka odstraní samotný prostor, kde se hromadí vlhkost, smegma a bakterie, a recidivy skončí. Při prvním zánětu, při volně přetažitelné předkožce a při zjevné vnější příčině se ale nejdřív léčí příčina. Zákrok je nevratný, proto se rozhoduje po vyšetření. Obřízka při fimóze stojí 25 000 Kč.'),
        ('Můžu si něco koupit v lékárně a počkat?',
         'Jen ne kortikoidní mast. Zarudnutí rychle potlačí a tím zastře obraz, kvasinky se pod ní rozbují — a lékař za měsíc vidí už jinou nemoc. Dokud není příčina jasná, je rozumnější šetrná hygiena bez mýdla a vysazení možného dráždidla. Pokud jste mast přesto použili, řekněte to při vyšetření.'),
        ('Má se léčit i partner?',
         'Pokud se najdou kvasinky nebo pohlavně přenosná infekce, ano — a současně, jinak si ji předáte znovu. U iritační balanitidy s tím partner nemá co do činění. Co z toho máte, ukáže stěr.'),
        ('Žalud se sevřel a nejde vrátit zpět — co dělat?',
         'To je parafimóza a je to akutní stav: otok s časem narůstá a čím déle se čeká, tím hůř. Volejte hned — +420 733 55 11 33, telefon funguje nepřetržitě, i v noci.'),
        ('Kolik stojí vyšetření?',
         'Vyšetření urologem stojí 2 500 Kč. Stěr na pohlavní nemoci 3 500 Kč se hradí zvlášť. Objednat se lze na +420 733 55 11 33 nepřetržitě nebo na info@mencare.cz.'),
    ]

    return {
        'slug': 'balanitida-praha',
        'crumb': 'Balanitida',
        'title': 'Balanitida: zarudlý žalud — druhy, vyšetření a léčba v Praze | MenCare',
        'social': 'Zarudlý žalud: jaké balanitidy existují a co s tím',
        'desc': ('Zánět a zarudnutí žaludu v Praze: iritační, kvasinková, bakteriální '
                 'balanitida, pohlavní nemoci, lichen sclerosus a Zoonova balanitida — '
                 'čím se liší, jaká vyšetření jsou potřeba, čím hrozí a kdy pomůže obřízka. '
                 'Vyšetření urologem 2 500 Kč, +420 733 55 11 33.'),
        'keywords': ('balanitida Praha, balanopostitida, zarudlý žalud, zánět žaludu, '
                     'kvasinková balanitida, kvasinky na penisu, bakteriální balanitida, '
                     'Zoonova balanitida, lichen sclerosus penis, svědění žaludu, '
                     'urolog Praha, obřízka při zánětech, MenCare clinic'),
        'h1': 'Zarudnutí a zánět žaludu: jaké balanitidy existují',
        'lead': 'Sedm různých příčin pod jedním příznakem · Stěr a kultivace místo léčby naslepo · Vyšetření urologem 2 500 Kč · Telefon nepřetržitě',
        'facts': [
            ('🔬', 'Kultivace s citlivostí — léčba podle výsledku'),
            ('🩺', 'Opakovaná kandida — kontrolujeme glykémii'),
            ('🚨', 'Parafimóza — volejte hned, nečekejte do rána'),
            ('🏥', 'Při recidivách řešíme i obřízku'),
        ],
        'body': body,
        'faq_title': 'Na co se pacienti ptají',
        'faq': faq,
        'schema': None,
    }


PAGES = {
    'urolog-praha': {
        'ru': _ru_urolog_praha(),
        'cs': _cs_urolog_praha(),
    },
    'erekce': {
        'ru': _ru_erekce(),
        'cs': _cs_erekce(),
    },
    'zppp': {
        'ru': _ru_zppp(),
        'cs': _cs_zppp(),
    },
    'kocarek': {
        'ru': _ru_kocarek(),
        'cs': _cs_kocarek(),
    },
    'frenulo': {
        'ru': _ru_frenulo(),
        'cs': _cs_frenulo(),
    },
    'obrizka': {
        'ru': _ru_obrizka(),
        'cs': _cs_obrizka(),
    },
    'varikokela': {
        'ru': _ru_varikokela(),
        'cs': _cs_varikokela(),
    },
    'robot': {
        'ru': _ru_robot(),
        'cs': _cs_robot(),
    },
    'balanit': {
        'ru': _ru_balanit(),
        'cs': _cs_balanit(),
    },
}
