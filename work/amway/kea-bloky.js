// KEA – rozdělení textů Amway (HTML sekcí produktu) na bloky podle nadpisů.
// Spouští se v prohlížeči na www.amway.cz / www.amway.sk. Výsledek: window.KEA.blocks(html) -> [{i,h,html,text}]
window.KEA = window.KEA || {};
(function (K) {
  const KEEP = new Set(['P','UL','OL','LI','TABLE','THEAD','TBODY','TR','TD','TH','BR','STRONG','B','EM','I','SUP','SUB']);
  const DROP_P = /(Tracing Tool|klikněte\s*(&nbsp;|\s)*zde|kliknite\s*(&nbsp;|\s)*(sem|tu|tu\.)|Vaše zákonná záruční práva|Vaše zákonné záručné práva)/i;
  const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  const norm = s => (s||'').replace(/ /g,' ').replace(/[ \t\r\n]+/g,' ').trim();
  function sanitize(el) {
    const c = el.cloneNode(true);
    c.querySelectorAll('img,script,style,iframe,svg,button,colgroup,col').forEach(e => e.remove());
    // rozbalit nepovolené značky (a, span, div, section, font…)
    let changed = true;
    while (changed) {
      changed = false;
      c.querySelectorAll('*').forEach(e => {
        if (!KEEP.has(e.tagName)) { e.replaceWith(...e.childNodes); changed = true; }
      });
    }
    [c, ...c.querySelectorAll('*')].forEach(e => { [...e.attributes].forEach(a => e.removeAttribute(a.name)); });
    if (!KEEP.has(c.tagName)) return '';
    // prázdné tabulky / odstavce
    c.querySelectorAll('table').forEach(t => { if (!norm(t.textContent)) t.remove(); });
    let h = c.outerHTML.replace(/ /g,' ').replace(/(&nbsp;)+/g,' ').replace(/[ \t\r\n]+/g,' ').replace(/ <\//g,'</').replace(/> /g,'>');
    if (!norm(c.textContent)) return '';
    if (c.tagName === 'P' && DROP_P.test(c.textContent)) return '';
    return h;
  }
  K.blocks = function (html) {
    const doc = new DOMParser().parseFromString('<div id="kea-root">' + (html||'') + '</div>', 'text/html');
    const root = doc.getElementById('kea-root');
    const out = []; let cur = { h: '', parts: [] };
    const push = () => { if (cur.h || cur.parts.length) out.push(cur); };
    (function walk(node) {
      for (const ch of [...node.childNodes]) {
        if (ch.nodeType === 3) { const t = norm(ch.textContent); if (t && !DROP_P.test(t)) cur.parts.push('<p>' + esc(t) + '</p>'); continue; }
        if (ch.nodeType !== 1) continue;
        if (/^H[1-6]$/.test(ch.tagName)) { push(); cur = { h: norm(ch.textContent), parts: [] }; continue; }
        if (['P','UL','OL','TABLE'].includes(ch.tagName)) { const s = sanitize(ch); if (s) cur.parts.push(s); continue; }
        if (['IMG','SCRIPT','STYLE','IFRAME','SVG','BUTTON'].includes(ch.tagName)) continue;
        if (['STRONG','B','EM','I','SPAN','A','FONT'].includes(ch.tagName) && !ch.querySelector('p,ul,ol,table,div,h1,h2,h3,h4,h5,h6')) {
          const t = norm(ch.textContent); if (t && !DROP_P.test(t)) cur.parts.push('<p>' + esc(t) + '</p>'); continue;
        }
        walk(ch);
      }
    })(root);
    push();
    return out.map((b, i) => {
      const html = b.parts.join('');
      const text = norm(new DOMParser().parseFromString(html.replace(/<\/(p|li|tr)>/g,'\n$&').replace(/<\/t[dh]>/g,' | $&'),'text/html').body.textContent);
      return { i, h: b.h, html, text };
    }).filter(b => b.h || b.text);
  };
  // Všechny sekce produktu v pořadí overview, details, ostatní; id bloku = "<sekce>.<i>"
  K.productBlocks = function (sections) {
    const order = ['overview','details','features','benefits','suggested','ingredients','additional','labeling'];
    const keys = Object.keys(sections||{}).sort((a,b) => (order.indexOf(a)+99)%99 - (order.indexOf(b)+99)%99);
    const res = [];
    for (const k of keys) for (const b of K.blocks(sections[k])) res.push({ id: k[0] + b.i, sec: k, ...b });
    return res;
  };
})(window.KEA);
