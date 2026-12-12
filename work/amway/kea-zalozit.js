// KEA – založení výrobků Amway v administraci Shoptetu (spouští se na živé stránce /admin/…, kvůli shoptet.csrf.token).
// Data: IndexedDB ke_amway / 'domacnost' (popisy CZ/SK, fotky, sklad); nákupní ceny (cena z účtu) se předávají zvlášť – NEJSOU v repozitáři.
window.KEA = window.KEA || {};
(function (K) {
  const SABLONA = 9726;          // skrytý vzor (kopie je hned skrytá)
  const ZNACKA = 55;             // Amway
  // kategorie e-shopu: [výchozí, …další], Heureka, Zboží, filtry {idHodnoty: idParametru}
  const DOM = 1690, PRANI = 1717, NADOBI_MYTI = 1720, KUCH_NADOBI = 1945, VODA = 1948;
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
    lahev:    { kat: [VODA, DOM], heu: 2502, zbo: 1499 }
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
    '329780': ['lahev', [500, 'ml'], 1174, ['Objem', '500 ml']]
  };
  const UNIT = { ml: -10, g: -7, tableta: -18 };
  const slug = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/&/g, ' a ').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  K.cfg = code => { const p = P[code]; if (!p) return null; return { typ: p[0], ...K_[p[0]], bal: p[1] || null, objem: p[2] || null, text: p[3] || null }; };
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
  K.ulozCz = async function (id, x, ucet, skladem) {
    const c = K.cfg(x.code); if (!c) throw new Error('chybí nastavení ' + x.code);
    const { fd, action } = await formular('/admin/produkty-detail/?id=' + id + '&language=cs');
    if (fd.get('dataLanguage') !== 'cs') throw new Error('formulář není CZ');
    fd.set('name', x.nazev.cs); fd.set('indexName', slug(x.nazev.cs)); fd.set('shortDescription', ''); fd.set('description', x.popis.cs);
    fd.set('manufacturerId', String(ZNACKA)); fd.set('visibility', '0'); fd.set('code', x.code);
    fd.set('pricelistPrice[1]', String(Math.round(ucet * 1.15))); fd.set('standardPrice', ''); fd.set('purchasePrice', String(ucet).replace('.', ','));
    fd.set('actionPrice', ''); fd.set('actionFrom', ''); fd.set('actionUntil', '');
    fd.set('stocksAmount[1]', skladem ? '20' : '0'); fd.set('availabilityId', '-4');
    if (c.bal) { fd.set('packageAmount', String(c.bal[0])); fd.set('packageUnitId', String(UNIT[c.bal[1]])); fd.set('measureAmount', '100'); fd.set('measureUnitId', String(UNIT[c.bal[1]])); }
    else { fd.set('packageAmount', ''); fd.set('packageUnitId', ''); fd.set('measureAmount', ''); fd.set('measureUnitId', ''); }
    fd.set('ean', ''); fd.set('packageDimensions[weight]', ''); fd.set('xmlFeedName', '');
    fd.set('seoTitle', x.seo.cs); fd.set('metaDescription', x.meta.cs);
    fd.set('heurekaCategory', String(c.heu)); fd.set('zboziCzCategory', String(c.zbo));
    fd.set('internalNote', 'Amway ' + x.code + ' – založeno 12. 12. 2026 (Claude), nákupní = cena z účtu Amway');
    fd.delete('pageId[]'); for (const k of c.kat) fd.append('pageId[]', String(k)); fd.set('defaultCategoryId', String(c.kat[0]));
    for (const k of [...fd.keys()]) if (/^informationParameterId/.test(k)) fd.delete(k);
    const f = { ...(c.f || {}) }; if (c.objem) f[c.objem] = 166;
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
      out[L] = { name: fd.get('name'), seo: fd.get('seoTitle'), desc: (fd.get('description') || '').length, code: fd.get('code'), cena: fd.get('pricelistPrice[1]'), vis: fd.get('visibility'), kat: fd.getAll('pageId[]').join(','), def: fd.get('defaultCategoryId') };
    }
    out.ok = out.cs.name === x.nazev.cs && out.sk.name === x.nazev.sk && out.cs.seo === x.seo.cs && out.sk.seo === x.seo.sk && out.cs.code === x.code && out.cs.desc > 500 && out.sk.desc > 500;
    return out;
  };
  K.zalozit = async function (x, ucet, skladem) {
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
