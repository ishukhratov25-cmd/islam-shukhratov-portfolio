"""Project pages (badges, business cards) in three languages. Texts and picture order live in P.

Called by build.py. Styles: project.css, pictures: img/, title font: fonts/ (Alegreya, SIL OFL 1.1).
"""
import html
import os
from pathlib import Path

ROOT = Path(__file__).parent
# width and height of every picture (file name without -2000.webp)
SIZES = {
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
            if b[0]=='pair': out.append('<div class="pair">'+''.join(img(root,p['dir'],n,a[l],'(max-width:640px) 100vw, 50vw') for n,a in b[1:])+'</div>'); continue
            out.append(f'<div class="{b[0]}">'+img(root,p['dir'],b[1],b[2][l],'100vw' if b[0]=='full' else '(max-width:900px) 100vw, 900px',first)+'</div>'); first=False
        o='business-cards' if slug=='badges' else 'badges'; op=P[o]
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
<link rel="stylesheet" href="{root}project.css?v=2">
</head>
<body>
<header>
  <div class="bar">
    <a class="mark" href="{home}">{u['name']}</a>
    <nav><a href="{home}#works">{u['works']}</a><a href="{home}#services">{u['svc']}</a><a href="{home}#about">{u['about']}</a><a href="{home}#contact">{u['ct']}</a></nav>
    <div class="langs" role="group" aria-label="Language">{langs}</div>
  </div>
  <div class="tags"><a href="{home}#works">{u['tag']}</a><span>TMC Institute</span></div>
</header>
<main>
<h1>{e(p['t'][l])}</h1>
{chr(10).join(out)}
<dl class="cred"><div><dt>{u['cl']}</dt><dd>TMC Institute</dd></div><div><dt>{u['ds']}</dt><dd>{u['me']}</dd></div><div><dt>{u['yr']}</dt><dd>2026</dd></div></dl>
</main>
<aside class="more">
  <div class="mh"><h2>{u['more']}</h2><a href="{home}#works">{u['all']}</a></div>
  <a class="tile" href="../{o}/">{img(root,op['dir'],'thumbnail','','(max-width:760px) 100vw, 50vw')}<b>{e(op['t'][l])}</b></a>
</aside>
<a class="go" href="{home}#contact">{u['order']}</a>
<footer><span>© 2026 {u['name']}</span><span>{u['foot']}</span></footer>
</body>
</html>
'''
        os.makedirs(f'{ROOT}/{lp}{slug}',exist_ok=True)
        open(f'{ROOT}/{lp}{slug}/index.html','w',encoding='utf-8',newline='\n').write(doc)
