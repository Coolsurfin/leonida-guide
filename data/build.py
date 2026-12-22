# -*- coding: utf-8 -*-
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import part_core as C
import part_hundred  # noqa: fügt Einträge hinzu
VERSION = int(sys.argv[1]) if len(sys.argv) > 1 else 1
URL = sys.argv[2] if len(sys.argv) > 2 else ''
ents = []
for e in C.E:
    e = {k: v for k, v in e.items() if v not in (None, [], '')}
    ents.append(e)
ids = [e['id'] for e in ents]
assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
data = {'version': VERSION, 'updated': '22.12.2026', 'updateUrl': URL, 'categories': C.CATS, 'synonyms': C.SYN, 'map': C.MAP, 'sources': C.SOURCES,
        'notice': '⚠️ GTA 6 ist erst seit dem 19.11.2026 erhältlich. Viele Guides sind noch im Aufbau, und die Quellen widersprechen sich teilweise. Solche Einträge sind gelb markiert. Alle Texte sind eigene Zusammenfassungen. Bilder, Karten und Videos findest du über die Links in jedem Eintrag.',
        'entries': ents}
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
js = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
open(os.path.join(root, 'app/src/main/assets/data.js'), 'w', encoding='utf-8').write('window.GUIDE_DATA=' + js + ';')
open(os.path.join(root, 'guide-data.json'), 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=1))
from collections import Counter
print(len(ents), 'Einträge', Counter(e['cat'] for e in ents))
