# Amway → KosmetikaEva.eu (12. 12. 2026)

Majitel 12. 12. 2026: všechny výrobky z amway.cz do e-shopu, zatím s cenami podle amway.cz (později cena z účtu + 15 %),
popisy vlastními slovy ve stylu webu, CZ i SK, nejdřív kategorie Domácnost (60 výrobků).

- Zdroj: veřejná část www.amway.cz / www.amway.sk (Next.js, __NEXT_DATA__ → PLPState / PDPState). 300 výrobků
  (Výživa 99, Krása 90, Osobní péče 52, Domácnost 60), 11 výrobků s odstíny (77 variant).
- Data stažená v prohlížeči jsou v IndexedDB původu amway.cz (db ke_amway, klíč katalog-2026-12-12).
- kea-bloky.js – rozdělí HTML sekce výrobku Amway na bloky podle nadpisů (id = první písmeno sekce + pořadí: o0, d1…).
- spec-domacnost.json – texty: n název, t podnadpis, u úvod, b odrážky, nv vlastní návod, v doslovné bloky výrobce
  [klíč, CZ bloky, SK bloky, výrobek-zdroj], hz výstražné symboly (klíče ke-ikony), o objem, m meta, k kategorie (slug).
- kea-sestav.js – sestaví HTML popisu CZ/SK (styl jako Essens VIT31 / Eurona White & Bright).
- Kód v Shoptetu = kód Amway (např. 124456P). Výrobce Amway, distributor Amway Česká republika a Slovensko, s.r.o.
- Vynecháno: 128115E Mini předváděcí model eSpring (pomůcka pro prodejce).
- Skrytě do vyřešení: 109849P SA8 Premium prášek (na amway.cz/sk chybí výstražné údaje), 124485E SA8 bělicí prostředek
  (potřebuje úřední piktogram GHS03 – na webu zatím není).
- Nové kategorie (k odsouhlasení): Domácnost › Kuchyňské nádobí (iCook, Amway Cookware), Domácnost › Úprava pitné vody (eSpring).

## Hmotnost je povinná (majitel 28. 12. 2026)
- Každý výrobek musí mít vždy hmotnost > 0 kg, jinak pokladna nenabídne dopravu a výrobek nejde koupit. Do payloadu patří x.hmotnost (kg):
  objem/gramáž × 1,1 nahoru na 0,1 kg, drobnosti 0,2. kea-zalozit.js bez ní výrobek nezaloží a po uložení ji kontroluje.
- Po založení a zveřejnění vždy vložit do košíku a ověřit, že pokladna nabízí dopravu.
