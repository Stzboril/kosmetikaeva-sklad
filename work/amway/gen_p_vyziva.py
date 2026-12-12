# Vygeneruje řádky mapy P (kea-zalozit.js) pro Výživu ze spec-vyziva.json a vloží je mezi značky.
import json, re, os
here = os.path.dirname(os.path.abspath(__file__))
s = json.load(open(os.path.join(here, 'spec-vyziva.json')))
over = {'121062D': 'sportmin', '101593CZ': 'sportost', '110415CS': 'protein', '100108CS': 'kloub', '120571CZ': 'probio'}
FORMA = {'tab': 1210, 'kap': 1171, 'sac': 1471, 'pra': 1432, 'nap': 1444}
PRO = {'128057CZ': 1117, 'A8004CS': 1135}
lines = []
for x in s:
    c = x['c']; typ = over.get(c, x['k'])
    k, v = [t.strip() for t in x['o'][0].split(':', 1)]
    m = re.match(r'(\d+) (g|ml)\b', v)
    bal = f"[{m.group(1)}, '{m.group(2)}']" if m else 'null'
    pro = 1255 if typ == 'deti' else PRO.get(c, 1132)
    f2 = {pro: 157}
    if x.get('forma'): f2[FORMA[x['forma']]] = 169
    f2s = '{ ' + ', '.join(f'{a}: {b}' for a, b in f2.items()) + ' }'
    vv = v.replace("'", "\\'")
    lines.append(f"    '{c}': ['{typ}', {bal}, null, ['{k}', '{vv}'], {f2s}]")
p = os.path.join(here, 'kea-zalozit.js')
t = open(p).read()
a = t.index('    // Výživa: [typ, balení, objem, text, další filtry {idHodnoty: idParametru}]\n')
b = t.index('\n  };', a)
t = t[:a] + '    // Výživa: [typ, balení, objem, text, další filtry {idHodnoty: idParametru}]\n' + ',\n'.join(lines) + t[b:]
open(p, 'w').write(t)
print(len(lines))
