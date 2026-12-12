# Zdroj textů Amway Výživa (CZ + SK) → spec-vyziva.json
# Zdravotní tvrzení jen schválená EU (nařízení 432/2012), u živin s ≥ 15 % RHP v denní dávce.
# nv/nu/v: 'auto' = doslovný výběr z textu výrobce (kea-vyziva.js), jinak vlastní HTML [cz, sk].
import json, os

S = []
def P(cz, sk):
    return ['<p>' + cz + '</p>', '<p>' + sk + '</p>']
def add(c, k, n, t, u, b, o, m, nv='auto', nu='auto', v=None, flag=None, forma=None):
    e = dict(c=c, k=k, n=n, t=t, u=u, bt='pv', b=b, nv=nv, nvt='davk', nu=nu, v=v or [['vyz', 'auto']], o=o, m=m)
    if flag: e['flag'] = flag
    if forma: e['forma'] = forma
    S.append(e)

# ---------- Vitaminy a minerální látky ----------
VC_U = ['<strong>Nutrilite™ Vitamin C Plus</strong> je doplněk stravy s 240 mg vitaminu C v jedné tabletě. Vitamin C pochází z kyseliny askorbové a z třešní acerola pěstovaných na farmách Nutrilite, doplňují ho koncentráty z citronu, mandarinky a grapefruitu. Tableta uvolňuje vitamin C postupně po dobu osmi hodin. Vitamin C přispívá k normální funkci imunitního systému.',
        '<strong>Nutrilite™ Vitamín C Plus</strong> je doplnok stravy s 240 mg vitamínu C v jednej tablete. Vitamín C pochádza z kyseliny askorbovej a z čerešní acerola pestovaných na farmách Nutrilite, dopĺňajú ho koncentráty z citróna, mandarínky a grapefruitu. Tableta uvoľňuje vitamín C postupne počas ôsmich hodín. Vitamín C prispieva k normálnej funkcii imunitného systému.']
VC_B = [['240 mg vitaminu C v 1 tabletě (300 % RHP)', 'Postupné uvolňování po dobu 8 hodin', 'Vitamin C přispívá k normální tvorbě kolagenu pro normální funkci kůže',
         'Vitamin C přispívá k ochraně buněk před oxidativním stresem', 'Bez umělých barviv, aromat a přidaných konzervačních látek', 'Neobsahuje složky živočišného původu'],
        ['240 mg vitamínu C v 1 tablete (300 % RVH)', 'Postupné uvoľňovanie počas 8 hodín', 'Vitamín C prispieva k normálnej tvorbe kolagénu pre normálnu funkciu kože',
         'Vitamín C prispieva k ochrane buniek pred oxidačným stresom', 'Bez umelých farbív, aróm a pridaných konzervačných látok', 'Neobsahuje zložky živočíšneho pôvodu']]
VC_T = ['Vitamin C s postupným uvolňováním po dobu 8 hodin', 'Vitamín C s postupným uvoľňovaním počas 8 hodín']
add('109741CS', 'imun', ['Amway Nutrilite Vitamin C Plus 60 tablet', 'Amway Nutrilite Vitamín C Plus 60 tabliet'], VC_T, VC_U, VC_B,
    ['Balení: 60 tablet', 'Balenie: 60 tabliet'],
    ['Nutrilite Vitamin C Plus – 240 mg vitaminu C z aceroly a kyseliny askorbové s postupným uvolňováním. 60 tablet, 1 tableta denně.',
     'Nutrilite Vitamín C Plus – 240 mg vitamínu C z aceroly a kyseliny askorbovej s postupným uvoľňovaním. 60 tabliet, 1 tableta denne.'], forma='tab')
add('109743CS', 'imun', ['Amway Nutrilite Vitamin C Plus rodinné balení 180 tablet', 'Amway Nutrilite Vitamín C Plus rodinné balenie 180 tabliet'], VC_T, VC_U, VC_B,
    ['Balení: 180 tablet', 'Balenie: 180 tabliet'],
    ['Nutrilite Vitamin C Plus v rodinném balení – 240 mg vitaminu C s postupným uvolňováním v 1 tabletě. 180 tablet.',
     'Nutrilite Vitamín C Plus v rodinnom balení – 240 mg vitamínu C s postupným uvoľňovaním v 1 tablete. 180 tabliet.'],
    nv=['<p>1 tableta denně.</p>', 'auto'],
    nu=['<p>Uchovávejte mimo dosah malých dětí. Výrobek není náhradou pestré stravy. Nepřekračujte doporučené denní dávkování. Láhev pevně zavírejte. Uchovávejte na chladném a suchém místě. Hlavní význam má pestrá a vyvážená strava a zdravý životní styl.</p>', 'auto'], forma='tab')
add('110178CZ', 'vit', ['Amway Nutrilite Vitamin B Plus 60 tablet', 'Amway Nutrilite Vitamín B Plus 60 tabliet'],
    ['Všech 8 vitaminů skupiny B v jedné tabletě', 'Všetkých 8 vitamínov skupiny B v jednej tablete'],
    ['<strong>Nutrilite™ Vitamin B Plus</strong> obsahuje v jedné tabletě 100 % referenční hodnoty příjmu všech osmi vitaminů skupiny B a k tomu prášek ze spiruliny. Dvouvrstvá tableta část vitaminů uvolní hned a zbytek postupně během osmi hodin. Vitaminy B6 a B12 přispívají ke snížení míry únavy a vyčerpání.',
     '<strong>Nutrilite™ Vitamín B Plus</strong> obsahuje v jednej tablete 100 % referenčnej hodnoty príjmu všetkých ôsmich vitamínov skupiny B a k tomu prášok zo spiruliny. Dvojvrstvová tableta časť vitamínov uvoľní hneď a zvyšok postupne počas ôsmich hodín. Vitamíny B6 a B12 prispievajú k zníženiu vyčerpania a únavy.'],
    [['B1, B2, niacin, kyselina pantothenová, B6, biotin, kyselina listová a B12 – každý 100 % RHP', 'Okamžité i postupné uvolňování po dobu 8 hodin',
      'Thiamin, riboflavin, niacin, vitamin B6, B12 a biotin přispívají k normálnímu energetickému metabolismu', 'Vitaminy B6 a B12 přispívají k normální funkci imunitního systému',
      'Kyselina pantothenová přispívá k normální duševní výkonnosti', 'S práškem ze spiruliny'],
     ['B1, B2, niacín, kyselina pantoténová, B6, biotín, kyselina listová a B12 – každý 100 % RVH', 'Okamžité aj postupné uvoľňovanie počas 8 hodín',
      'Tiamín, riboflavín, niacín, vitamín B6, B12 a biotín prispievajú k normálnemu energetickému metabolizmu', 'Vitamíny B6 a B12 prispievajú k normálnej funkcii imunitného systému',
      'Kyselina pantoténová prispieva k normálnej duševnej výkonnosti', 'S práškom zo spiruliny']],
    ['Balení: 60 tablet', 'Balenie: 60 tabliet'],
    ['Nutrilite Vitamin B Plus – všech 8 vitaminů skupiny B (100 % RHP) v jedné dvouvrstvé tabletě se spirulinou. 60 tablet.',
     'Nutrilite Vitamín B Plus – všetkých 8 vitamínov skupiny B (100 % RVH) v jednej dvojvrstvovej tablete so spirulinou. 60 tabliet.'],
    nv=['auto', '<p>1 tableta denne.</p>'], forma='tab')
add('119797CZ', 'vit', ['Amway Nutrilite Vitamin D 90 tablet', 'Amway Nutrilite Vitamín D 90 tabliet'],
    ['Vitamin D z kultivovaných kvasinek, jedna malá tableta denně', 'Vitamín D z kultivovaných kvasiniek, jedna malá tableta denne'],
    ['<strong>Nutrilite™ Vitamin D</strong> dodá v jedné malé tabletě 15 µg (600 IU) vitaminu D, tedy 300 % referenční hodnoty příjmu. Vitamin D pochází z kultivovaných kvasinek. Vitamin D přispívá k udržení normálního stavu kostí a k normální funkci imunitního systému.',
     '<strong>Nutrilite™ Vitamín D</strong> dodá v jednej malej tablete 15 µg (600 IU) vitamínu D, teda 300 % referenčnej hodnoty príjmu. Vitamín D pochádza z kultivovaných kvasiniek. Vitamín D prispieva k udržaniu normálneho stavu kostí a k normálnej funkcii imunitného systému.'],
    [['15 µg (600 IU) vitaminu D v 1 tabletě (300 % RHP)', 'Vitamin D z kultivovaných kvasinek', 'Vitamin D přispívá k normálnímu vstřebávání a využití vápníku a fosforu',
      'Vitamin D přispívá k udržení normální činnosti svalů', 'Malá tableta, která se snadno polyká', 'Bez umělých barviv, aromat a přidaných konzervačních látek'],
     ['15 µg (600 IU) vitamínu D v 1 tablete (300 % RVH)', 'Vitamín D z kultivovaných kvasiniek', 'Vitamín D prispieva k normálnemu vstrebávaniu a využitiu vápnika a fosforu',
      'Vitamín D prispieva k udržaniu normálnej funkcie svalov', 'Malá tableta, ktorá sa ľahko prehĺta', 'Bez umelých farbív, aróm a pridaných konzervačných látok']],
    ['Balení: 90 tablet', 'Balenie: 90 tabliet'],
    ['Nutrilite Vitamin D – 15 µg (600 IU) vitaminu D z kultivovaných kvasinek v jedné malé tabletě. 90 tablet na 90 dní.',
     'Nutrilite Vitamín D – 15 µg (600 IU) vitamínu D z kultivovaných kvasiniek v jednej malej tablete. 90 tabliet na 90 dní.'], forma='tab')
CMD_T = ['Vápník, hořčík a vitamin D v jedné tabletě', 'Vápnik, horčík a vitamín D v jednej tablete']
CMD_U = ['<strong>Nutrilite™ Cal Mag D Plus</strong> spojuje vápník, hořčík a vitamin D. Část vápníku pochází z kalcifikovaných mořských řas. Denní dávka tří tablet dodá 600 mg vápníku, 250 mg hořčíku a 10 µg vitaminu D. Vápník, hořčík a vitamin D přispívají k udržení normálního stavu kostí.',
         '<strong>Nutrilite™ Cal Mag D Plus</strong> spája vápnik, horčík a vitamín D. Časť vápnika pochádza z kalcifikovaných morských rias. Denná dávka troch tabliet dodá 600 mg vápnika, 250 mg horčíka a 10 µg vitamínu D. Vápnik, horčík a vitamín D prispievajú k udržaniu normálneho stavu kostí.']
CMD_B = [['Denní dávka (3 tablety): 600 mg vápníku (75 % RHP), 250 mg hořčíku (67 % RHP), 10 µg vitaminu D (200 % RHP)', 'S vápníkem z kalcifikovaných mořských řas',
          'Vitamin D přispívá k normálnímu vstřebávání a využití vápníku', 'Hořčík přispívá k normální činnosti svalů a nervové soustavy', 'Vápník přispívá k normální srážlivosti krve',
          'Úzké zaoblené tablety bez umělých barviv, aromat a přidaných konzervačních látek'],
         ['Denná dávka (3 tablety): 600 mg vápnika (75 % RVH), 250 mg horčíka (67 % RVH), 10 µg vitamínu D (200 % RVH)', 'S vápnikom z kalcifikovaných morských rias',
          'Vitamín D prispieva k normálnemu vstrebávaniu a využitiu vápnika', 'Horčík prispieva k normálnej činnosti svalov a nervovej sústavy', 'Vápnik prispieva k normálnej zrážanlivosti krvi',
          'Úzke zaoblené tablety bez umelých farbív, aróm a pridaných konzervačných látok']]
add('110606CS', 'vit', ['Amway Nutrilite Cal Mag D Plus 180 tablet', 'Amway Nutrilite Cal Mag D Plus 180 tabliet'], CMD_T, CMD_U, CMD_B,
    ['Balení: 180 tablet', 'Balenie: 180 tabliet'],
    ['Nutrilite Cal Mag D Plus – vápník, hořčík a vitamin D, část vápníku z mořských řas. 180 tablet na 60 dní.',
     'Nutrilite Cal Mag D Plus – vápnik, horčík a vitamín D, časť vápnika z morských rias. 180 tabliet na 60 dní.'], forma='tab')
add('110605CS', 'vit', ['Amway Nutrilite Cal Mag D Plus 90 tablet', 'Amway Nutrilite Cal Mag D Plus 90 tabliet'], CMD_T, CMD_U, CMD_B,
    ['Balení: 90 tablet', 'Balenie: 90 tabliet'],
    ['Nutrilite Cal Mag D Plus – vápník, hořčík a vitamin D, část vápníku z mořských řas. 90 tablet na 30 dní.',
     'Nutrilite Cal Mag D Plus – vápnik, horčík a vitamín D, časť vápnika z morských rias. 90 tabliet na 30 dní.'], forma='tab')
add('100295CS', 'vit', ['Amway Nutrilite Iron Folic Plus 120 tablet', 'Amway Nutrilite Iron Folic Plus 120 tabliet'],
    ['Železo ze dvou zdrojů s kyselinou listovou', 'Železo z dvoch zdrojov s kyselinou listovou'],
    ['<strong>Nutrilite™ Iron Folic Plus</strong> obsahuje železo ve dvou formách (fumarát a glukonát železnatý), kyselinu listovou a špenátový koncentrát Nutrilite. Jedna tableta dodá 10 mg železa a 150 µg kyseliny listové. Železo přispívá k normální tvorbě červených krvinek a hemoglobinu.',
     '<strong>Nutrilite™ Iron Folic Plus</strong> obsahuje železo v dvoch formách (fumarát a glukonát železnatý), kyselinu listovú a špenátový koncentrát Nutrilite. Jedna tableta dodá 10 mg železa a 150 µg kyseliny listovej. Železo prispieva k normálnej tvorbe červených krviniek a hemoglobínu.'],
    [['1 tableta: 10 mg železa (71 % RHP) a 150 µg kyseliny listové (75 % RHP)', 'Železo ve dvou formách – fumarát a glukonát železnatý',
      'Folát přispívá k růstu mateřských tkání během těhotenství', 'Železo a folát přispívají ke snížení míry únavy a vyčerpání', 'Se špenátovým koncentrátem Nutrilite',
      'Bez umělých sladidel, barviv, aromat a přidaných konzervačních látek'],
     ['1 tableta: 10 mg železa (71 % RVH) a 150 µg kyseliny listovej (75 % RVH)', 'Železo v dvoch formách – fumarát a glukonát železnatý',
      'Folát prispieva k rastu tkanív matky počas tehotenstva', 'Železo a folát prispievajú k zníženiu vyčerpania a únavy', 'So špenátovým koncentrátom Nutrilite',
      'Bez umelých sladidiel, farbív, aróm a pridaných konzervačných látok']],
    ['Balení: 120 tablet', 'Balenie: 120 tabliet'],
    ['Nutrilite Iron Folic Plus – železo ze dvou zdrojů, kyselina listová a špenátový koncentrát. 120 tablet.',
     'Nutrilite Iron Folic Plus – železo z dvoch zdrojov, kyselina listová a špenátový koncentrát. 120 tabliet.'], forma='tab')
add('100305CS', 'vit', ['Amway Nutrilite Biotin C Plus 90 tablet', 'Amway Nutrilite Biotin C Plus 90 tabliet'],
    ['Biotin, vitamin C a kolagen v jedné tabletě', 'Biotín, vitamín C a kolagén v jednej tablete'],
    ['<strong>Nutrilite™ Biotin C Plus</strong> obsahuje biotin, vitamin C, hydrolyzovaný kolagen, výtažek ze zrníček vinných hroznů a koncentrát z třešní acerola. Biotin přispívá k udržení normálního stavu vlasů a pokožky.',
     '<strong>Nutrilite™ Biotin C Plus</strong> obsahuje biotín, vitamín C, hydrolyzovaný kolagén, extrakt zo zrniečok hrozna a koncentrát z čerešní acerola. Biotín prispieva k udržaniu normálneho stavu vlasov a pokožky.'],
    [['1 tableta: 225 µg biotinu (450 % RHP), 30 mg vitaminu C (38 % RHP) a 250 mg kolagenu', 'Biotin přispívá k udržení normálního stavu vlasů',
      'Biotin přispívá k udržení normálního stavu pokožky', 'Vitamin C přispívá k normální tvorbě kolagenu pro normální funkci kůže',
      'S koncentrátem z aceroly a výtažkem ze zrníček vinných hroznů', 'Bez umělých barviv, aromat a přidaných konzervačních látek'],
     ['1 tableta: 225 µg biotínu (450 % RVH), 30 mg vitamínu C (38 % RVH) a 250 mg kolagénu', 'Biotín prispieva k udržaniu normálneho stavu vlasov',
      'Biotín prispieva k udržaniu normálneho stavu pokožky', 'Vitamín C prispieva k normálnej tvorbe kolagénu pre normálnu funkciu kože',
      'S koncentrátom z aceroly a extraktom zo zrniečok hrozna', 'Bez umelých farbív, aróm a pridaných konzervačných látok']],
    ['Balení: 90 tablet', 'Balenie: 90 tabliet'],
    ['Nutrilite Biotin C Plus – biotin, vitamin C a kolagen s acerolou a výtažkem z vinných hroznů. 90 tablet.',
     'Nutrilite Biotin C Plus – biotín, vitamín C a kolagén s acerolou a extraktom z hrozna. 90 tabliet.'], forma='tab')
add('A5847CS', 'deti', ['Amway Nutrilite Chewable Calcium Magnesium 80 tablet', 'Amway Nutrilite Chewable Calcium Magnesium 80 tabliet'],
    ['Žvýkací tablety s vápníkem a hořčíkem', 'Žuvacie tablety s vápnikom a horčíkom'],
    ['<strong>Nutrilite™ Chewable Calcium Magnesium</strong> jsou žvýkací tablety s vápníkem z ústřičných lastur a s hořčíkem. Dvě až tři tablety denně dodají 540–810 mg vápníku a 100–150 mg hořčíku. Vápník a hořčík přispívají k udržení normálního stavu kostí a zubů.',
     '<strong>Nutrilite™ Chewable Calcium Magnesium</strong> sú žuvacie tablety s vápnikom z ustricových lastúr a s horčíkom. Dve až tri tablety denne dodajú 540 – 810 mg vápnika a 100 – 150 mg horčíka. Vápnik a horčík prispievajú k udržaniu normálneho stavu kostí a zubov.'],
    [['2 tablety: 540 mg vápníku (68 % RHP) a 100 mg hořčíku (27 % RHP)', 'Vápník z ústřičných lastur', 'Hořčík přispívá k normální činnosti nervové soustavy a svalů',
      'Vápník přispívá k normální funkci trávicích enzymů', 'Pro děti, které už tablety umí správně rozžvýkat', 'Není určeno dětem do 3 let'],
     ['2 tablety: 540 mg vápnika (68 % RVH) a 100 mg horčíka (27 % RVH)', 'Vápnik z ustricových lastúr', 'Horčík prispieva k normálnej činnosti nervovej sústavy a svalov',
      'Vápnik prispieva k normálnej funkcii tráviacich enzýmov', 'Pre deti, ktoré už tablety vedia dobre rozžuť', 'Nevhodné pre deti do 3 rokov']],
    ['Balení: 80 tablet', 'Balenie: 80 tabliet'],
    ['Nutrilite Chewable Calcium Magnesium – žvýkací tablety s vápníkem z ústřičných lastur a hořčíkem pro děti od 3 let. 80 tablet.',
     'Nutrilite Chewable Calcium Magnesium – žuvacie tablety s vápnikom z ustricových lastúr a horčíkom pre deti od 3 rokov. 80 tabliet.'], forma='tab')
add('100930CS', 'deti', ['Amway Nutrilite Chewable Multivitamin 120 tablet', 'Amway Nutrilite Chewable Multivitamin 120 tabliet'],
    ['Žvýkací multivitamin s ovocnou příchutí pro děti od 4 let i dospělé', 'Žuvací multivitamín s ovocnou príchuťou pre deti od 4 rokov aj dospelých'],
    ['<strong>Nutrilite™ Chewable Multivitamin</strong> jsou žvýkací tablety s ovocnou příchutí, které obsahují 12 vitaminů a beta-karoten, vápník, železo a zinek a koncentrát z tropického ovoce (acerola, mučenka, ananas, plody kešu, guava). Vitamin C a zinek přispívají k normální funkci imunitního systému.',
     '<strong>Nutrilite™ Chewable Multivitamin</strong> sú žuvacie tablety s ovocnou príchuťou, ktoré obsahujú 12 vitamínov a betakarotén, vápnik, železo a zinok a koncentrát z tropického ovocia (acerola, mučenka, ananás, plody kešu, guava). Vitamín C a zinok prispievajú k normálnej funkcii imunitného systému.'],
    [['Denní dávka 2 tablety: vitamin D 5 µg (100 % RHP), biotin 50 µg (100 % RHP), vitamin C 47 mg (59 % RHP), zinek 5 mg (50 % RHP)',
      'Vitaminy B1, B2, B6, B12, niacin, kyselina pantothenová, kyselina listová, vitamin E a beta-karoten', 'Vitamin D přispívá k udržení normálního stavu kostí',
      'Železo přispívá k normální kognitivní funkci', 'Se směsí koncentrátu z tropického ovoce', 'Pro děti od 4 let, které tablety umí rozžvýkat, i pro dospělé'],
     ['Denná dávka 2 tablety: vitamín D 5 µg (100 % RVH), biotín 50 µg (100 % RVH), vitamín C 47 mg (59 % RVH), zinok 5 mg (50 % RVH)',
      'Vitamíny B1, B2, B6, B12, niacín, kyselina pantoténová, kyselina listová, vitamín E a betakarotén', 'Vitamín D prispieva k udržaniu normálneho stavu kostí',
      'Železo prispieva k normálnej kognitívnej funkcii', 'So zmesou koncentrátu z tropického ovocia', 'Pre deti od 4 rokov, ktoré tablety vedia rozžuť, aj pre dospelých']],
    ['Balení: 120 tablet', 'Balenie: 120 tabliet'],
    ['Nutrilite Chewable Multivitamin – žvýkací tablety s 12 vitaminy, vápníkem, železem, zinkem a tropickým ovocem pro děti od 4 let. 120 tablet.',
     'Nutrilite Chewable Multivitamin – žuvacie tablety s 12 vitamínmi, vápnikom, železom, zinkom a tropickým ovocím pre deti od 4 rokov. 120 tabliet.'], forma='tab')
DAILY_T = ['Vitaminy, minerální látky a rostlinné výtažky v jedné tabletě denně', 'Vitamíny, minerálne látky a rastlinné výťažky v jednej tablete denne']
DAILY_U = ['<strong>Nutrilite™ Daily</strong> je multivitaminový doplněk stravy s 12 vitaminy, 8 minerálními látkami, luteinem a výtažky z aceroly, bezinky a fialové mrkve. Stačí jedna tableta denně. Vitamin C, vitamin D, zinek a selen přispívají k normální funkci imunitního systému.',
           '<strong>Nutrilite™ Daily</strong> je multivitamínový doplnok stravy s 12 vitamínmi, 8 minerálnymi látkami, luteínom a výťažkami z aceroly, bazy a fialovej mrkvy. Stačí jedna tableta denne. Vitamín C, vitamín D, zinok a selén prispievajú k normálnej funkcii imunitného systému.']
DAILY_B = [['Vitaminy A, D, E, C a všech osm vitaminů skupiny B', 'Vápník, hořčík, železo, měď, zinek, mangan, jód a selen', 'Lutein z měsíčku a výtažky z aceroly, bezinky a fialové mrkve',
            'Vitaminy B2, B6, B12, C, železo a hořčík přispívají ke snížení míry únavy a vyčerpání', 'Vitamin A přispívá k udržení normálního stavu zraku', '1 tableta denně, nejlépe při jídle'],
           ['Vitamíny A, D, E, C a všetkých osem vitamínov skupiny B', 'Vápnik, horčík, železo, meď, zinok, mangán, jód a selén', 'Luteín z nechtíka a výťažky z aceroly, bazy a fialovej mrkvy',
            'Vitamíny B2, B6, B12, C, železo a horčík prispievajú k zníženiu vyčerpania a únavy', 'Vitamín A prispieva k udržaniu normálneho stavu zraku', '1 tableta denne, najlepšie s jedlom']]
DAILY_NU = ['<p>Uchovávejte mimo dosah malých dětí.</p><p>Doplňky stravy nejsou náhradou vyvážené a pestré stravy a zdravého životního stylu.</p><p>Nepřekračujte doporučené denní dávkování.</p><p>Uchovávejte těsně uzavřené.</p><p>Uchovávejte na chladném a suchém místě.</p>',
            '<p>Uchovávajte mimo dosahu malých detí.</p><p>Výživové doplnky sa nesmú používať ako náhrada vyváženej a rozmanitej stravy a zdravého životného štýlu.</p><p>Ustanovená denná dávka sa nesmie presiahnuť.</p><p>Uchovávajte tesne uzatvorené.</p><p>Skladujte na chladnom a suchom mieste.</p>']
DAILY_NV = ['auto', '<p>Dospelí užívajú jednu tabletu denne, najlepšie s jedlom.</p>']
add('125167CZ', 'vit', ['Amway Nutrilite Daily 90 tablet', 'Amway Nutrilite Daily 90 tabliet'], DAILY_T, DAILY_U, DAILY_B,
    ['Balení: 90 tablet', 'Balenie: 90 tabliet'],
    ['Nutrilite Daily – 12 vitaminů, 8 minerálních látek a rostlinné výtažky v jedné tabletě denně. 90 tablet na 90 dní.',
     'Nutrilite Daily – 12 vitamínov, 8 minerálnych látok a rastlinné výťažky v jednej tablete denne. 90 tabliet na 90 dní.'], nv=DAILY_NV, nu=DAILY_NU, forma='tab')
add('125166CZ', 'vit', ['Amway Nutrilite Daily 45 tablet', 'Amway Nutrilite Daily 45 tabliet'], DAILY_T, DAILY_U, DAILY_B,
    ['Balení: 45 tablet', 'Balenie: 45 tabliet'],
    ['Nutrilite Daily – 12 vitaminů, 8 minerálních látek a rostlinné výtažky v jedné tabletě denně. 45 tablet na 45 dní.',
     'Nutrilite Daily – 12 vitamínov, 8 minerálnych látok a rastlinné výťažky v jednej tablete denne. 45 tabliet na 45 dní.'], nv=DAILY_NV, nu=DAILY_NU, forma='tab')
add('121062D', 'sport', ['Amway XS Magnesium Sticks 30 sáčků', 'Amway XS Magnesium Sticks 30 vrecúšok'],
    ['Hořčík v granulích s citronovou příchutí, bez zapíjení', 'Horčík v granulách s citrónovou príchuťou, bez zapíjania'],
    ['<strong>XS™ Magnesium Sticks</strong> jsou sáčky s granulemi s citronovou příchutí, které se rozpustí přímo v ústech. Jeden sáček dodá 250 mg hořčíku. Hořčík přispívá k normální činnosti svalů a ke snížení míry únavy a vyčerpání.',
     '<strong>XS™ Magnesium Sticks</strong> sú vrecúška s granulami s citrónovou príchuťou, ktoré sa rozpustia priamo v ústach. Jedno vrecúško dodá 250 mg horčíka. Horčík prispieva k normálnej činnosti svalov a k zníženiu vyčerpania a únavy.'],
    [['1 sáček: 250 mg hořčíku (67 % RHP)', 'Hořčík přispívá k normální činnosti svalů', 'Hořčík přispívá k normální činnosti nervové soustavy',
      'Rozpouští se v ústech, bez zapíjení', 'Osvěžující citronová příchuť', '30 sáčků v balení'],
     ['1 vrecúško: 250 mg horčíka (67 % RVH)', 'Horčík prispieva k normálnej činnosti svalov', 'Horčík prispieva k normálnej činnosti nervovej sústavy',
      'Rozpúšťa sa v ústach, bez zapíjania', 'Osviežujúca citrónová príchuť', '30 vrecúšok v balení']],
    ['Balení: 30 sáčků', 'Balenie: 30 vrecúšok'],
    ['XS Magnesium Sticks – 250 mg hořčíku v sáčku, granule s citronovou příchutí bez zapíjení. 30 sáčků.',
     'XS Magnesium Sticks – 250 mg horčíka vo vrecúšku, granule s citrónovou príchuťou bez zapíjania. 30 vrecúšok.'],
    nv=P('Užívejte jeden sáček denně, v kteroukoli denní dobu.', 'Užívajte jedno vrecko XS Magnesium Sticks s horčíkom denne po cvičení.'), forma='sac')

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(S, open(os.path.join(here, 'spec-vyziva.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(S), 'výrobků')
