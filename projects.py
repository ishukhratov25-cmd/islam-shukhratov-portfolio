"""Project pages (badges, business cards) in three languages. Texts and picture order live in P.

Called by build.py. Styles: project.css, pictures: img/, title font: fonts/ (Alegreya, SIL OFL 1.1).
"""
import html
import os
from pathlib import Path

ROOT = Path(__file__).parent
# width and height of every picture (file name without -2000.webp)
SIZES = {
    'envelopes/01-cover-grid': (2000, 1125),
    'envelopes/02-long-shadow': (1800, 2400),
    'envelopes/03-on-dark': (1800, 2400),
    'envelopes/thumbnail': (1616, 1264),
    'flags/01-cover': (2000, 1077),
    'flags/02-athletic': (2000, 1330),
    'flags/03-running': (2000, 1330),
    'flags/04-team': (2000, 1300),
    'flags/05-running-team': (2000, 1496),
    'flags/06-registan': (1950, 2600),
    'flags/07-finish': (2000, 2667),
    'flags/08-volleyball': (2000, 1333),
    'flags/09-hyrox': (1500, 2000),
    'flags/10-cape': (2000, 2667),
    'flags/thumbnail': (1616, 1264),
    'iman/01-all-seven': (2000, 1125),
    'iman/02-colours': (2000, 1126),
    'iman/03-lapis-night': (2000, 1500),
    'iman/03-lapis-night-scene': (1520, 1890),
    'iman/04-sacred-offering': (2000, 1500),
    'iman/04-sacred-offering-scene': (1520, 1890),
    'iman/05-wind-and-stone': (2000, 1500),
    'iman/05-wind-and-stone-scene': (1520, 1890),
    'iman/06-scarlet-garden': (2000, 1500),
    'iman/06-scarlet-garden-scene': (1520, 1890),
    'iman/07-ancient-sage': (2000, 1500),
    'iman/07-ancient-sage-scene': (1520, 1890),
    'iman/08-ivory-pavilion': (2000, 1500),
    'iman/08-ivory-pavilion-scene': (1520, 1890),
    'iman/09-dusk-garden': (2000, 1500),
    'iman/09-dusk-garden-scene': (1520, 1890),
    'iman/10-formats': (2000, 1209),
    'iman/thumbnail': (1616, 1264),
    'badges/01-cover': (2000, 1125),
    'badges/02-artwork': (2000, 1114),
    'badges/03-staff-front-back': (1752, 2336),
    'badges/04-staff-worn': (1752, 2336),
    'badges/05-staff-table': (1752, 2336),
    'badges/06-system': (2000, 1229),
    'badges/07-visitor-reception': (1752, 2336),
    'badges/08-visitor-coffee': (1752, 2336),
    'badges/09-visitor-closeup': (1752, 2336),
    'badges/thumbnail': (1616, 1264),
    'cards/01-cover-grid': (2000, 1125),
    'cards/02-crimson-glove': (1752, 2336),
    'cards/03-two-stacks': (1752, 2336),
    'cards/04-walnut-and-glass': (1752, 2336),
    'cards/05-long-shadow': (1752, 2336),
    'cards/06-floating-four': (1752, 2336),
    'cards/thumbnail': (1616, 1264),
}
U='https://shukhratov.uz/'
LP={'ru':'','uz':'uz/','en':'en/'}
UI={
'ru':dict(name='Ислам Шухратов',works='Работы',svc='Услуги',about='Обо мне',ct='Контакты',order='Заказать дизайн…',more='Ещё',all='Все работы',cl='клиент',ds='дизайнер',yr='год',me='Ислам Шухратов',tag='Графический дизайн',foot='Дизайн · Моушн',loc='ru_RU'),
'uz':dict(name='Islam Shukhratov',works='Ishlar',svc='Xizmatlar',about='Men haqimda',ct='Aloqa',order='Dizayn buyurtma qilish…',more='Yana',all='Barcha ishlar',cl='mijoz',ds='dizayner',yr='yil',me='Islam Shukhratov',tag='Grafik dizayn',foot='Dizayn · Motion',loc='uz_UZ'),
'en':dict(name='Islam Shukhratov',works='Work',svc='Services',about='About',ct='Contact',order='Order a design…',more='More',all='All work',cl='client',ds='designer',yr='year',me='Islam Shukhratov',tag='Graphic design',foot='Design · Motion',loc='en_US')}
P={
'badges':dict(dir='badges',
 t=dict(ru='Бейджи TMC Institute',uz='TMC Institute beyjlari',en='TMC Institute badges'),
 d=dict(ru='Система бейджей для института TMC: роль сотрудника и гостя читается по графике с первого взгляда.',
        uz='TMC instituti uchun beyjlar tizimi: xodim va mehmon grafikadan bir qarashda farqlanadi.',
        en='A badge system for TMC Institute: graphics tell staff and visitors apart at a glance.'),
 body=[
 ('full','01-cover',dict(ru='Бейдж сотрудника и бейдж гостя на малиновой стене',uz='Toʻq qizil devorda xodim va mehmon beyjlari',en='Staff badge and visitor badge on a crimson wall')),
 ('duo',(dict(ru='Задача',
              uz='Vazifa',
              en='The task'),
   dict(ru='Разработать бейджи для приёмной комиссии и гостей института TMC. Посетитель должен с первого взгляда понимать, к кому обратиться, а сотрудник — узнавать гостя.',
              uz='TMC instituti qabul komissiyasi va mehmonlari uchun beyjlar ishlab chiqish. Tashrif buyuruvchi kimga murojaat qilishni bir qarashda tushunishi, xodim esa mehmonni darhol tanishi kerak.',
              en='Design badges for the admission staff and visitors of TMC Institute. A visitor should see at a glance whom to approach, and staff should recognise a guest just as quickly.')),
  (dict(ru='Решение',
              uz='Yechim',
              en='The solution'),
   dict(ru='Роль передаёт графика, а не только подпись. Вертикальные полосы обозначают сотрудника, Мерлион — гостя. Общие цвет, формат и лента объединяют бейджи в одну систему.',
              uz='Rolni faqat yozuv emas, grafika ham bildiradi. Vertikal yoʻllar xodimni, Merlion mehmonni anglatadi. Yagona rang, oʻlcham va tasma beyjlarni bir tizimga birlashtiradi.',
              en='Graphics carry the role, not just the wording. Vertical stripes stand for staff, the Merlion for visitors. A shared colour, format and lanyard hold the badges together as one system.'))),
 ('full','06-system',dict(ru='Система: полоски — сотрудники, Мерлион — гости, фирменные цвета',uz='Tizim: yoʻl-yoʻl naqsh — xodimlar, Merlion — mehmonlar, brend ranglari',en='The system: stripes mean staff, the Merlion means visitor, brand colours')),
 ('full','02-artwork',dict(ru='Макеты четырёх сторон двух бейджей, 80 × 110 мм',uz='Ikki beyjning toʻrt tomoni maketi, 80 × 110 mm',en='Artwork for the four sides of the two badges, 80 × 110 mm')),
 ('text',dict(ru='Бейдж сотрудника',
              uz='Xodim beyji',
              en='Staff badge'),
   dict(ru='Главное на лицевой стороне — роль. Она набрана крупными прописными буквами и читается раньше логотипа. На обороте — обращение Here to help и белое поле для имени. Имя вписывают маркером, поэтому один тираж подходит всей команде.',
              uz='Old tomonda eng muhimi — rol. U yirik bosh harflar bilan terilgan va logotipdan oldin oʻqiladi. Orqa tomonda Here to help murojaati va ism uchun oq maydon bor. Ism marker bilan yoziladi, shuning uchun bitta tiraj butun jamoaga mos keladi.',
              en='The role leads the front. Set in large capitals, it reads before the logo. The back carries the line Here to help and a white field for the name. Names are added by marker, so a single print run serves the whole team.')),
 ('pair',('03-staff-front-back',dict(ru='Лицо и оборот бейджа сотрудника с именем Abror',uz='Xodim beyjining old va orqa tomoni, Abror ismi bilan',en='Front and back of the staff badge with the name Abror')),
         ('05-staff-table',dict(ru='Бейдж сотрудника свисает с деревянного стола',uz='Yogʻoch stoldan osilib turgan xodim beyji',en='Staff badge hanging from a wooden table'))),
 ('text',dict(ru='Бейдж гостя',
              uz='Mehmon beyji',
              en='Visitor badge'),
   dict(ru='Вместо крупной надписи — контурный Мерлион, символ Сингапура. На обороте тем же линейным языком нарисован кампус с фонтаном. Так рабочий пропуск знакомит гостя с институтом.',
              uz='Yirik yozuv oʻrnida — Singapur ramzi boʻlgan Merlionning chiziqli tasviri. Orqa tomonda xuddi shu uslubda favvorali kampus chizilgan. Shu tariqa oddiy ruxsatnoma mehmonni institut bilan tanishtiradi.',
              en='In place of a large caption stands an outlined Merlion, the symbol of Singapore. The back shows the campus and its fountain in the same line style, so a working pass also introduces the institute.')),
 ('pair',('07-visitor-reception',dict(ru='Две стороны гостевого бейджа на стойке',uz='Qabulxona stolida mehmon beyjining ikki tomoni',en='Both sides of the visitor badge on a reception desk')),
         ('09-visitor-closeup',dict(ru='Оборот гостевого бейджа крупно',uz='Mehmon beyjining orqa tomoni yaqindan',en='Close-up of the back of the visitor badge'))),
 ('text',dict(ru='Лента',
              uz='Tasma',
              en='Lanyard'),
   dict(ru='Логотип повторяется по всей длине ленты. Институт узнаётся с любого ракурса, даже когда бейдж перевернулся или закрыт рукой.',
              uz='Logotip tasmaning butun uzunligi boʻylab takrorlanadi. Beyj oʻgirilib qolsa yoki qoʻl bilan toʻsilsa ham, institut har tomondan taniladi.',
              en='The logo repeats along the full length of the lanyard. The institute stays recognisable from any angle, even when the badge flips over or is covered by a hand.')),
 ('pair',('04-staff-worn',dict(ru='Бейдж сотрудника на ленте с логотипом',uz='Logotipli tasmadagi xodim beyji',en='Staff badge worn on a logo lanyard')),
         ('08-visitor-coffee',dict(ru='Гость с бейджем и стаканом кофе',uz='Beyj taqqan va qahva ushlagan mehmon',en='Visitor with a badge and a cup of coffee'))),
 ]),
'business-cards':dict(dir='cards',
 t=dict(ru='Визитки TMC Institute',uz='TMC Institute tashrif qogʻozlari',en='TMC Institute business cards'),
 d=dict(ru='Дизайн визиток для ректора и проректора института TMC: контрастная пара в едином фирменном стиле.',
        uz='TMC instituti rektori va prorektori uchun tashrif qogʻozlari dizayni: yagona uslubdagi kontrast juftlik.',
        en='Business card design for the rector and vice rector of TMC Institute: a contrasting pair within one identity.'),
 body=[
 ('full','01-cover-grid',dict(ru='Чёрные и белые визитки TMC Institute рядами на малиновом фоне',uz='Toʻq qizil fonda qator terilgan qora va oq tashrif qogʻozlari',en='Rows of black and white TMC Institute cards on crimson')),
 ('duo',(dict(ru='Задача',
              uz='Vazifa',
              en='The task'),
   dict(ru='Разработать визитки для ректора и проректора института TMC: сдержанные, статусные и узнаваемые как части одного фирменного стиля.',
              uz='TMC instituti rektori va prorektori uchun tashrif qogʻozlari ishlab chiqish: vazmin, nufuzli va yagona firma uslubining qismi sifatida taniladigan.',
              en='Design business cards for the rector and vice rector of TMC Institute: restrained, authoritative and recognisable as parts of one identity.')),
  (dict(ru='Решение',
              uz='Yechim',
              en='The solution'),
   dict(ru='Пара построена на контрасте: чёрная визитка для ректора, белая для проректора. Карточки различаются ещё до чтения, а логотип, формат и строгий гротеск связывают их между собой.',
              uz='Juftlik kontrastga qurilgan: rektor uchun qora, prorektor uchun oq qogʻoz. Ular oʻqishdan oldin ham farqlanadi, logotip, oʻlcham va sodda grotesk shrift esa ularni bir-biriga bogʻlaydi.',
              en='The pair is built on contrast: black for the rector, white for the vice rector. The cards are told apart before a word is read, while the logo, format and plain sans serif tie them together.'))),
 ('pair',('03-two-stacks',dict(ru='Две стопки визиток, чёрная и белая',uz='Qora va oq tashrif qogʻozlarining ikki taxlami',en='Two stacks of cards, black and white')),
         ('05-long-shadow',dict(ru='Белая и чёрная визитки с длинными тенями',uz='Uzun soyali oq va qora tashrif qogʻozlari',en='White and black cards with long shadows'))),
 ('text',dict(ru='Чёрная визитка',
              uz='Qora tashrif qogʻozi',
              en='The black card'),
   dict(ru='Информация разведена по краям: слева логотип и имя, справа контакты. Свободное поле между ними работает как главный элемент композиции: оно разделяет смысловые группы и держит спокойный, уверенный тон.',
              uz='Maʼlumot chetlarga joylashtirilgan: chapda logotip va ism, oʻngda kontaktlar. Ular orasidagi boʻsh maydon kompozitsiyaning asosiy elementi: u mazmun guruhlarini ajratadi va vazmin, ishonchli ohang beradi.',
              en='Information is moved to the edges: logo and name on the left, contacts on the right. The empty field between them is the main element of the layout. It separates the groups and keeps the tone calm and confident.')),
 ('one','02-crimson-glove',dict(ru='Чёрная визитка ректора в руке в малиновой перчатке',uz='Toʻq qizil qoʻlqopli qoʻlda rektorning qora tashrif qogʻozi',en='The rector’s black card held in a crimson glove')),
 ('text',dict(ru='Белая визитка',
              uz='Oq tashrif qogʻozi',
              en='The white card'),
   dict(ru='Левую половину занимает малиновый знак института, правую — контакты. Имя отделено тонкой линейкой, а сайт, почта, телефон и адрес подписаны и выровнены по одной вертикали. Нужную строку легко найти, не читая всё подряд.',
              uz='Chap yarmini institutning toʻq qizil belgisi, oʻng yarmini kontaktlar egallaydi. Ism ingichka chiziq bilan ajratilgan, sayt, pochta, telefon va manzil esa sarlavhalangan va bitta vertikal boʻylab tekislangan. Kerakli qatorni hammasini oʻqimasdan topish oson.',
              en='The institute’s crimson emblem takes the left half, the contacts take the right. A thin rule sets the name apart, and website, email, phone and address are labelled and aligned to one vertical. The right line is easy to find without reading everything.')),
 ('pair',('04-walnut-and-glass',dict(ru='Визитки на ореховых рейках рядом с рифлёным стеклом',uz='Yongʻoq yogʻochi va qirrali shisha yonidagi tashrif qogʻozlari',en='Cards on walnut slats beside ribbed glass')),
         ('06-floating-four',dict(ru='Четыре стороны двух визиток на тёмном фоне',uz='Toʻq fonda ikki tashrif qogʻozining toʻrt tomoni',en='Four sides of the two cards on a dark background'))),
 ]),
'iman-chocolate':dict(dir='iman',tag='IMAN',
 cl=dict(ru='конкурсный проект для IMAN',
    uz='IMAN tanlovi uchun loyiha',
    en='competition project for IMAN'),
 t=dict(ru='Упаковка шоколада IMAN',
    uz='IMAN shokoladi qadogʻi',
    en='IMAN chocolate packaging'),
 d=dict(ru='Uzbekistan by Design: конкурсный проект упаковки шоколада IMAN. Семь вкусов как семь остановок одного пути.',
    uz='Uzbekistan by Design: IMAN shokoladi qadogʻi uchun tanlov loyihasi. Yetti taʼm bir yoʻlning yetti bekati sifatida.',
    en='Uzbekistan by Design: a competition project for IMAN chocolate packaging. Seven flavours as seven stops of one journey.'),
 body=[
 ('full','01-all-seven',dict(ru='Семь упаковок шоколада IMAN на каменных ступенях у арки',
    uz='Ark yonidagi tosh zinalarda IMAN shokoladining yetti qutisi',
    en='Seven IMAN chocolate packs on stone steps by an arch')),
 ('duo',(dict(ru='Задача',
    uz='Vazifa',
    en='The task'),
   dict(ru='Создать упаковку национальной коллекции UZBEKISTAN 2027 для открытого конкурса IMAN: соединить наследие Узбекистана с современной премиальной эстетикой и провести одну идею через форматы 80 и 30 г.',
    uz='IMAN ochiq tanlovi uchun UZBEKISTAN 2027 milliy kolleksiyasi qadogʻini yaratish: Oʻzbekiston merosini zamonaviy premium estetika bilan birlashtirish va bitta gʻoyani 80 va 30 g oʻlchamlarida saqlash.',
    en='Create packaging for the national UZBEKISTAN 2027 collection for IMAN’s open competition: join the country’s heritage with modern premium aesthetics and carry one idea across the 80 g and 30 g formats.')),
  (dict(ru='Решение',
    uz='Yechim',
    en='The solution'),
   dict(ru='В Узбекистане гостя встречают сладким. Семь вкусов стали семью остановками одного пути, где шоколад работает как приветствие. У каждого вкуса своё место, своя сцена и свой цвет.',
    uz='Oʻzbekistonda mehmonni shirinlik bilan kutib olishadi. Yetti taʼm bir yoʻlning yetti bekatiga aylandi, shokolad esa salomlashuv vazifasini bajaradi. Har bir taʼmning oʻz joyi, manzarasi va rangi bor.',
    en='In Uzbekistan a guest is met with something sweet. Seven flavours became seven stops of one journey, with chocolate as the welcome. Each flavour has its own place, scene and colour.'))),
 ('text',dict(ru='Цвет',
    uz='Rang',
    en='Colour'),
   dict(ru='Каждому вкусу отведён один глубокий цвет, взятый у места и самого шоколада. Вкус можно узнать на полке раньше, чем прочитано название. Шесть пачек объединяет золотая фольга, а самую светлую выделяет синяя.',
    uz='Har bir taʼmga joydan va shokoladning oʻzidan olingan bitta toʻq rang berilgan. Taʼmni nomini oʻqimasdan oldin ham javonda tanish mumkin. Olti qutini oltin folga birlashtiradi, eng och rangli quti esa koʻk folga bilan ajralib turadi.',
    en='Each flavour owns one deep colour, taken from its place and from the chocolate itself. It can be recognised on the shelf before the name is read. Gold foil unites six packs, and blue foil sets the lightest one apart.')),
 ('full','02-colours',dict(ru='Семь цветов и семь сцен коллекции',
    uz='Kolleksiyaning yetti rangi va yetti manzarasi',
    en='Seven colours and seven scenes of the collection')),
 ('text',dict(ru='Иллюстрация',
    uz='Illyustratsiya',
    en='Illustration'),
   dict(ru='Сцены решены в духе миниатюр Камолиддина Бехзода: плоские минеральные цвета, тонкая линия, эпизоды повседневной жизни. Наследие живёт в рисунке, а логотип в рамке, название и свободное поле вокруг них остаются современными.',
    uz='Manzaralar Kamoliddin Behzod miniatyuralari ruhida ishlangan: tekis mineral ranglar, nozik chiziq, kundalik hayot lavhalari. Meros rasmda yashaydi, ramkadagi logotip, nom va ular atrofidagi boʻsh maydon esa zamonaviy.',
    en='The scenes follow the spirit of Kamoliddin Behzod’s miniatures: flat mineral colours, a fine line, episodes of daily life. The heritage lives in the drawing, while the framed logo, the name and the open space around them stay modern.')),
 ('stop','Lapis Night',dict(ru='Самарканд, площадь Регистан',
    uz='Samarqand, Registon maydoni',
    en='Samarkand, Registan Square'),
   dict(ru='Тёмный шоколад, 70% какао. Ночной синий фон собирает три медресе в один силуэт.',
    uz='Qora shokolad, 70% kakao. Tungi koʻk fon uchta madrasani yagona siluetga birlashtiradi.',
    en='Dark chocolate, 70% cacao. A night-blue ground gathers three madrasas into one silhouette.'),
  ('03-lapis-night',dict(ru='Lapis Night: упаковки 80 и 30 г',
    uz='Lapis Night: 80 va 30 g qutilar',
    en='Lapis Night: 80 g and 30 g packs')),('03-lapis-night-scene',dict(ru='Lapis Night: Самарканд, площадь Регистан',
    uz='Lapis Night: Samarqand, Registon maydoni',
    en='Lapis Night: Samarkand, Registan Square'))),
 ('stop','Sacred Offering',dict(ru='Бухара, Чор-Минор',
    uz='Buxoro, Chor-Minor',
    en='Bukhara, Chor-Minor'),
   dict(ru='Фрукты и орехи, 58% какао. Лавка сухофруктов у четырёх башен сразу называет начинку.',
    uz='Meva va yongʻoq, 58% kakao. Toʻrt minora oldidagi quruq meva doʻkoni taʼmni darrov bildiradi.',
    en='Fruits and nuts, 58% cacao. A dried-fruit stall by the four towers names the filling at once.'),
  ('04-sacred-offering',dict(ru='Sacred Offering: упаковки 80 и 30 г',
    uz='Sacred Offering: 80 va 30 g qutilar',
    en='Sacred Offering: 80 g and 30 g packs')),('04-sacred-offering-scene',dict(ru='Sacred Offering: Бухара, Чор-Минор',
    uz='Sacred Offering: Buxoro, Chor-Minor',
    en='Sacred Offering: Bukhara, Chor-Minor'))),
 ('stop','Wind & Stone',dict(ru='Хива, Ичан-Кала',
    uz='Xiva, Ichan-Qalʼa',
    en='Khiva, Ichan-Qala'),
   dict(ru='Шоколад с солью, 70% какао. Соляной караван идёт вдоль стен города, сумерки задают фиолетовый.',
    uz='Tuzli shokolad, 70% kakao. Tuz karvoni shahar devorlari boʻylab boradi, shom binafsha rangni beradi.',
    en='Salt chocolate, 70% cacao. A salt caravan passes the city walls, and dusk sets the violet.'),
  ('05-wind-and-stone',dict(ru='Wind & Stone: упаковки 80 и 30 г',
    uz='Wind & Stone: 80 va 30 g qutilar',
    en='Wind & Stone: 80 g and 30 g packs')),('05-wind-and-stone-scene',dict(ru='Wind & Stone: Хива, Ичан-Кала',
    uz='Wind & Stone: Xiva, Ichan-Qalʼa',
    en='Wind & Stone: Khiva, Ichan-Qala'))),
 ('stop','Scarlet Garden',dict(ru='Коканд, ханский дворец',
    uz='Qoʻqon, xon saroyi',
    en='Kokand, the khan’s palace'),
   dict(ru='Original, гибискус. Гранатовое дерево и цветы гибискуса передают вкус цветом.',
    uz='Original, gibiskus. Anor daraxti va gibiskus gullari taʼmni rang orqali yetkazadi.',
    en='Original, hibiscus. A pomegranate tree and hibiscus blossom express the flavour through colour.'),
  ('06-scarlet-garden',dict(ru='Scarlet Garden: упаковки 80 и 30 г',
    uz='Scarlet Garden: 80 va 30 g qutilar',
    en='Scarlet Garden: 80 g and 30 g packs')),('06-scarlet-garden-scene',dict(ru='Scarlet Garden: Коканд, ханский дворец',
    uz='Scarlet Garden: Qoʻqon, xon saroyi',
    en='Scarlet Garden: Kokand, the khan’s palace'))),
 ('stop','Ancient Sage',dict(ru='Шахрисабз, Ак-Сарай',
    uz='Shahrisabz, Oqsaroy',
    en='Shahrisabz, Ak-Saray'),
   dict(ru='Тёмный шоколад, 58% какао. Мудрец с учеником у разрушенного портала, тёплый цвет какао.',
    uz='Qora shokolad, 58% kakao. Vayron peshtoq yonida donishmand va shogird, iliq kakao rangi.',
    en='Dark chocolate, 58% cacao. A sage and his student by the ruined portal, in a warm cacao brown.'),
  ('07-ancient-sage',dict(ru='Ancient Sage: упаковки 80 и 30 г',
    uz='Ancient Sage: 80 va 30 g qutilar',
    en='Ancient Sage: 80 g and 30 g packs')),('07-ancient-sage-scene',dict(ru='Ancient Sage: Шахрисабз, Ак-Сарай',
    uz='Ancient Sage: Shahrisabz, Oqsaroy',
    en='Ancient Sage: Shahrisabz, Ak-Saray'))),
 ('stop','Ivory Pavilion',dict(ru='Предгорья, весна',
    uz='Togʻ etaklari, bahor',
    en='The foothills, spring'),
   dict(ru='Молочный шоколад, 35% какао. Самый мягкий вкус получил самую светлую пачку.',
    uz='Sutli shokolad, 35% kakao. Eng mayin taʼmga eng och rangli quti berilgan.',
    en='Milk chocolate, 35% cacao. The softest flavour gets the lightest pack.'),
  ('08-ivory-pavilion',dict(ru='Ivory Pavilion: упаковки 80 и 30 г',
    uz='Ivory Pavilion: 80 va 30 g qutilar',
    en='Ivory Pavilion: 80 g and 30 g packs')),('08-ivory-pavilion-scene',dict(ru='Ivory Pavilion: Предгорья, весна',
    uz='Ivory Pavilion: Togʻ etaklari, bahor',
    en='Ivory Pavilion: The foothills, spring'))),
 ('stop','Dusk Garden',dict(ru='Ховли, домашний двор',
    uz='Hovli',
    en='Hovli, the family courtyard'),
   dict(ru='Тёмный молочный шоколад. Вечерний чай под виноградником, последняя остановка пути.',
    uz='Toʻq sutli shokolad. Tok ostidagi kechki choy, yoʻlning soʻnggi bekati.',
    en='Dark milk chocolate. Evening tea under the grapevine, the last stop of the journey.'),
  ('09-dusk-garden',dict(ru='Dusk Garden: упаковки 80 и 30 г',
    uz='Dusk Garden: 80 va 30 g qutilar',
    en='Dusk Garden: 80 g and 30 g packs')),('09-dusk-garden-scene',dict(ru='Dusk Garden: Ховли, домашний двор',
    uz='Dusk Garden: Hovli',
    en='Dusk Garden: Hovli, the family courtyard'))),
 ('text',dict(ru='Два формата',
    uz='Ikki oʻlcham',
    en='Two formats'),
   dict(ru='Рамка логотипа, сцена, название и цвет у форматов общие. Пачка 30 г не уменьшена, а свёрстана заново, со своим кадром, полями и кеглями. Рисунок переходит через ребро на боковые стороны, и упаковка остаётся цельной с любого ракурса.',
    uz='Logotip ramkasi, manzara, nom va rang ikkala oʻlchamda ham bir xil. 30 g quti shunchaki kichraytirilmagan, u oʻz kadri, hoshiyalari va shrift oʻlchamlari bilan qaytadan sahifalangan. Rasm qirradan yon tomonlarga oʻtadi, shuning uchun quti har tomondan yaxlit koʻrinadi.',
    en='Both formats share the logo frame, scene, name and colour. The 30 g pack is not scaled down but laid out again, with its own crop, margins and type sizes. The drawing runs over the edge onto the sides, so the pack holds together from any angle.')),
 ('full','10-formats',dict(ru='Lapis Night: четыре стороны пачки 80 г и лицо пачки 30 г',
    uz='Lapis Night: 80 g qutining toʻrt tomoni va 30 g qutining old tomoni',
    en='Lapis Night: four sides of the 80 g pack and the front of the 30 g pack')),
 ]),
'club-flags':dict(dir='flags',
 t=dict(ru='Флаги спортивных клубов TMC Institute',
    uz='TMC Institute sport klublari bayroqlari',
    en='TMC Institute sports club flags'),
 d=dict(ru='Дизайн флагов Athletic Club и Running Club для TMC Institute: общая система, узор диагоналей и строй бегунов.',
    uz='TMC Institute uchun Athletic Club va Running Club bayroqlari dizayni: yagona tizim, diagonallar naqshi va yuguruvchilar safi.',
    en='Flag design for Athletic Club and Running Club at TMC Institute: one system, a pattern of diagonals and a line of runners.'),
 body=[
 ('full','01-cover',dict(ru='Флаги Athletic Club и Running Club на бетонной стене',
    uz='Beton devordagi Athletic Club va Running Club bayroqlari',
    en='Athletic Club and Running Club flags on a concrete wall')),
 ('duo',(dict(ru='Задача',
    uz='Vazifa',
    en='The task'),
   dict(ru='Сделать флаги 120 × 80 см для двух спортивных клубов института. Они должны читаться издалека, хорошо выглядеть на общих снимках и сразу показывать связь с TMC Institute.',
    uz='Institutning ikki sport klubi uchun 120 × 80 sm bayroqlar yaratish. Ular uzoqdan oʻqilishi, jamoaviy suratlarda yaxshi koʻrinishi va TMC Institute bilan bogʻliqligini darrov bildirishi kerak.',
    en='Design 120 × 80 cm flags for the institute’s two sports clubs. They have to read from a distance, look good in group photos and show the link to TMC Institute at once.')),
  (dict(ru='Решение',
    uz='Yechim',
    en='The solution'),
   dict(ru='Оба флага построены по одной схеме: фирменный бордовый, белый логотип института и крупное название клуба. Различает их графика: у Athletic Club это ритм диагоналей, у Running Club строй бегунов.',
    uz='Ikkala bayroq bir sxema asosida qurilgan: firma toʻq qizil rangi, institutning oq logotipi va klubning yirik nomi. Ularni grafika farqlaydi: Athletic Clubda diagonallar ritmi, Running Clubda yuguruvchilar safi.',
    en='Both flags share one structure: the brand crimson, the institute’s white logo and a large club name. Graphics tell them apart: a rhythm of diagonals for Athletic Club, a line of runners for Running Club.'))),
 ('pair',('02-athletic',dict(ru='Макет флага Athletic Club',
    uz='Athletic Club bayrogʻi maketi',
    en='Athletic Club flag artwork')),
  ('03-running',dict(ru='Макет флага Running Club',
    uz='Running Club bayrogʻi maketi',
    en='Running Club flag artwork'))),
 ('text',dict(ru='Одна система',
    uz='Yagona tizim',
    en='One system'),
   dict(ru='Название клуба набрано контрастной антиквой, а логотип института остаётся в своём гротеске. Так у клуба появляется собственный голос, а принадлежность к институту не теряется. Рядом флаги выглядят как одна команда.',
    uz='Klub nomi kontrastli antikva shriftida, institut logotipi esa oʻz groteskida qolgan. Shu tariqa klub oʻz ovoziga ega boʻladi, institutga tegishliligi esa yoʻqolmaydi. Yonma-yon bayroqlar bir jamoadek koʻrinadi.',
    en='The club name is set in a high-contrast serif, while the institute’s logo keeps its own sans. The club gains a voice of its own and still clearly belongs to the institute. Side by side, the flags look like one team.')),
 ('full','04-team',dict(ru='Команда TMC с двумя флагами на забеге в Ташкенте',
    uz='TMC jamoasi Toshkentdagi yugurishda ikki bayroq bilan',
    en='The TMC team with both flags at a race in Tashkent')),
 ('text',dict(ru='Running Club',
    uz='Running Club',
    en='Running Club'),
   dict(ru='Семь силуэтов выстроены в одну линию и движутся в сторону чтения. Фигуры разные, как и участники клуба, но темп у них общий. Гладкий фон оставляет рисунок чётким даже в складках ткани.',
    uz='Yetti siluet bir chiziqqa tizilgan va oʻqish yoʻnalishida harakatlanadi. Klub aʼzolari kabi figuralar ham har xil, ammo surʼat umumiy. Tekis fon rasmni mato burmalarida ham aniq saqlaydi.',
    en='Seven silhouettes form a single line and move in the reading direction. The figures differ, as the club’s members do, yet they share one pace. A plain ground keeps the drawing clear even in the folds of the fabric.')),
 ('full','05-running-team',dict(ru='Участники забега с медалями и флагом Running Club',
    uz='Medallar va Running Club bayrogʻi bilan yugurish ishtirokchilari',
    en='Runners with medals and the Running Club flag')),
 ('pair',('06-registan',dict(ru='Флаг Running Club на площади Регистан в Самарканде',
    uz='Samarqanddagi Registon maydonida Running Club bayrogʻi',
    en='The Running Club flag on Registan Square, Samarkand')),
  ('07-finish',dict(ru='Флаг Running Club на плечах участника',
    uz='Ishtirokchi yelkasidagi Running Club bayrogʻi',
    en='The Running Club flag on a participant’s shoulders'))),
 ('text',dict(ru='Athletic Club',
    uz='Athletic Club',
    en='Athletic Club'),
   dict(ru='Клуб объединяет разные виды спорта, поэтому вместо фигуры атлета здесь узор. Диагонали двух оттенков бордового сдвигаются от колонки к колонке и создают движение. Узор узнаётся, даже когда флаг сложен или накинут на плечи.',
    uz='Klub turli sport turlarini birlashtiradi, shuning uchun sportchi figurasi oʻrnida naqsh ishlatilgan. Toʻq qizil rangning ikki tusidagi diagonallar ustundan ustunga siljib, harakat hosil qiladi. Naqsh bayroq buklangan yoki yelkaga tashlangan boʻlsa ham taniladi.',
    en='The club brings different sports together, so a pattern stands in for any single athlete. Diagonals in two shades of crimson shift from column to column and create movement. The pattern stays recognisable even when the flag is folded or worn over the shoulders.')),
 ('full','08-volleyball',dict(ru='Волейбольная команда с флагом Athletic Club',
    uz='Athletic Club bayrogʻi bilan voleybol jamoasi',
    en='The volleyball team with the Athletic Club flag')),
 ('pair',('09-hyrox',dict(ru='Флаг Athletic Club на HYROX Simulation в Ташкенте',
    uz='Toshkentdagi HYROX Simulation musobaqasida Athletic Club bayrogʻi',
    en='The Athletic Club flag at HYROX Simulation in Tashkent')),
  ('10-cape',dict(ru='Флаг Athletic Club, накинутый на плечи',
    uz='Yelkaga tashlangan Athletic Club bayrogʻi',
    en='The Athletic Club flag worn over the shoulders'))),
 ('text',dict(ru='На снимках',
    uz='Suratlarda',
    en='In the photos'),
   dict(ru='Флаги показаны на соревнованиях и тренировках института. На части снимков новый дизайн представлен как визуализация.',
    uz='Bayroqlar institut musobaqalari va mashgʻulotlarida koʻrsatilgan. Ayrim suratlarda yangi dizayn vizualizatsiya sifatida berilgan.',
    en='The flags are shown at the institute’s competitions and training sessions. In some of the photos the new design is presented as a visualisation.')),
 ]),
'envelope':dict(dir='envelopes',
 t=dict(ru='Конверты TMC Institute',
    uz='TMC Institute konvertlari',
    en='TMC Institute envelopes'),
 d=dict(ru='Дизайн фирменных конвертов TMC Institute: бордовый и белый варианты в одной системе.',
    uz='TMC Institute firma konvertlari dizayni: bitta tizimdagi toʻq qizil va oq variantlar.',
    en='Branded envelope design for TMC Institute: crimson and white versions in one system.'),
 body=[
 ('full','01-cover-grid',dict(ru='Бордовые и белые конверты TMC Institute рядами, лицо и оборот',
    uz='Qator terilgan toʻq qizil va oq TMC Institute konvertlari, old va orqa tomoni',
    en='Rows of crimson and white TMC Institute envelopes, front and back')),
 ('duo',(dict(ru='Задача',
    uz='Vazifa',
    en='The task'),
   dict(ru='Разработать конверты для официальной корреспонденции института: приглашений, писем и документов. Они должны выглядеть статусно и быть узнаваемыми ещё до того, как их откроют.',
    uz='Institutning rasmiy yozishmalari, yaʼni taklifnomalar, xatlar va hujjatlar uchun konvertlar ishlab chiqish. Ular nufuzli koʻrinishi va ochilmasdan oldin ham tanilishi kerak.',
    en='Design envelopes for the institute’s official correspondence: invitations, letters and documents. They have to look authoritative and be recognised before they are opened.')),
  (dict(ru='Решение',
    uz='Yechim',
    en='The solution'),
   dict(ru='Два варианта в одной системе: бордовый с белой графикой и белый с цветным логотипом. Бордовый сразу заметен в стопке почты, белый звучит тише и официальнее. Формат, форма клапана и расположение контактов у них общие.',
    uz='Bitta tizimdagi ikki variant: oq grafikali toʻq qizil va rangli logotipli oq konvert. Toʻq qizil konvert pochta orasida darrov koʻzga tashlanadi, oq konvert esa vazminroq va rasmiyroq. Oʻlcham, qopqoq shakli va kontaktlar joylashuvi ikkalasida ham bir xil.',
    en='Two versions in one system: crimson with white graphics, and white with the full-colour logo. The crimson one stands out in a pile of post, the white one is quieter and more formal. They share the format, the flap shape and the position of the contacts.'))),
 ('pair',('02-long-shadow',dict(ru='Лицо и оборот бордового конверта с длинными тенями',
    uz='Toʻq qizil konvertning old va orqa tomoni, uzun soyalar bilan',
    en='Front and back of the crimson envelope with long shadows')),
  ('03-on-dark',dict(ru='Лицо и оборот белого конверта на тёмном фоне',
    uz='Toʻq fonda oq konvertning old va orqa tomoni',
    en='Front and back of the white envelope on a dark background'))),
 ('text',dict(ru='Бордовый конверт',
    uz='Toʻq qizil konvert',
    en='The crimson envelope'),
   dict(ru='На лицевой стороне логотип и строка With Compliments стоят по одной левой вертикали, у верхнего и нижнего края. Между ними остаётся свободное поле: оно держит спокойный тон и оставляет место для имени адресата.',
    uz='Old tomonda logotip va With Compliments yozuvi bitta chap vertikal boʻylab, yuqori va pastki chetda joylashgan. Ular orasida boʻsh maydon qoladi: u vazmin ohangni saqlaydi va qabul qiluvchi ismi uchun joy beradi.',
    en='On the front, the logo and the line With Compliments share one left-hand vertical, at the top and bottom edges. The empty field between them keeps the tone calm and leaves room for the recipient’s name.')),
 ('text',dict(ru='Оборот',
    uz='Orqa tomoni',
    en='The back'),
   dict(ru='Контакты собраны в компактный блок слева внизу, знак института уравновешивает его справа. Вся информация расположена ниже клапана, поэтому остаётся видна и на запечатанном конверте. Формат 220 × 110 мм подходит для листа А4, сложенного втрое.',
    uz='Kontaktlar chap pastda ixcham blokka yigʻilgan, oʻngda uni institut belgisi muvozanatlaydi. Barcha maʼlumot qopqoqdan pastda joylashgan, shuning uchun yopishtirilgan konvertda ham koʻrinib turadi. 220 × 110 mm oʻlcham uch buklangan A4 varaqqa mos.',
    en='Contacts form a compact block at the lower left, balanced by the institute’s emblem on the right. Everything sits below the flap, so it stays visible on a sealed envelope. The 220 × 110 mm format fits an A4 sheet folded in three.')),
 ('text',dict(ru='Белый конверт',
    uz='Oq konvert',
    en='The white envelope'),
   dict(ru='На лицевой стороне только логотип в официальных цветах, точно по центру. Без подписи и второго акцента знак работает как печать. На обороте контакты набраны тёмно-синим, а эмблема сохраняет фирменный бордовый.',
    uz='Old tomonda faqat rasmiy ranglardagi logotip, aynan markazda. Yozuvsiz va ikkinchi urgʻusiz belgi muhr kabi ishlaydi. Orqa tomonda kontaktlar toʻq koʻk rangda, emblema esa firma toʻq qizil rangini saqlaydi.',
    en='The front carries only the logo in its official colours, exactly centred. With no line of text and no second accent, the mark works like a seal. On the back the contacts are set in dark navy, while the emblem keeps the brand crimson.')),
 ])}
e=lambda t:html.escape(t).replace(' — ','\u00a0— ').replace(' × ','\u00a0×\u00a0')
def img(root,d,n,alt,sizes,first=False):
    w,h=SIZES[f'{d}/{n}']
    b=f'{root}img/{d}/{n}'
    return f'<img src="{b}-2000.webp" srcset="{b}-1000.webp 1000w, {b}-2000.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"'+(' fetchpriority="high">' if first else ' loading="lazy" decoding="async">')

def build():
    for slug,p in P.items():
      for l,u in UI.items():
        lp=LP[l]; root='../' if l=='ru' else '../../'
        home='../'; url=lambda x:U+LP[x]+slug+'/'
        out=[];first=True
        for b in p['body']:
            if b[0]=='text': out.append(f'<section class="txt"><h2>{e(b[1][l])}</h2><p>{e(b[2][l])}</p></section>'); continue
            if b[0]=='duo': out.append('<div class="duo">'+''.join(f'<section><h2>{e(h[l])}</h2><p>{e(t[l])}</p></section>' for h,t in b[1:])+'</div>'); continue
            if b[0]=='stop':
                (n1,a1),(n2,a2)=b[4:]
                out.append('<section class="stop"><div class="sp">'+img(root,p['dir'],n1,a1[l],'(max-width:640px) 100vw, 62vw')+img(root,p['dir'],n2,a2[l],'(max-width:640px) 100vw, 38vw')+f'</div><h2>{e(b[1])}</h2><p><b>{e(b[2][l])}.</b> {e(b[3][l])}</p></section>'); continue
            if b[0]=='pair': out.append('<div class="pair">'+''.join(img(root,p['dir'],n,a[l],'(max-width:640px) 100vw, 50vw') for n,a in b[1:])+'</div>'); continue
            out.append(f'<div class="{b[0]}">'+img(root,p['dir'],b[1],b[2][l],'100vw' if b[0]=='full' else '(max-width:900px) 100vw, 900px',first)+'</div>'); first=False
        client=p.get('tag','TMC Institute')
        more=''.join(f'<a class="tile" href="../{o}/">'+img(root,op['dir'],'thumbnail','','(max-width:760px) 100vw, 50vw')+f"<b>{e(op['t'][l])}</b></a>" for o,op in [x for x in reversed(P.items()) if x[0]!=slug][:2])
        title=f"{p['t'][l]} — {u['name']}"
        alt=''.join(f'<link rel="alternate" hreflang="{x}" href="{url(x)}">\n' for x in LP)
        langs=''.join(f'<a hreflang="{x}" href="{root}{LP[x]}{slug}/"'+(' aria-current="page"' if x==l else '')+f'>{x.upper()}</a>' for x in LP)
        doc=f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(p['d'][l])}">
<link rel="canonical" href="{url(l)}">
{alt}<link rel="alternate" hreflang="x-default" href="{url('ru')}">
<meta property="og:type" content="article">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(p['d'][l])}">
<meta property="og:url" content="{url(l)}">
<meta property="og:image" content="{U}img/{p['dir']}/og.jpg">
<meta property="og:locale" content="{u['loc']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{root}fonts/alegreya.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}project.css?v=3">
</head>
<body>
<header>
  <div class="bar">
    <a class="mark" href="{home}">{u['name']}</a>
    <nav><a href="{home}#works">{u['works']}</a><a href="{home}#services">{u['svc']}</a><a href="{home}#about">{u['about']}</a><a href="{home}#contact">{u['ct']}</a></nav>
    <div class="langs" role="group" aria-label="Language">{langs}</div>
  </div>
  <div class="tags"><a href="{home}#works">{u['tag']}</a><span>{client}</span></div>
</header>
<main>
<h1>{e(p['t'][l])}</h1>
{chr(10).join(out)}
<dl class="cred"><div><dt>{u['cl'] if 'cl' not in p else p['cl'][l]}</dt><dd>{client if 'cl' not in p else 'Uzbekistan by Design'}</dd></div><div><dt>{u['ds']}</dt><dd>{u['me']}</dd></div><div><dt>{u['yr']}</dt><dd>2026</dd></div></dl>
</main>
<aside class="more">
  <div class="mh"><h2>{u['more']}</h2><a href="{home}#works">{u['all']}</a></div>
  <div class="tiles">{more}</div>
</aside>
<a class="go" href="{home}#contact">{u['order']}</a>
<footer><span>© 2026 {u['name']}</span><span>{u['foot']}</span></footer>
</body>
</html>
'''
        os.makedirs(f'{ROOT}/{lp}{slug}',exist_ok=True)
        open(f'{ROOT}/{lp}{slug}/index.html','w',encoding='utf-8',newline='\n').write(doc)
