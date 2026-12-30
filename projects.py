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
 d=dict(ru='Бейджи для приёмной комиссии и гостей института TMC: полоски носят сотрудники, Мерлион — гости.',
        uz='TMC instituti qabul komissiyasi va mehmonlari uchun beyjlar: yoʻl-yoʻl naqsh — xodimlarniki, Merlion — mehmonlarniki.',
        en='Badges for the admission staff and visitors of TMC Institute: stripes for staff, the Merlion for visitors.'),
 body=[
 ('full','01-cover',dict(ru='Бейдж сотрудника и бейдж гостя на малиновой стене',uz='Toʻq qizil devorda xodim va mehmon beyjlari',en='Staff badge and visitor badge on a crimson wall')),
 ('text',dict(ru='В приёмной комиссии института TMC важно сразу понять, к кому подойти с вопросом. Поэтому сотрудники носят полоски, а гости — Мерлиона.',
              uz='TMC instituti qabul komissiyasida savol bilan kimga murojaat qilishni darrov bilish muhim. Shuning uchun xodimlar yoʻl-yoʻl beyj, mehmonlar esa Merlion tasvirli beyj taqadi.',
              en='At the TMC Institute admission office you need to see at once whom to ask. So staff wear stripes, and visitors wear the Merlion.')),
 ('full','02-artwork',dict(ru='Макеты четырёх сторон двух бейджей, 80 × 110 мм',uz='Ikki beyjning toʻrt tomoni maketi, 80 × 110 mm',en='Artwork for the four sides of the two badges, 80 × 110 mm')),
 ('text',dict(ru='На обороте бейджа сотрудника оставлено белое поле: имя пишут маркером от руки.',
              uz='Xodim beyjining orqasida oq joy qoldirilgan: ism marker bilan qoʻlda yoziladi.',
              en='The back of the staff badge has a white field, where the name is written by hand with a marker.')),
 ('pair',('03-staff-front-back',dict(ru='Лицо и оборот бейджа сотрудника с именем Abror',uz='Xodim beyjining old va orqa tomoni, Abror ismi bilan',en='Front and back of the staff badge with the name Abror')),
         ('05-staff-table',dict(ru='Бейдж сотрудника свисает с деревянного стола',uz='Yogʻoch stoldan osilib turgan xodim beyji',en='Staff badge hanging from a wooden table'))),
 ('full','06-system',dict(ru='Система: полоски — сотрудники, Мерлион — гости, фирменные цвета',uz='Tizim: yoʻl-yoʻl naqsh — xodimlar, Merlion — mehmonlar, brend ranglari',en='The system: stripes mean staff, the Merlion means visitor, brand colours')),
 ('pair',('04-staff-worn',dict(ru='Бейдж сотрудника на ленте с логотипом',uz='Logotipli tasmadagi xodim beyji',en='Staff badge worn on a logo lanyard')),
         ('08-visitor-coffee',dict(ru='Гость с бейджем и стаканом кофе',uz='Beyj taqqan va qahva ushlagan mehmon',en='Visitor with a badge and a cup of coffee'))),
 ('text',dict(ru='Гость получает на память рисунок кампуса: на обороте — здание института и фонтан с Мерлионом.',
              uz='Mehmon beyjining orqasida kampus chizilgan: institut binosi va Merlionli favvora.',
              en='The back of the visitor badge is a drawing of the campus: the institute building and the Merlion fountain.')),
 ('pair',('07-visitor-reception',dict(ru='Две стороны гостевого бейджа на стойке',uz='Qabulxona stolida mehmon beyjining ikki tomoni',en='Both sides of the visitor badge on a reception desk')),
         ('09-visitor-closeup',dict(ru='Оборот гостевого бейджа крупно',uz='Mehmon beyjining orqa tomoni yaqindan',en='Close-up of the back of the visitor badge'))),
 ]),
'business-cards':dict(dir='cards',
 t=dict(ru='Визитки TMC Institute',uz='TMC Institute tashrif qogʻozlari',en='TMC Institute business cards'),
 d=dict(ru='Визитки для руководства института TMC: чёрная — ректору, белая — проректору.',
        uz='TMC instituti rahbariyati uchun tashrif qogʻozlari: qorasi — rektorga, oqi — prorektorga.',
        en='Business cards for the leadership of TMC Institute: black for the rector, white for the vice rector.'),
 body=[
 ('full','01-cover-grid',dict(ru='Чёрные и белые визитки TMC Institute рядами на малиновом фоне',uz='Toʻq qizil fonda qator terilgan qora va oq tashrif qogʻozlari',en='Rows of black and white TMC Institute cards on crimson')),
 ('text',dict(ru='Две визитки для руководства института TMC. Чёрная — ректору, белая — проректору.',
              uz='TMC instituti rahbariyati uchun ikkita tashrif qogʻozi. Qorasi — rektorga, oqi — prorektorga.',
              en='Two business cards for the leadership of TMC Institute. Black for the rector, white for the vice rector.')),
 ('one','02-crimson-glove',dict(ru='Чёрная визитка ректора в руке в малиновой перчатке',uz='Toʻq qizil qoʻlqopli qoʻlda rektorning qora tashrif qogʻozi',en='The rector’s black card held in a crimson glove')),
 ('text',dict(ru='На чёрной — только мелкий набор и много пустого места. На белой рядом с контактами стоит крупный малиновый знак института.',
              uz='Qorasida faqat mayda matn va koʻp boʻsh joy. Oqida kontaktlar yonida institutning yirik toʻq qizil belgisi turadi.',
              en='The black card is only small type and a lot of empty space. On the white one, the institute’s large crimson emblem stands beside the contacts.')),
 ('pair',('03-two-stacks',dict(ru='Две стопки визиток, чёрная и белая',uz='Qora va oq tashrif qogʻozlarining ikki taxlami',en='Two stacks of cards, black and white')),
         ('05-long-shadow',dict(ru='Белая и чёрная визитки с длинными тенями',uz='Uzun soyali oq va qora tashrif qogʻozlari',en='White and black cards with long shadows'))),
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
            if b[0]=='text': out.append(f'<p class="txt">{e(b[1][l])}</p>'); continue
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
<link rel="stylesheet" href="{root}project.css">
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
