/* ke-ikony-v37.js (19. 12. 2026) = ke-ikony-v36.js + v37-glyfy.json (52 kreseb do GL) + v37-ikony.json (57 ikon do IC) + v37-mapa.json (142 vyrobku Amway do P).
   Spusteni v konzoli administrace e-shopu; vysledek SHA-256 56d74f84726dfafc3156f19f6c47055b331befac195de9a12f33c2bb9473915a, 267 567 znaku. */
(async () => {
  const R = 'https://raw.githubusercontent.com/Stzboril/kosmetikaeva-sklad/prace/work/design/ikony/';
  const [g, ic, mp] = await Promise.all(['v37-glyfy.json', 'v37-ikony.json', 'v37-mapa.json'].map(f => fetch(R + f).then(r => r.json())));
  const src = await fetch('/user/documents/upload/CSS/ke-ikony-v36.js?v=1', {cache: 'no-store'}).then(r => r.text());
  const blk = (s, n) => { const i = s.search(new RegExp('var ' + n + '\\s*=\\s*')), a = s.indexOf('{', i); let d = 0, q = false, e = false, j = a;
    for (; j < s.length; j++) { const c = s[j]; if (q) { if (e) e = false; else if (c === '\\') e = true; else if (c === '"') q = false; } else if (c === '"') q = true; else if (c === '{') d++; else if (c === '}') { d--; if (!d) break; } }
    return {a, b: j + 1, o: JSON.parse(s.slice(a, j + 1))}; };
  const G = blk(src, 'GL'), I = blk(src, 'IC'), P = blk(src, 'P');
  const nG = {...G.o, ...g}, nI = {...I.o}, nP = {...P.o, ...mp}; ic.forEach(([k, ...v]) => nI[k] = v);
  let out = src; for (const [b, o] of [[G, nG], [I, nI], [P, nP]].sort((x, y) => y[0].a - x[0].a)) out = out.slice(0, b.a) + JSON.stringify(o) + out.slice(b.b);
  window.V37 = '/* ke-ikony-v37.js – v37 (19. 12. 2026): = v36 + 57 novych ikon (52 novych kreseb) a nove prirazeni u 142 vyrobku Amway; navrat = v36 */\n' + out;
})();
