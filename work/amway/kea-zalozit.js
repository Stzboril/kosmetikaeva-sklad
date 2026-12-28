// KEA – založení výrobků Amway v administraci Shoptetu (spouští se na živé stránce /admin/…, kvůli shoptet.csrf.token).
// Data: IndexedDB ke_amway / 'domacnost' (popisy CZ/SK, fotky, sklad); nákupní ceny (cena z účtu) se předávají zvlášť – NEJSOU v repozitáři.
window.KEA = window.KEA || {};
(function (K) {
  const SABLONA = 9726;          // skrytý vzor (kopie je hned skrytá)
  const ZNACKA = 55;             // Amway
  // kategorie e-shopu: [výchozí, …další], Heureka, Zboží, filtry {idHodnoty: idParametru}
  const KOS = 1693, DOPL = 1687, DOM = 1690, PRANI = 1717, NADOBI_MYTI = 1720, KUCH_NADOBI = 1945, VODA = 1948;
  const K_ = {
    aplik:    { kat: [1741, DOM], heu: 465, zbo: 5478 },
    pumpa:    { kat: [1741, DOM], heu: 4940, zbo: 5478 },
    rozpras:  { kat: [1741, DOM], heu: 465, zbo: 6134 },
    koupelny: { kat: [1729, DOM], heu: 456, zbo: 9717, f: { 1279: 154 } },
    kuchyne:  { kat: [1723, DOM], heu: 456, zbo: 9711, f: { 1267: 154 } },
    okna:     { kat: [1726, DOM], heu: 461, zbo: 3727, f: { 1270: 154 } },
    univcist: { kat: [1738, DOM], heu: 466, zbo: 2879, f: { 1291: 154 } },
    rucni:    { kat: [1846, NADOBI_MYTI, DOM], heu: 469, zbo: 1932, f: { 1240: 154 } },
    dratenky: { kat: [1846, NADOBI_MYTI, DOM], heu: 471, zbo: 2863 },
    mycka:    { kat: [1849, NADOBI_MYTI, DOM], heu: 468, zbo: 2867, f: { 1240: 154 } },
    univprac: { kat: [1831, PRANI, DOM], heu: 6720, zbo: 1617, f: { 1111: 151 } },
    prasek:   { kat: [1831, PRANI, DOM], heu: 454, zbo: 1616, f: { 1111: 151 } },
    barevne:  { kat: [1828, PRANI, DOM], heu: 6720, zbo: 1617, f: { 1228: 151 } },
    jemne:    { kat: [1840, PRANI, DOM], heu: 6720, zbo: 1617, f: { 1225: 151, 1234: 154 } },
    miminka:  { kat: [1879, PRANI, DOM], heu: 6720, zbo: 1617, f: { 1312: 151 } },
    skvrny:   { kat: [1837, PRANI, DOM], heu: 453, zbo: 1614, f: { 1237: 154 } },
    belidlo:  { kat: [1822, PRANI, DOM], heu: 6967, zbo: 1614, f: { 1222: 151 } },
    avivaz:   { kat: [1834, PRANI, DOM], heu: 450, zbo: 1611, f: { 1234: 154 } },
    hrnec:    { kat: [KUCH_NADOBI, DOM], heu: 576, zbo: 649 },
    panev:    { kat: [KUCH_NADOBI, DOM], heu: 578, zbo: 654 },
    sada:     { kat: [KUCH_NADOBI, DOM], heu: 580, zbo: 2534 },
    poklice:  { kat: [KUCH_NADOBI, DOM], heu: 579, zbo: 2082 },
    dil:      { kat: [KUCH_NADOBI, DOM], heu: 578, zbo: 656 },
    chnapky:  { kat: [KUCH_NADOBI, DOM], heu: 522, zbo: 2194 },
    noze:     { kat: [KUCH_NADOBI, DOM], heu: 4306, zbo: 650 },
    espring:  { kat: [VODA, DOM], heu: 220, zbo: 5585 },
    filtr:    { kat: [VODA, DOM], heu: 6982, zbo: 1474 },
    vodadil:  { kat: [VODA, DOM], heu: 213, zbo: 1474 },
    lahev:    { kat: [VODA, DOM], heu: 2502, zbo: 1499 },
    // Osobní péče (Kosmetika 1693); filtr Pro koho: 1132 Unisex, 1255 Děti
    sampon:     { kat: [1786, KOS], heu: 1509, zbo: 342, f: { 1132: 157 } },
    samponlupy: { kat: [1786, KOS], heu: 1505, zbo: 342, f: { 1132: 157 } },
    kondic:     { kat: [1786, KOS], heu: 1502, zbo: 340, f: { 1132: 157 } },
    tonvypad:   { kat: [1786, KOS], heu: 1507, zbo: 2809, f: { 1132: 157 } },
    tonikum:    { kat: [1786, KOS], heu: 1510, zbo: 343, f: { 1132: 157 } },
    kura:       { kat: [1786, KOS], heu: 1510, zbo: 343, f: { 1132: 157 } },
    serum:      { kat: [1786, KOS], heu: 1510, zbo: 343, f: { 1132: 157 } },
    deo:        { kat: [1924, KOS], heu: 1486, zbo: 327, f: { 1132: 157 } },
    mleko:      { kat: [1924, KOS], heu: 1492, zbo: 333, f: { 1132: 157 } },
    nohy:       { kat: [1936, KOS], heu: 1489, zbo: 10388, f: { 1132: 157 } },
    ruce:       { kat: [1927, KOS], heu: 1490, zbo: 330, f: { 1132: 157 } },
    sprch:      { kat: [1804, KOS], heu: 1491, zbo: 332, f: { 1132: 157 } },
    rty:        { kat: [1921, KOS], heu: 4429, zbo: 313, f: { 1132: 157 } },
    mydlotuhe:  { kat: [1801, KOS], heu: 7503, zbo: 10334, f: { 1132: 157 } },
    mydlotek:   { kat: [1801, KOS], heu: 7521, zbo: 10340, f: { 1132: 157 } },
    opal:       { kat: [1780, KOS], heu: 1482, zbo: 10292, f: { 1132: 157 } },
    babygel:    { kat: [1774, 1804, KOS], heu: 4524, zbo: 9735, f: { 1255: 157 } },
    babymleko:  { kat: [1774, 1924, KOS], heu: 4529, zbo: 333, f: { 1255: 157 } },
    pasta:      { kat: [1768, KOS], heu: 1462, zbo: 2775, f: { 1132: 157 } },
    pastadeti:  { kat: [1768, 1774, KOS], heu: 1462, zbo: 2775, f: { 1255: 157 } },
    sprej:      { kat: [1768, KOS], heu: 1458, zbo: 4697, f: { 1132: 157 } },
    voda:       { kat: [1768, KOS], heu: 1459, zbo: 2771, f: { 1132: 157 } },
    nit:        { kat: [1768, KOS], heu: 1461, zbo: 2774, f: { 1132: 157 } },
    kartacek:   { kat: [1768, KOS], heu: 1460, zbo: 4542, f: { 1132: 157 } },
    elkart:     { kat: [1768, KOS], heu: 187, zbo: 205, f: { 1132: 157 } },
    hlavice:    { kat: [1768, KOS], heu: 2544, zbo: 4543, f: { 1132: 157 } },
    sadaust:    { kat: [1768, KOS], heu: 1448, zbo: 2828, f: { 1132: 157 } },
    // Krása – Artistry (Obličej 1921)
    krem:     { kat: [1921, KOS], heu: 1466, zbo: 315, f: { 1132: 157 } },
    spf:      { kat: [1921, KOS], heu: 1466, zbo: 315, f: { 1132: 157 } },
    spf50:    { kat: [1921, 1780, KOS], heu: 1482, zbo: 10292, f: { 1132: 157 } },
    gelprob:  { kat: [1921, KOS], heu: 1466, zbo: 315, f: { 1132: 157 } },
    gelpristroj: { kat: [1921, KOS], heu: 1466, zbo: 315, f: { 1132: 157 } },
    plserum:  { kat: [1921, KOS], heu: 1465, zbo: 317, f: { 1132: 157 } },
    ocni:     { kat: [1921, KOS], heu: 1475, zbo: 312, f: { 1132: 157 } },
    patch:    { kat: [1921, KOS], heu: 1475, zbo: 312, f: { 1132: 157 } },
    platyn:   { kat: [1921, KOS], heu: 1468, zbo: 318, f: { 1132: 157 } },
    maska:    { kat: [1921, KOS], heu: 1468, zbo: 318, f: { 1132: 157 } },
    micel:    { kat: [1921, KOS], heu: 1470, zbo: 2814, f: { 1132: 157 } },
    odlic:    { kat: [1921, KOS], heu: 1470, zbo: 2819, f: { 1132: 157 } },
    pena:     { kat: [1921, KOS], heu: 1470, zbo: 2816, f: { 1132: 157 } },
    tonik:    { kat: [1921, KOS], heu: 1470, zbo: 2815, f: { 1132: 157 } },
    plsprej:  { kat: [1921, KOS], heu: 1470, zbo: 2815, f: { 1132: 157 } },
    peeling:  { kat: [1921, KOS], heu: 1470, zbo: 2818, f: { 1132: 157 } },
    ubrousky: { kat: [1921, KOS], heu: 1470, zbo: 1786, f: { 1132: 157 } },
    olej:     { kat: [1921, KOS], heu: 1469, zbo: 2811, f: { 1132: 157 } },
    // Výživa (Doplňky stravy 1687 › Vitamíny a minerály 1708, Imunitní systém 1918, Sportovní výživa 1951, Kontrola hmotnosti 1954)
    vit:      { kat: [1708, DOPL], heu: 1544, zbo: 354, dph: 12 },
    imun:     { kat: [1918, 1708, DOPL], heu: 1544, zbo: 354, dph: 12 },
    dopl:     { kat: [DOPL], heu: 1544, zbo: 354, dph: 12 },
    kloub:    { kat: [DOPL], heu: 1544, zbo: 1647, dph: 12 },
    probio:   { kat: [DOPL], heu: 1544, zbo: 3749, dph: 12 },
    deti:     { kat: [1708, DOPL], heu: 1544, zbo: 354, dph: 12 },
    sportmin: { kat: [1951, 1708, DOPL], heu: 1544, zbo: 354, dph: 12 },
    sportost: { kat: [1951, DOPL], heu: 2035, zbo: 354, dph: 12 },
    protein:  { kat: [1951, DOPL], heu: 2036, zbo: 1649, dph: 12 },
    bar:      { kat: [1951, DOPL], heu: 3424, zbo: 1644, dph: 12 },
    shake:    { kat: [1951, DOPL], heu: 2036, zbo: 1654, dph: 12 },
    iont:     { kat: [1951, DOPL], heu: 2030, zbo: 1653, dph: 12 }
  };
  // kód → [typ, balení (množství, jednotka: ml|g|tableta|null), filtr Objem (id hodnoty) | null, text Objem/Hmotnost]
  const P = {
    EAD5101A: ['aplik'], '110487G': ['aplik', null, null, ['Objem', '500 ml']], '110483G': ['rozpras'], '103972': ['pumpa'], AD1560: ['pumpa'],
    '117078PC': ['koupelny', [500, 'ml'], 1174, ['Objem', '500 ml']], '117079PC': ['kuchyne', [500, 'ml'], 1174, ['Objem', '500 ml']],
    E0014E: ['kuchyne', [500, 'ml'], 1174, ['Objem', '500 ml']], '117080PC': ['okna', [500, 'ml'], 1174, ['Objem', '500 ml']],
    E0001PC: ['univcist', [1000, 'ml'], 1204, ['Objem', '1 l']], '110488PC': ['rucni', [1000, 'ml'], 1204, ['Objem', '1 l']],
    '110490E': ['dratenky', null, null, ['Balení', '4 ks']], '109867E': ['mycka', [60, 'tableta'], null, ['Balení', '60 tablet']],
    '110478PC': ['univprac', [4000, 'ml'], null, ['Objem', '4 l']], '109849P': ['prasek', [3000, 'g'], null, ['Hmotnost', '3 kg']],
    '124456P': ['barevne', [1000, 'ml'], 1204, ['Objem', '1 l']], '110479P': ['jemne', [1000, 'ml'], 1204, ['Objem', '1 l']],
    '120536PC': ['miminka', [1000, 'ml'], 1204, ['Objem', '1 l']], '110403E': ['skvrny', [400, 'ml'], null, ['Objem', '400 ml']],
    '124485E': ['belidlo', [1000, 'g'], null, ['Hmotnost', '1 kg']], '110480P': ['avivaz', [1000, 'ml'], 1204, ['Objem', '1 l']],
    '101088E': ['hrnec', null, null, ['Objem', '1 l']], '101085E': ['hrnec', null, null, ['Objem', '4 l']],
    '101082E': ['sada'], '101098CZ': ['sada', null, null, ['Balení', '27 dílů']], '101084E': ['sada'],
    '124694E': ['panev', null, null, ['Průměr', '24 cm']], '124695E': ['panev', null, null, ['Průměr', '28 cm']], '126669Z': ['panev', null, null, ['Průměr', '35 cm']],
    '401962Z': ['poklice', null, null, ['Průměr', '24 cm']], '401956Z': ['poklice', null, null, ['Průměr', '28 cm']], '400142': ['poklice', null, null, ['Balení', '3 ks']],
    '400136': ['dil'], '401954Z': ['dil'], '401955Z': ['dil'], '400135': ['dil'], '400137': ['dil'], '400141': ['dil'], '400520J': ['dil'],
    '126664': ['chnapky', null, null, ['Balení', '1 pár']], '102709E': ['noze', null, null, ['Balení', '5 nožů']],
    '122940W': ['espring'], '122941W': ['espring'], '100186E': ['filtr'], '122943E': ['filtr'], '127063E': ['filtr'],
    '125627E': ['vodadil'], '127064E': ['vodadil'], '127065E': ['vodadil'], WTI0420E: ['vodadil'], WTI0706Z: ['vodadil'], WTI0417Z: ['vodadil'],
    '102996P': ['vodadil'], WTI0426Z: ['vodadil'], WTI0423Z: ['vodadil'], WTI0421Z: ['vodadil'], '127068E': ['vodadil'], WTI1109E: ['vodadil'],
    '329780': ['lahev', [500, 'ml'], 1174, ['Objem', '500 ml']],
    // Osobní péče
    '125901D': ['opal', [100, 'ml'], 1147, ['Objem', '100 ml']],
    '126455P': ['sampon', [280, 'ml'], 1564, ['Objem', '280 ml']],
    '126456E': ['sampon', [750, 'ml'], 1261, ['Objem', '750 ml']],
    '126463P': ['samponlupy', [280, 'ml'], 1564, ['Objem', '280 ml']],
    '126464E': ['samponlupy', [750, 'ml'], 1261, ['Objem', '750 ml']],
    '126459P': ['kondic', [280, 'ml'], 1564, ['Objem', '280 ml']],
    '126636E': ['kondic', [750, 'ml'], 1261, ['Objem', '750 ml']],
    '126466D': ['tonvypad', [120, 'ml'], 1474, ['Objem', '120 ml']],
    '126457P': ['sampon', [280, 'ml'], 1564, ['Objem', '280 ml']],
    '126458E': ['sampon', [750, 'ml'], 1261, ['Objem', '750 ml']],
    '126308P': ['babygel', [400, 'ml'], 1168, ['Objem', '400 ml']],
    '126309P': ['babymleko', [400, 'ml'], 1168, ['Objem', '400 ml']],
    '126454P': ['kondic', [280, 'ml'], 1564, ['Objem', '280 ml']],
    '126635E': ['kondic', [750, 'ml'], 1261, ['Objem', '750 ml']],
    '126468D': ['tonikum', [100, 'ml'], 1147, ['Objem', '100 ml']],
    '126465D': ['kura', [250, 'ml'], 1156, ['Objem', '250 ml']],
    '126467D': ['serum', [100, 'ml'], 1147, ['Objem', '100 ml']],
    '126452P': ['sampon', [280, 'ml'], 1564, ['Objem', '280 ml']],
    '126453E': ['sampon', [750, 'ml'], 1261, ['Objem', '750 ml']],
    '125898W': ['deo', [200, 'ml'], 1138, ['Objem', '200 ml']],
    '125896P': ['deo', [100, 'ml'], 1147, ['Objem', '100 ml']],
    '125899D': ['nohy', [100, 'ml'], 1147, ['Objem', '100 ml']],
    '125902D': ['ruce', [75, 'ml'], 1153, ['Objem', '75 ml']],
    '125891P': ['mleko', [400, 'ml'], 1168, ['Objem', '400 ml']],
    '125892P': ['sprch', [400, 'ml'], 1168, ['Objem', '400 ml']],
    '125915E': ['sprch', [1000, 'ml'], 1204, ['Objem', '1000 ml']],
    '125893P': ['mleko', [400, 'ml'], 1168, ['Objem', '400 ml']],
    '126451P': ['kondic', [280, 'ml'], 1564, ['Objem', '280 ml']],
    '126634E': ['kondic', [750, 'ml'], 1261, ['Objem', '750 ml']],
    '126462P': ['kondic', [280, 'ml'], 1564, ['Objem', '280 ml']],
    '126449P': ['sampon', [280, 'ml'], 1564, ['Objem', '280 ml']],
    '126450E': ['sampon', [750, 'ml'], 1261, ['Objem', '750 ml']],
    '126460P': ['sampon', [280, 'ml'], 1564, ['Objem', '280 ml']],
    '126461E': ['sampon', [750, 'ml'], 1261, ['Objem', '750 ml']],
    '125900D': ['rty', [4, 'g'], null, ['Hmotnost', '4 g']],
    '125913E': ['mydlotuhe', [250, 'g'], null, ['Hmotnost', '250 g']],
    '125890P': ['sprch', [400, 'ml'], 1168, ['Objem', '400 ml']],
    '125914E': ['sprch', [1000, 'ml'], 1204, ['Objem', '1000 ml']],
    '120519D': ['pastadeti', [85, 'g'], null, ['Hmotnost', '85 g']],
    '124111P': ['sprej', [14, 'ml'], 1567, ['Objem', '14 ml']],
    '124112E': ['nit', null, null, ['Balení', '2 × 50 m']],
    '127706E': ['hlavice', null, null, ['Balení', '3 ks']],
    '317878': ['sadaust', null, null, ['Balení', '1 sada']],
    '124108E': ['voda', [72, 'ml'], 1570, ['Objem', '72 ml']],
    '124106E': ['pasta', [200, 'g'], null, ['Hmotnost', '200 g']],
    '124107E': ['pasta', [50, 'g'], null, ['Hmotnost', '50 g']],
    '325927': ['elkart', null, null, ['Balení', 'kartáček, hlavice, UV pouzdro']],
    '124109E': ['kartacek', null, null, ['Balení', '4 ks']],
    '124110E': ['kartacek', null, null, ['Balení', '4 ks']],
    '125897D': ['mydlotuhe', [900, 'g'], null, ['Balení', '6 × 150 g']],
    '125894CS': ['mydlotek', [250, 'ml'], 1156, ['Objem', '250 ml']],
    '126855E': ['mydlotek', [400, 'ml'], 1168, ['Objem', '400 ml']],
    // Výživa: [typ, balení, objem, text, další filtry {idHodnoty: idParametru}]
    '109741CS': ['imun', null, null, ['Balení', '60 tablet'], { 1132: 157, 1210: 169 }],
    '109743CS': ['imun', null, null, ['Balení', '180 tablet'], { 1132: 157, 1210: 169 }],
    '110178CZ': ['vit', null, null, ['Balení', '60 tablet'], { 1132: 157, 1210: 169 }],
    '119797CZ': ['vit', null, null, ['Balení', '90 tablet'], { 1132: 157, 1210: 169 }],
    '110606CS': ['vit', null, null, ['Balení', '180 tablet'], { 1132: 157, 1210: 169 }],
    '110605CS': ['vit', null, null, ['Balení', '90 tablet'], { 1132: 157, 1210: 169 }],
    '100295CS': ['vit', null, null, ['Balení', '120 tablet'], { 1132: 157, 1210: 169 }],
    '100305CS': ['vit', null, null, ['Balení', '90 tablet'], { 1132: 157, 1210: 169 }],
    'A5847CS': ['deti', null, null, ['Balení', '80 tablet'], { 1255: 157, 1210: 169 }],
    '100930CS': ['deti', null, null, ['Balení', '120 tablet'], { 1255: 157, 1210: 169 }],
    '125167CZ': ['vit', null, null, ['Balení', '90 tablet'], { 1132: 157, 1210: 169 }],
    '125166CZ': ['vit', null, null, ['Balení', '45 tablet'], { 1132: 157, 1210: 169 }],
    '121062D': ['sportmin', null, null, ['Balení', '30 sáčků'], { 1132: 157, 1471: 169 }],
    'A0191CS': ['dopl', null, null, ['Balení', '60 kapslí'], { 1132: 157, 1171: 169 }],
    '126132CS': ['dopl', null, null, ['Balení', '30 kapslí'], { 1132: 157, 1171: 169 }],
    '100280CS': ['dopl', null, null, ['Balení', '180 kapslí'], { 1132: 157, 1171: 169 }],
    '100296CS': ['dopl', null, null, ['Balení', '60 tablet'], { 1132: 157, 1210: 169 }],
    'A5986CS': ['dopl', null, null, ['Balení', '120 tablet'], { 1132: 157, 1210: 169 }],
    '109705CS': ['dopl', null, null, ['Balení', '120 tablet'], { 1132: 157, 1210: 169 }],
    'A8005CS': ['dopl', null, null, ['Balení', '100 kapslí'], { 1132: 157, 1171: 169 }],
    '100108CS': ['kloub', null, null, ['Balení', '150 kapslí'], { 1132: 157, 1171: 169 }],
    'A4042CS': ['vit', null, null, ['Balení', '110 tablet'], { 1132: 157, 1210: 169 }],
    '101831CZ': ['dopl', null, null, ['Balení', '60 tablet (46 g)'], { 1132: 157, 1210: 169 }],
    'A8004CS': ['dopl', null, null, ['Balení', '100 kapslí'], { 1135: 157, 1171: 169 }],
    '124321CS': ['vit', null, null, ['Balení', '60 kapslí'], { 1132: 157, 1171: 169 }],
    '101593CZ': ['sportost', null, null, ['Balení', '60 tablet'], { 1132: 157, 1210: 169 }],
    '122447CS': ['deti', null, null, ['Balení', '30 žvýkacích tablet (45 g)'], { 1255: 157, 1210: 169 }],
    '123046CZ': ['deti', null, null, ['Balení', '30 sáčků po 1 g'], { 1255: 157, 1471: 169 }],
    '128149CZ': ['dopl', null, null, ['Balení', '60 tablet (na 30 dní)'], { 1132: 157, 1210: 169 }],
    '128152CS': ['dopl', null, null, ['Balení', '30 sáčků (na 30 dní)'], { 1132: 157, 1471: 169 }],
    '128151CZ': ['dopl', null, null, ['Balení', '60 tablet (na 30 dní)'], { 1132: 157, 1210: 169 }],
    '127620CS': ['dopl', null, null, ['Balení', '60 kapslí (na 1 měsíc)'], { 1132: 157, 1171: 169 }],
    '128057CZ': ['vit', null, null, ['Balení', '30 tablet'], { 1117: 157, 1210: 169 }],
    '120571CZ': ['probio', null, null, ['Balení', '30 sáčků'], { 1132: 157, 1471: 169 }],
    '128195CZ': ['dopl', [177, 'g'], null, ['Balení', '177 g (na 30 dní)'], { 1132: 157, 1432: 169 }],
    '110415CS': ['protein', [450, 'g'], null, ['Hmotnost', '450 g'], { 1132: 157, 1432: 169 }],
    '121576CZ': ['vit', null, null, ['Balení', '186 tablet na 31 dní, krabička a 3 sáčky'], { 1132: 157, 1210: 169 }],
    '292409CZ': ['vit', null, null, ['Balení', '372 tablet na 2 × 31 dní, bez krabičky'], { 1132: 157, 1210: 169 }],
    '127731I': ['bar', null, null, ['Balení', '14 tyčinek × 50 g (700 g)'], { 1132: 157 }],
    '127730I': ['bar', null, null, ['Balení', '14 tyčinek × 50 g (700 g)'], { 1132: 157 }],
    '341520D': ['bar', null, null, ['Balení', '14 tyčinek × 50 g (700 g)'], { 1132: 157 }],
    '342765I': ['bar', null, null, ['Balení', '12 tyčinek × 50 g (600 g)'], { 1132: 157 }],
    '321579D': ['shake', null, null, ['Balení', '14 sáčků × 67,1 g (939 g)'], { 1132: 157, 1432: 169 }],
    '342052D': ['shake', null, null, ['Balení', '14 sáčků × 68,2 g'], { 1132: 157, 1432: 169 }],
    '121606D': ['protein', [700, 'g'], null, ['Hmotnost', '700 g'], { 1132: 157, 1432: 169 }],
    '126754CS': ['sportost', [219, 'g'], null, ['Hmotnost', '219 g'], { 1132: 157, 1432: 169 }],
    '128619CZ': ['sportost', [264, 'g'], null, ['Hmotnost', '264 g (60 porcí)'], { 1132: 157, 1432: 169 }],
    '121604D': ['iont', null, null, ['Balení', '15 sáčků × 25 g (375 g)'], { 1132: 157, 1471: 169 }],
    '121602D': ['sportost', null, null, ['Balení', '15 sáčků × 30 g (450 g)'], { 1132: 157, 1471: 169 }]
  };
  const UNIT = { ml: -10, g: -7, tableta: -18 };
  const slug = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/&/g, ' a ').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  K.cfg = code => { const p = P[code] || (K.PX || {})[code]; if (!p) return null; return { typ: p[0], ...K_[p[0]], bal: p[1] || null, objem: p[2] || null, text: p[3] || null, f2: p[4] || null }; };
  async function formular(url) {
    const h = await fetch(url).then(r => r.text());
    const f = new DOMParser().parseFromString(h, 'text/html');
    const form = f.querySelector('#main-form');
    if (!form) throw new Error('formulář nenalezen: ' + url);
    return { fd: new FormData(form), action: form.getAttribute('action') || url };
  }
  async function odeslat(action, fd) {
    fd.set('__csrf__', shoptet.csrf.token); fd.set('buttonAction', 'saveAndStay');
    const r = await fetch(action, { method: 'POST', body: fd, redirect: 'follow' });
    const t = await r.text();
    const err = (t.match(/class="[^"]*(?:msg-error|systemMessage--error)[^"]*"[^>]*>([\s\S]{0,400}?)<\/(?:div|p|span)/) || [])[1];
    return { url: r.url, err: err ? err.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim() : '' };
  }
  K.kopie = async function (nazev) {
    const fd = new FormData();
    fd.set('action', 'copy'); fd.set('title', nazev);
    for (const s of ['generalData', 'pricelist', 'stocks', 'categories', 'properties', 'advanced', 'heurekaSettings', 'zboziCzSettings', 'categoryPairing', 'globalSaleVat']) fd.set('settings[' + s + ']', 'on');
    fd.set('__csrf__', shoptet.csrf.token);
    const r = await fetch('/admin/zkopirovat-produkt/?productId=' + SABLONA, { method: 'POST', body: fd, redirect: 'follow' });
    const id = (r.url.match(/[?&]id=(\d+)/) || [])[1];
    if (!id) throw new Error('kopie se nepovedla: ' + r.url);
    return id;
  };
  // x = položka z payloadu (code, nazev, popis, meta, seo, fotky, skryt), ucet = cena z účtu (Kč s DPH), skladem = true/false
  // Pravidlo majitele 28. 12. 2026: každý výrobek musí mít VŽDY hmotnost (kg). S hmotností 0 pokladna nenabídne žádnou dopravu.
  K.hmotnost = function (x) {
    const h = Number(x.hmotnost);
    if (!(h > 0 && h <= 30)) throw new Error('chybí hmotnost v kg (x.hmotnost): ' + x.code + ' – výrobek se nezaloží');
    return h;
  };
  K.ulozCz = async function (id, x, ucet, skladem) {
    const c = K.cfg(x.code); if (!c) throw new Error('chybí nastavení ' + x.code);
    const { fd, action } = await formular('/admin/produkty-detail/?id=' + id + '&language=cs');
    if (fd.get('dataLanguage') !== 'cs') throw new Error('formulář není CZ');
    fd.set('name', x.nazev.cs); fd.set('indexName', slug(x.nazev.cs)); fd.set('shortDescription', ''); fd.set('description', x.popis.cs);
    fd.set('manufacturerId', String(ZNACKA)); fd.set('visibility', '0'); fd.set('code', x.code);
    fd.set('pricelistPrice[1]', String(Math.round(ucet * 1.15))); fd.set('standardPrice', ''); fd.set('purchasePrice', String(ucet).replace('.', ','));
    fd.set('actionPrice', ''); fd.set('actionFrom', ''); fd.set('actionUntil', '');
    if (c.dph === 12) { fd.set('pricelistVatRate[1]', '1:1'); fd.set('purchasePriceVatRate', '1:12'); } // doplňky stravy a potraviny 12 %
    fd.set('stocksAmount[1]', skladem ? '20' : '0'); fd.set('availabilityId', '-4');
    if (c.bal) { fd.set('packageAmount', String(c.bal[0])); fd.set('packageUnitId', String(UNIT[c.bal[1]])); fd.set('measureAmount', '100'); fd.set('measureUnitId', String(UNIT[c.bal[1]])); }
    else { fd.set('packageAmount', ''); fd.set('packageUnitId', ''); fd.set('measureAmount', ''); fd.set('measureUnitId', ''); }
    fd.set('ean', ''); fd.set('packageDimensions[weight]', String(K.hmotnost(x)).replace('.', ',')); fd.set('xmlFeedName', '');
    fd.set('seoTitle', x.seo.cs); fd.set('metaDescription', x.meta.cs);
    fd.set('heurekaCategory', String(c.heu)); fd.set('zboziCzCategory', String(c.zbo));
    fd.set('internalNote', 'Amway ' + x.code + ' – založeno ' + (K.DATUM || '12. 12. 2026') + ' (Claude), nákupní = cena z účtu Amway');
    fd.delete('pageId[]'); for (const k of c.kat) fd.append('pageId[]', String(k)); fd.set('defaultCategoryId', String(c.kat[0]));
    for (const k of [...fd.keys()]) if (/^informationParameterId/.test(k)) fd.delete(k);
    const f = { ...(c.f || {}), ...(c.f2 || {}) }; if (c.objem) f[c.objem] = 166;
    for (const [hid, pid] of Object.entries(f)) fd.set('informationParameterId[' + hid + ']', String(pid));
    for (const k of ['textPropertyName[]', 'textPropertyValue[]', 'textPropertyDescription[]', 'relatedProducts[]', 'alternativeProducts[]', 'productGifts[]']) fd.delete(k);
    const tp = []; if (c.text) tp.push(c.text); tp.push(['Výrobce', 'Amway']);
    for (const [n, v] of tp) { fd.append('textPropertyName[]', n); fd.append('textPropertyValue[]', v); fd.append('textPropertyDescription[]', ''); }
    return odeslat(action, fd);
  };
  K.ulozSk = async function (id, x) {
    const { fd, action } = await formular('/admin/produkty-detail/?id=' + id + '&language=sk');
    if (fd.get('dataLanguage') !== 'sk') throw new Error('formulář není SK');
    fd.set('name', x.nazev.sk); fd.set('shortDescription', ''); fd.set('description', x.popis.sk);
    fd.set('seoTitle', x.seo.sk); fd.set('metaDescription', x.meta.sk);
    return odeslat(action, fd);
  };
  K.kontrola = async function (id, x) {
    const out = {};
    for (const L of ['sk', 'cs']) {
      const { fd } = await formular('/admin/produkty-detail/?id=' + id + '&language=' + L);
      out[L] = { name: fd.get('name'), seo: fd.get('seoTitle'), desc: (fd.get('description') || '').length, code: fd.get('code'), cena: fd.get('pricelistPrice[1]'), hmotnost: parseFloat(String(fd.get('packageDimensions[weight]') || '0').replace(',', '.')), vis: fd.get('visibility'), kat: fd.getAll('pageId[]').join(','), def: fd.get('defaultCategoryId') };
    }
    out.ok = out.cs.name === x.nazev.cs && out.sk.name === x.nazev.sk && out.cs.seo === x.seo.cs && out.sk.seo === x.seo.sk && out.cs.code === x.code && out.cs.desc > 500 && out.sk.desc > 500 && out.cs.hmotnost === K.hmotnost(x);
    return out;
  };
  K.zalozit = async function (x, ucet, skladem) {
    K.hmotnost(x); // bez hmotnosti skončit dřív, než vznikne kopie
    const id = await K.kopie(x.nazev.cs);
    const cz = await K.ulozCz(id, x, ucet, skladem);
    const sk = await K.ulozSk(id, x);
    const k = await K.kontrola(id, x);
    return { code: x.code, id, cz: cz.err, sk: sk.err, ok: k.ok, k };
  };
  K.najdi = async function (code) {
    const t = await fetch('/admin/produkty/?f[code]=' + encodeURIComponent(code)).then(r => r.text());
    const d = new DOMParser().parseFromString(t, 'text/html');
    return [...d.querySelectorAll('tr')].filter(tr => tr.textContent.includes(code)).map(tr => (tr.querySelector('a[href*="produkty-detail"]') || {}).href).filter(Boolean).map(h => (h.match(/id=(\d+)/) || [])[1]);
  };
})(window.KEA);
