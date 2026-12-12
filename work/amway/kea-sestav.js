// KEA – sestavení popisů Amway pro KosmetikaEva.eu (CZ + SK) ze spec-*.json a bloků z amway.cz / amway.sk.
// Volání: KEA.sestav(spec, cz, sk) → [{code, alias, nazev:{cs,sk}, popis:{cs,sk}, meta:{cs,sk}, seo:{cs,sk}, cena, fotky, kat, skryt, flag}]
//  cz[code] = {alias, price, images:[url…], blocks:[{id,html}]}, sk[code] = {blocks:[{id,html}]}
window.KEA = window.KEA || {};
(function (K) {
  const T = {
    pv: ['Přednosti a vlastnosti', 'Prednosti a vlastnosti'],
    navod: ['Návod k použití', 'Návod na použitie'],
    slozeni: ['Složení', 'Zloženie'],
    nebezp: ['Upozornění na nebezpečí', 'Upozornenie na nebezpečenstvo'],
    upoz: ['Upozornění', 'Upozornenie'],
    obsah: ['Obsah balení', 'Obsah balenia'],
    vlast: ['Podrobnosti', 'Podrobnosti'],
    tech: ['Technické údaje', 'Technické údaje'],
    davk: ['Dávkování a použití', 'Dávkovanie a použitie'],
    vyz: ['Složení a výživové údaje', 'Zloženie a výživové údaje']
  };
  const H3 = ['Detailní popis produktu', 'Podrobný popis'];
  const DISTR = ['<strong>Distributor:</strong> Amway Česká republika a Slovensko s.r.o., Jankovcova 1596/14a, 170 00 Praha 7 - Holešovice', '<strong>Distribútor:</strong> Amway Česká republika a Slovensko s.r.o., Jankovcova 1596/14a, 170 00 Praha 7 - Holešovice, Česká republika'];
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const det = (title, inner) => '<details><summary>' + title + '</summary>' + inner + '</details>';
  function bloky(src, code, ids) {
    const p = src[code]; if (!p) throw new Error('chybí zdroj ' + code);
    return ids.map(id => { const b = p.blocks.find(x => x.id === id); if (!b) throw new Error(code + ': blok ' + id + ' neexistuje'); if (!b.html) throw new Error(code + ': blok ' + id + ' je prázdný'); return b.html; }).join('');
  }
  // Výživa: 'auto' = doslovný výběr z textu výrobce (KEA.vyziva v kea-vyziva.js)
  function auto(src, code, co) {
    if (!K.vyziva) throw new Error('chybí kea-vyziva.js');
    const p = src[code]; if (!p) throw new Error('chybí zdroj ' + code);
    const r = K.vyziva(p.blocks)[co];
    if (!r || !r.replace(/<[^>]+>/g, '').trim()) throw new Error(code + ': auto ' + co + ' je prázdné');
    return r;
  }
  const pick = (val, li, src, code, co) => { const s = Array.isArray(val) ? val[li] : val; return s === 'auto' ? auto(src, code, co) : s; };
  K.popis = function (x, L, cz, sk) {
    const li = L === 'cs' ? 0 : 1, src = L === 'cs' ? cz : sk;
    const parts = [];
    if (x.b) parts.push(det(T[x.bt || 'pv'][li], '<ul>' + x.b[li].map(t => '<li>' + esc(t) + '</li>').join('') + '</ul>'));
    if (x.nv) parts.push(det(T[x.nvt || 'navod'][li], pick(x.nv, li, src, x.c, 'davkovani')));
    for (const v of (x.v || [])) {
      const [key, czIds, skIds, from] = v;
      const ids = L === 'cs' ? czIds : (skIds || czIds);
      let inner = (typeof ids === 'string' && ids.startsWith('auto+')) ? ids.slice(5) + auto(src, from || x.c, 'slozeni') : ids === 'auto' ? auto(src, from || x.c, (key === 'slozeni' || key === 'vyz') ? 'slozeni' : key) : typeof ids === 'string' ? ids : bloky(src, from || x.c, ids);
      if (key === 'nebezp' && x.hz) inner += '<div class="product-icons" data-icons="' + x.hz + '">&nbsp;</div>';
      parts.push(det(T[key][li], inner));
    }
    if (x.nu) parts.push(det(T.upoz[li], pick(x.nu, li, src, x.c, 'upozorneni')));
    const [lab, ...rest] = x.o[li].split(': ');
    return '<h3>' + H3[li] + '</h3><h2><em>' + esc(x.t[li]) + '</em></h2><p>' + x.u[li] + '</p><div>' + parts.join('') + '</div>' +
      '<p><strong>' + esc(lab) + ':</strong> ' + esc(rest.join(': ')) + '<br>' + DISTR[li] + '</p>';
  };
  K.sestav = function (spec, cz, sk) {
    const out = [], chyby = [];
    for (const x of spec) {
      try {
        const z = cz[x.c]; if (!z) throw new Error('chybí CZ data');
        out.push({
          code: x.c, alias: z.alias, kat: x.k,
          nazev: { cs: x.n[0], sk: x.n[1] },
          popis: { cs: K.popis(x, 'cs', cz, sk), sk: K.popis(x, 'sk', cz, sk) },
          meta: { cs: x.m[0], sk: x.m[1] },
          seo: { cs: x.n[0] + ' | KosmetikaEva.eu', sk: x.n[1] + ' | KosmetikaEva.eu' },
          cena: z.price, fotky: z.images, skryt: !!x.flag, flag: x.flag || ''
        });
      } catch (e) { chyby.push(x.c + ': ' + e.message); }
    }
    return { out, chyby };
  };
})(window.KEA);
