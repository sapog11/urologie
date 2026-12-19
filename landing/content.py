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


PAGES = {
    'urolog-praha': {
        'ru': _ru_urolog_praha(),
        'cs': _cs_urolog_praha(),
    },
    'kocarek': {
        'ru': _ru_kocarek(),
        'cs': _cs_kocarek(),
    },
}
