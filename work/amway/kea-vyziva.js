// KEA – Výživa: automatický výběr doslovných částí z textů Amway (CZ i SK) – složení/výživové údaje, dávkování, upozornění.
// Nepřebírá „Pro koho / Doporučené použití“ (obsahuje neschválená zdravotní tvrzení).
// Vstup: bloky z KEA.productBlocks (id, h, html). Výstup: {slozeni, davkovani, upozorneni} jako HTML + diagnostika.
window.KEA = window.KEA || {};
(function (K) {
  const norm = s => (s || '').replace(/ /g, ' ').replace(/\s+/g, ' ').trim();
  const LBL_DOS = /^(doporučen[éá] (denní )?dávkování|doporučené použití a dávkování|dávkování|způsob použití|použití|odporúčan[éá] (denné )?dávkovanie|odporúčané použitie a dávkovanie|dávkovanie|spôsob použitia|použitie)\s*:?$/i;
  const LBL_WARN = /^(upozornění|upozornenie|upozornenia|varování|důležité upozornění|dôležité upozornenie)\s*:?$/i;
  const LBL_ANY = /^[^.]{2,45}:?$/; // krátký řádek bez tečky = mezititulek
  const WARN_START = /^(uchováv(ej|aj)te (mimo|výrobok|výrobek)|nepřekračujte|neprekračujte|výrobek není náhradou|výrobok nie je náhradou|doplňky stravy nejsou|doplnky stravy nie sú|doplněk stravy není|doplnok stravy nie je|nevhodné pro|nevhodné pre|není vhodné|nie je vhodné|není určeno|nie je určen)/i;
  const WARN_ANY = /(mimo dosah|náhradou pestré|náhradou pestrej|nepřekračujte|neprekračujte|nevhodné pro|nevhodné pre|těhotn|tehotn|kojící|dojčiac|poraďte se s lékařem|poraďte sa s lekárom|po poradě s lékařem|po porade s lekárom|chladném a suchém|chladnom a suchom|pevně zavírejte|pevne zatvárajte|hlavní význam má|hlavný význam má|obsahuje kofein|obsahuje kofeín|zvýšený obsah kofeinu|zvýšený obsah kofeínu|alergen)/i;
  const DOS_START = /^(užívejte|užívajte|užívat|užívať|doporučen[éá] dávk|odporúčan[éá] dávk|dávkování:|dávkovanie:|\d+(,\d+)? ?(tablet|kapsl|sáč|tyčin|odměr|odmerk|lžič|lyžič|g |ml)|1x|2x|1 ?×|2 ?×|(jedn[uae]|jeden|jedno|dvě|dve|tři|tri) (tablet|kapsl|sáč|vrec|odměr|odmer|tyčin|želé|porc|denně|denne)|rozmíchejte|rozmiešajte|smíchejte|zmiešajte|nasypte|vsypte|přidejte|pridajte|dospělí|dospelí|děti|deti)/i;
  const CLAIM = /(přispív|prispiev|podporuj|podporu |pomáhá|pomáha|posiluj|posilň|chrání|chráni|imunit|antioxida|volným radik|voľným radik)/i;
  const isComp = b => b.id[0] !== 'o' && /(slož|zlož|výživov|výživn|nutričn|obsah živin)/i.test(b.h || '');
  function items(blocks) {
    const out = [];
    for (const b of blocks) {
      const root = new DOMParser().parseFromString('<div>' + b.html + '</div>', 'text/html').body.firstChild;
      [...root.children].forEach((e, i) => {
        if (e.tagName === 'UL' || e.tagName === 'OL') {
          [...e.children].forEach((li, j) => out.push({ b: b.id, h: b.h, i: i + '.' + j, tag: 'LI', text: norm(li.textContent), html: '<p>' + li.innerHTML + '</p>' }));
        } else out.push({ b: b.id, h: b.h, i: String(i), tag: e.tagName, text: norm(e.textContent), html: e.outerHTML });
      });
    }
    return out;
  }
  // rozdělí položku „Doporučené dávkování: 1 tableta denně“ na štítek a text
  function splitLabel(t) {
    const m = t.match(/^(doporučen[éá] (denní )?dávkování|odporúčan[éá] (denné )?dávkovanie|dávkování|dávkovanie|upozornění|upozornenie)\s*:\s*(.+)$/i);
    return m ? [m[1], m[4]] : null;
  }
  K.vyziva = function (blocks) {
    const it = items(blocks);
    const res = { slozeni: [], davkovani: [], upozorneni: [], pozn: [] };
    // 1) složení + výživové údaje
    const compBlocks = new Set();
    for (const b of blocks) {
      const hasTab = /<table/i.test(b.html), hasSlo = /(SLOŽENÍ|ZLOŽENIE|Složení:|Zloženie:)/.test(b.html);
      if (b.id[0] !== 'o' && (isComp(b) || hasTab || hasSlo)) compBlocks.add(b.id);
    }
    // 2) dávkování a upozornění
    let mode = null;
    for (const x of it) {
      const t = x.text;
      if (!t) continue;
      if (LBL_DOS.test(t)) { mode = 'dos'; x.used = 1; continue; }
      if (LBL_WARN.test(t)) { mode = 'warn'; x.used = 1; continue; }
      const sl = splitLabel(t);
      if (sl) { mode = /upozorn/i.test(sl[0]) ? 'warn' : 'dos'; res[mode === 'dos' ? 'davkovani' : 'upozorneni'].push('<p>' + sl[1].replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</p>'); x.used = 1; continue; }
      if (compBlocks.has(x.b) && x.tag !== 'LI' && !WARN_START.test(t)) { mode = null; continue; }
      if (WARN_START.test(t)) { mode = 'warn'; }
      if (mode === 'dos' && LBL_ANY.test(t) && !DOS_START.test(t) && !WARN_ANY.test(t)) { mode = null; continue; }
      if (mode === 'dos' && WARN_START.test(t)) mode = 'warn';
      if (!mode && DOS_START.test(t) && t.length < 400 && !CLAIM.test(t)) mode = 'dos1';
      if (mode === 'dos' || mode === 'dos1') { res.davkovani.push(x.html); x.used = 1; if (mode === 'dos1') mode = null; continue; }
      if (mode === 'warn') {
        if (LBL_ANY.test(t) && !WARN_ANY.test(t)) { mode = null; continue; }
        if (CLAIM.test(t) && !WARN_ANY.test(t)) { res.pozn.push('tvrzení v upozornění vynecháno: ' + t.slice(0, 80)); continue; }
        res.upozorneni.push(x.html); x.used = 1; continue;
      }
    }
    for (const b of blocks) if (compBlocks.has(b.id)) {
      const root = new DOMParser().parseFromString('<div>' + b.html + '</div>', 'text/html').body.firstChild;
      for (const e of [...root.children]) {
        const t = norm(e.textContent);
        if (WARN_START.test(t) || LBL_DOS.test(t) || LBL_WARN.test(t) || splitLabel(t)) continue;
        if (e.tagName !== 'TABLE' && CLAIM.test(t) && !/^(SLOŽENÍ|ZLOŽENIE|PRÍSADY|SLOŽKY|ZLOŽKY|\*)/i.test(t) && (t.match(/,/g) || []).length < 5) { res.pozn.push('tvrzení ve složení vynecháno: ' + t.slice(0, 80)); continue; }
        if (res.davkovani.includes(e.outerHTML) || res.upozorneni.includes(e.outerHTML)) continue;
        res.slozeni.push(e.outerHTML);
      }
    }
    return { slozeni: res.slozeni.join(''), davkovani: res.davkovani.join(''), upozorneni: res.upozorneni.join(''), pozn: res.pozn };
  };
})(window.KEA);
