# -*- coding: utf-8 -*-
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import part_core as C
import part_hundred  # noqa: fügt Einträge hinzu
import part_best  # noqa: Bestenlisten
try:
    from part_walk import WALK, WALK_SRC, ORDER
except ImportError:
    WALK, WALK_SRC, ORDER = {}, [], {}
# Missionen nach Reihenfolge laut Komplettloesung sortieren und neu nummerieren
_ms = [e for e in C.E if e['cat'] == 'missionen']
_rest = [e for e in C.E if e['cat'] != 'missionen']
_new = []
for ch in sorted({e['chapter'] for e in _ms}):
    lst = [e for e in _ms if e['chapter'] == ch]
    order = ORDER.get(ch, [])
    lst.sort(key=lambda e: order.index(e['title']) if e['title'] in order else 999)
    _new += lst
for i, e in enumerate(_new, 1):
    e['num'] = i
    cnt = sum(1 for x in _new if x['chapter'] == e['chapter'])
    k = [x for x in _new if x['chapter'] == e['chapter']].index(e) + 1
    e['sub'] = f"Kapitel {e['chapter']} · Mission {k}/{cnt}"
C.E[:] = _new + _rest
_by_title = {e['title']: e for e in C.E if e['cat'] == 'missionen'}
for name, w in WALK.items():
    e = _by_title.get(name)
    if not e:
        print('WARNUNG: Mission nicht gefunden:', name); continue
    facts = {}
    for k, lab in (('char', 'Figur'), ('giver', 'Auftraggeber'), ('start', 'Startpunkt'), ('reward', 'Belohnung / Freischaltung')):
        if w.get(k): facts[lab] = w[k]
    if facts: e['facts'] = facts
    if w.get('intro'): e['text'] = w['intro']
    if w.get('steps'): e['steps'] = w['steps']
    e['tips'] = (w.get('tips') or []) + (w.get('choices') or []) + e.get('tips', [])
    if w.get('missable'): e['tips'].append('VERPASSBAR: ' + w['missable']); e['tags'] = e['tags'] + ['verpassbar']
    if w.get('pos'): e['pos'] = C.pos(w['pos'])
    e['tags'] = e['tags'] + w.get('tags', [])
    e['src'] = (w.get('src') or []) + WALK_SRC + e['src']
    if w.get('status'):
        e['status'] = w['status']; e['note'] = w.get('note', e.get('note'))
    elif w.get('steps'):
        e['status'] = None; e['note'] = 'Lösungsweg in eigenen Worten zusammengefasst aus öffentlichen Guides (siehe Quellen). Details können je nach Spielweise abweichen.'
# ---- Kurzbeschreibung statt Kapiteltext ----
from part_short import SHORT
CHAPTERS = {ch: {'name': v[0], 'text': v[1]} for ch, v in C.CH.items()}
for e in C.E:
    if e['cat'] != 'missionen': continue
    chap = CHAPTERS[e['chapter']]['text']
    rest = e.get('text') if e.get('text') and e.get('text') != chap else ''
    e['short'] = SHORT[e['title']]
    e['text'] = e['short'] + (' ' + rest if rest else '')
# ---- Deutsche Bezeichnungen ----
import part_de as DE
NAMES = {**DE.TROPHIES, **DE.MISSIONS}
NAMES.update({k.replace("'", '’'): v for k, v in NAMES.items() if "'" in k})
for e in C.E:
    if e['cat'] == 'missionen':
        e['tips'] = (e.get('tips') or []) + DE.TIPS.get(e['title'], [])
        if e['title'] in DE.TIPS: e['src'] = e['src'] + [DE.S_GIGA]
        e['src'] = e['src'] + [DE.S_RB]
        if e['title'] in DE.KEEP_EN: e['facts'] = {'Name (dt. Version)': 'bleibt englisch', **(e.get('facts') or {})}
def _tr(v):
    if isinstance(v, str):
        for en, de in DE.TERMS: v = v.replace(en, de)
        for en, de in NAMES.items(): v = v.replace('„' + en + '“', '„' + de + '“').replace('Story: ' + en, 'Story: ' + de)
        return v
    if isinstance(v, list): return [_tr(x) for x in v]
    if isinstance(v, dict): return {k: _tr(x) for k, x in v.items()}
    return v
for e in C.E:
    for k in ('title', 'sub', 'text', 'short', 'where', 'steps', 'tips', 'note', 'facts', 'group'):
        if k in e: e[k] = _tr(e[k])
    en = e['title']
    if (e['cat'] == 'missionen' or e['id'].startswith('tr')) and en in NAMES:
        e['title'] = NAMES[en]
        e['facts'] = {'Englischer Name': en, **(e.get('facts') or {})}
        e['tags'] = e['tags'] + [en.lower()]
    elif e['id'].startswith('tr'):
        e['facts'] = {'Name (dt. Version)': en + ' (bleibt englisch)'}
for k, v in DE.SYN.items(): C.SYN[k] = C.SYN.get(k, []) + v
VERSION = int(sys.argv[1]) if len(sys.argv) > 1 else 1
URL = sys.argv[2] if len(sys.argv) > 2 else ''
ents = []
for e in C.E:
    e = {k: v for k, v in e.items() if v not in (None, [], '')}
    ents.append(e)
ids = [e['id'] for e in ents]
assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
data = {'version': VERSION, 'updated': '22.12.2026', 'updateUrl': URL, 'categories': C.CATS, 'chapters': CHAPTERS, 'synonyms': C.SYN, 'map': C.MAP, 'sources': C.SOURCES,
        'notice': '⚠️ GTA 6 ist erst seit dem 19.11.2026 erhältlich. Viele Guides sind noch im Aufbau, und die Quellen widersprechen sich teilweise. Solche Einträge sind gelb markiert. Alle Texte sind eigene Zusammenfassungen. Bilder, Karten und Videos findest du über die Links in jedem Eintrag.',
        'entries': ents}
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
js = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
open(os.path.join(root, 'app/src/main/assets/data.js'), 'w', encoding='utf-8').write('window.GUIDE_DATA=' + js + ';')
open(os.path.join(root, 'guide-data.json'), 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=1))
from collections import Counter
print(len(ents), 'Einträge', Counter(e['cat'] for e in ents))
