// Majitel 13. 12. 2026 7:18: „skryj i náhradní hlavice a ostatní kartáčky a taky všechno co se týká úpravy vody“.
// Spustit z živé stránky administrace kosmetikaeva.eu (potřebuje shoptet.csrf.token). Výrobky se jen skryjí (visibility 0), nemažou se.
(async () => {
  const VYR = {
    // Glister (Péče o ústa a zuby) – elektrický kartáček 325927 (id 12058) skryt už 12. 12.
    '127706E': 12043, '124109E': 12061, '124110E': 12064,
    // eSpring – celá kategorie Úprava pitné vody (id 1948)
    '125627E': 11830, '127064E': 11833, '127065E': 11836, 'WTI0420E': 11839, 'WTI0706Z': 11842, 'WTI0417Z': 11845,
    '102996P': 11848, '100186E': 11851, 'WTI0426Z': 11854, 'WTI0423Z': 11857, 'WTI0421Z': 11860, '127068E': 11863,
    '122943E': 11866, 'WTI1109E': 11869, '127063E': 11872, '329780': 11908, '122941W': 11911, '122940W': 11914
  };
  const KAT = 1948;
  const form = async url => { const h = await fetch(url).then(r => r.text()); const f = new DOMParser().parseFromString(h, 'text/html').querySelector('#main-form'); return { f, fd: new FormData(f) }; };
  const log = [];
  for (const [code, id] of Object.entries(VYR)) {
    try {
      const url = '/admin/produkty-detail/?id=' + id + '&language=cs';
      const { f, fd } = await form(url);
      if (fd.get('code') !== code) throw new Error('kód nesedí: ' + fd.get('code'));
      fd.set('visibility', '0'); fd.set('__csrf__', shoptet.csrf.token); fd.set('buttonAction', 'saveAndStay');
      await fetch(f.getAttribute('action') || url, { method: 'POST', body: fd });
      const v = (await form(url)).fd.get('visibility');
      log.push(code + ' ' + id + ' visibility=' + v);
    } catch (e) { log.push(code + ' ' + id + ' CHYBA ' + e.message); }
  }
  // kategorie: skrýt jen když v ní už nic viditelného nezůstalo
  const kt = await fetch('/uprava-pitne-vody/', { cache: 'no-store' }).then(r => r.text());
  const zbyva = (kt.match(/data-micro-product-id="\d+"/g) || []).length;
  if (zbyva === 0) {
    const url = '/admin/kategorie-detail/?id=' + KAT + '&language=cs';
    const { f, fd } = await form(url);
    fd.delete('visible'); fd.set('__csrf__', shoptet.csrf.token); fd.set('buttonAction', 'saveAndStay');
    await fetch(f.getAttribute('action') || url, { method: 'POST', body: fd });
    log.push('kategorie ' + KAT + ' visible=' + (await form(url)).fd.get('visible'));
  } else log.push('kategorie ' + KAT + ' NESKRYTA – na webu v ní zůstává ' + zbyva + ' výrobků');
  window.KE_SKRYT_20261213 = log;
  return log;
})();
