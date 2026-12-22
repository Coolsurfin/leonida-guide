# -*- coding: utf-8 -*-
# Bestenlisten: eigene Zusammenfassungen aus deutschen und englischen Guides.
from part_core import add, pos, CATS, SYN
CATS.insert(1, {'id': 'besten', 'name': 'Bestenlisten', 'icon': '🏆',
    'intro': 'Antworten auf „Was ist das Beste?“: beste und stärkste Waffen, schnellste und teuerste Autos, beste Geldquellen. Wichtig: Das Spiel zeigt keine echten Höchstgeschwindigkeiten, Fahrzeuge und Waffen haben Werte von 0–10. Autos kann man nicht kaufen, nur stehlen und gegen Gebühr registrieren. Die Registrierungsgebühr ist deshalb der „Preis“.'})
SYN.update({
 'beste': ['bester', 'bestes', 'besten', 'best', 'top', 'empfehlung', 'gut', 'guter', 'gutes', 'ideal'],
 'staerkste': ['staerkster', 'staerkstes', 'staerksten', 'maechtigste', 'schaden', 'damage', 'tödlichste', 'toedlichste', 'strongest', 'powerful'],
 'teuerste': ['teuerster', 'teuerstes', 'teuersten', 'kostbarste', 'kostbarster', 'kostbarstes', 'kostbarsten', 'wertvollste', 'wertvollster', 'wertvollstes', 'wertvollsten', 'teuer', 'kostbar', 'wertvoll', 'preis', 'expensive', 'luxus'],
 'schnellste': ['schnellster', 'schnellstes', 'schnellsten', 'schnell', 'speed', 'tempo', 'geschwindigkeit', 'hoechstgeschwindigkeit', 'fastest', 'rennwagen'],
 'seltenste': ['seltenster', 'seltenstes', 'seltensten', 'selten', 'rare', 'einzigartig', 'ultra luxe'],
 'guenstigste': ['billigste', 'billig', 'guenstig', 'cheap', 'gratis', 'kostenlos', 'umsonst', 'free'],
})
B = lambda n, u: {'name': n, 'url': u}
BEEBOM = B('Beebom – Beste Waffen', 'https://beebom.com/gta-6-best-weapons/')
OFZEN = B('Of Zen and Computing – Beste Waffen je Klasse', 'https://www.ofzenandcomputing.com/best-gta-6-weapons-ranked-by-class/')
GIGA_W = B('GIGA – Alle Waffen, Fundorte, Varianten', 'https://www.giga.de/games/gta-6-alle-waffen-fundorte-liste-varianten-normale-waffen--01M86SA5ZXD1FGPNV7D67J5CKY')
GL_FAST = B('GameLeap – Schnellste Autos', 'https://www.gameleap.com/articles/gta-6-fastest-cars-top-speed')
GIGA_UL = B('GIGA – Alle 19 Ultra-Luxe-Fahrzeuge', 'https://www.giga.de/games/gta-6-alle-19-ultra-luxe-fahrzeuge-finden-gentrifizierer-comet-cellerica-jet-mehr--01M9G5FNRNJHZ9AA3DNHR2XEXT')
GG_SELL = B('games.gg – Autos mit dem höchsten Wert', 'https://games.gg/grand-theft-auto-vi/guides/highest-sell-value-cars-gta-6/')
GIGA_G = B('GIGA – Geld verdienen (bis 205.000 $)', 'https://www.giga.de/games/gta-6-geld-verdienen-diese-methoden-bringen-euch-bis-zu-205-000-dollar-ein--01M86MKSWHGDCT40NXSQ3122D9')
KG_M = B('KeenGamer – Schnell Geld verdienen', 'https://www.keengamer.com/articles/guides/gta-vi-best-ways-to-make-money-fast/')
GL_PROP = B('GameLeap – Unterkünfte & Garagen', 'https://www.gameleap.com/articles/gta-6-safehouses-properties')
MMO = B('Mein-MMO – Sportwagen nicht die beste Wahl', 'https://mein-mmo.de/gta-6-sportwagen-nicht-direkt-beste-wahl/')
PPX_R = B('PowerPyx – Alle Raubarten', 'https://www.powerpyx.com/gta-6-all-robbery-types/')
STATS = 'Werte: Schaden / Präzision / Handling / Reichweite (0–10)'
def best(id, group, title, sub, text, facts=None, steps=None, tips=None, status=None, note=None, tags=(), src=(), p=None):
    add(id=id, cat='besten', group=group, title=title, sub=sub, text=text, facts=facts, steps=steps, tips=tips, status=status, note=note, check=False,
        pos=pos(p) if p else None, tags=list(tags), src=list(src))

# ---------- Waffen ----------
WT = ['waffe', 'beste', 'staerkste']
best('b_w_all', 'Waffen', 'Beste Waffe insgesamt: Fairview FF-SR', 'Scharfschützengewehr · 8,0 / 9,0 / 2,4 / 7,8',
     'Zwei unabhängige Ranglisten (Beebom, Of Zen, beide Ende Nov. 2026) setzen das FF-SR nach Durchschnittswerten auf Platz 1: hoher Schaden, beste Präzision, große Reichweite. Schwäche: schwerfälliges Handling.',
     facts={'Werte': '8,0 / 9,0 / 2,4 / 7,8 (' + STATS.split(': ')[1] + ')', 'Preis': '2.950 $. Erscheint im Sortiment nach 8 gekauften Waffen.', 'Gratis': 'Hinter Kisten in Watson Bay oder auf einem Dach in Washington Beach'},
     status='unbestaetigt', note='Eine weitere Rangliste nennt die Laird 350 als Nr. 1. Die „Internal Affairs FF-SR“ ist nur eine Variante.', p='Watson Bay',
     tags=WT + ['sniper', 'scharfschuetzengewehr', 'ff-sr', 'gratis'], src=[BEEBOM, OFZEN, GIGA_W])
best('b_w_dmg', 'Waffen', 'Stärkste Waffe (höchster Schaden): Hauners H-AT', 'Raketenwerfer · Schaden 9,6',
     'Den höchsten Schadenswert im Spiel hat der Raketenwerfer Hauners H-AT (9,6), knapp vor dem Granatwerfer Deever Tech GLR40 (9,2). Unter den normalen Schusswaffen hat das Anti-Material-Gewehr Fairview FF-50 den höchsten Schaden (8,5), dahinter FF-SR und die Schrotflinte Shrewsbury Drifter (je 8,0).',
     facts={'H-AT': '9,6 / 4,5 / 3,0 / 8,0. 16.000 $ oder gratis im Bunker nahe Griffin Shooting Range (Balsero), verfügbar nach „Building a Life“ (Kap. 1).',
            'GLR40': '9,2 / 6,0 / 5,0 / 4,0. 15.500 $ oder gratis in der Garage des Sunrise Motel (Tequesta).', 'FF-50': '8,5 / 7,0 / 3,5 / 7,5. 3.975 $, nach 13 gekauften Waffen.'},
     tips=['Beebom bevorzugt den GLR40: besseres Handling, und Raketen für den H-AT sind knapp.'], p='Balsero',
     tags=WT + ['raketenwerfer', 'granatwerfer', 'werfer', 'h-at', 'glr40', 'ff-50', 'schaden'], src=[OFZEN, BEEBOM])
CATB = [
 ('Beste Pistole', 'Gils Kalinga .50', '7,0 / 4,3 / 7,9 / 5,0', 'Gratis-Belohnung aus der Story-Mission „Safe Word“ (Kap. 3). VERPASSBAR: Nur wenn du die Tresor-Übung machst. Günstige Alternative: Duke 1922 (1.050 $).', 'pistole', None),
 ('Bester Revolver', 'Scorpio Akulus', '7,0 / 4,2 / 7,6 / 6,0', '3.000 $ bei Iron & Oak oder Big Shots. Nur eine Quelle.', 'revolver', None),
 ('Beste Maschinenpistole', 'Vom Feuer VF5', '4,2 / 5,0 / 6,7 / 4,5', '2.325 $, ausgewogenste MP, freigeschaltet nach 8 gekauften Waffen.', 'maschinenpistole smg', None),
 ('Beste Schrotflinte', 'Shrewsbury Drifter', '8,0 / 4,1 / 5,0 / 2,5', '1.150 $ bei Chuck’s Tackle & Shot oder Big Shots. Nur 2 Patronen, keine Aufsätze, aber enormer Schaden auf kurze Distanz.', 'schrotflinte shotgun', 'Key Lento'),
 ('Bestes Sturmgewehr / taktisches Gewehr', 'ADB FRA', '5,8 / 5,0 / 5,3 / 6,9', '2.900 $, mehr Schaden und Reichweite als die 5,56-Karabiner. Günstige Alternative: Duke 556 (1.450 $). Eine deutsche Seite nennt die Variante „Kolt & Associates 556“.', 'sturmgewehr gewehr rifle', None),
 ('Bestes Scharfschützengewehr', 'Fairview FF-SR', '8,0 / 9,0 / 2,4 / 7,8', 'Siehe „Beste Waffe insgesamt“. Mehr Schaden: FF-50 (8,5).', 'scharfschuetzengewehr sniper', 'Watson Bay'),
 ('Bester Werfer', 'Hauners H-AT oder Deever Tech GLR40', '9,6 bzw. 9,2 Schaden', 'Siehe „Stärkste Waffe“. Die Quellen sind uneinig, welcher besser ist.', 'werfer raketenwerfer granatwerfer', 'Balsero'),
 ('Beste Nahkampfwaffe', 'Überlebensmesser', 'Nahkampfwaffen haben keine Werte', '315 $ bei Ammu-Nation. Den Schlagring gibt es zusätzlich in „Headliners“.', 'nahkampf messer melee', None),
]
for i, (cat, name, st, txt, kw, p) in enumerate(CATB):
    best(f'b_wc{i}', 'Waffen', f'{cat}: {name}', st, txt, status='unbestaetigt' if i in (1, 4, 6) else None,
         note='Nur eine Quelle oder Quellen uneinig.' if i in (1, 4, 6) else None, p=p, tags=WT + kw.split(), src=[BEEBOM, OFZEN, GIGA_W])
best('b_w_mg', 'Waffen', 'Bestes Maschinengewehr', 'keine Rangliste', 'Es gibt das ADB M350 (10.000 $) und das Goodwin LMG 6 (15.250 $), aber keine Quelle vergleicht sie. Ein Unikat-LMG-6 (Francisco’s) gibt es in „VCIA Takedown“.',
     status='unbestaetigt', tags=WT + ['maschinengewehr', 'lmg'], src=[GIGA_W])
best('b_w_early', 'Waffen', 'Beste Waffen am Anfang (gratis)', 'früh und kostenlos',
     'Früh und kostenlos bekommst du schon starke Waffen:',
     steps=['FF-SR (Scharfschützengewehr): versteckt in Watson Bay.', 'Shrewsbury SM-69 (Scharfschützengewehr): am Funkturm in Key Lento.',
            'Hauners H-AT (Raketenwerfer): Bunker nahe Griffin Shooting Range, nach „Building a Life“ (Kap. 1).', 'Deever Tech GLR40 (Granatwerfer): Garage des Sunrise Motel, Tequesta.',
            'Günstig zu kaufen: Duke 1922 (Pistole) und Shrewsbury Drifter (Schrotflinte).'],
     tips=['Normale Waffen musst du KAUFEN, um sie dauerhaft zu behalten. Gefundene Waffen gehen verloren, wenn du sie nicht im Kofferraum eines eigenen Autos lagerst.', 'Du trägst nur 2 kurze und 2 lange Waffen gleichzeitig (eine Quelle).'],
     tags=WT + ['anfang', 'frueh', 'gratis', 'kostenlos', 'early'], src=[BEEBOM, OFZEN, GIGA_W])

# ---------- Fahrzeuge ----------
VT = ['fahrzeug', 'auto']
best('b_v_fast', 'Fahrzeuge', 'Schnellstes Auto: Andrew Node’s Thrax', 'Supersportwagen · Tempo-Wert 9,2',
     'Das schnellste Auto im Spiel ist eine Sonderversion des Truffade Thrax. Motor-Stufe 4 und Turbo sind schon eingebaut. Dahinter folgen mit 8,9 die Emerus-Varianten Honeycomb, Black Widow und Seaspray.',
     facts={'Fundort': 'Villa von Andrew Node im Süden von Starfish Island', 'Freischaltung': 'Belohnung für 10 gescannte „No Flusher“-Tags (dt. „Nichtspüler“) rund um Ocean Beach / Vice Beach',
            'Registrierung': '70.000 $', 'Verkaufswert': '21.250 $'},
     tips=['Preis-Leistung: Die Emerus-Varianten ohne Tracker erreichen über 90 % des Tempos für ca. 29.900 $ Registrierung.', 'Alte Angaben wie „Itali RSX 135 mph“ stammen aus der Zeit vor dem Release und sind ungültig.'],
     p='Starfish Island', tags=VT + ['schnellste', 'thrax', 'supersportwagen', 'beste'], src=[GL_FAST, GIGA_UL])
best('b_v_exp', 'Fahrzeuge', 'Teuerstes Auto: Truffade Thrax', 'Höchste Registrierungsgebühr: 100.000 $',
     'Autos kann man nicht kaufen. „Teuer“ heißt hier: höchste Registrierungsgebühr, damit du das gestohlene Auto behalten darfst.',
     steps=['Truffade Thrax (Standard): 100.000 $', 'Granforma Zorrusso: 87.400 $', 'Andrew Node’s Thrax: 70.000 $', 'Piccia Furia: 66.250 $', 'Seaspray Emerus: 59.900 $', 'Pegassi Vitello: 43.750 $'],
     tips=['Den Thrax findest du u. a. im Spa des Dalton Island Club (Fähre ab Waxman Island) und als Randys Wunschliste-Auto.'],
     tags=VT + ['teuerste', 'kostbarste', 'wertvollste', 'registrierung', 'thrax', 'zorrusso'], src=[GG_SELL])
best('b_v_value', 'Fahrzeuge', 'Wertvollstes Auto zum Verkaufen: Progen Emerus (Sondermodelle)', 'Verkaufswert ca. 30.000–33.000 $',
     'Den höchsten Verkaufserlös bringen drei Emerus-Sondermodelle. Alle haben keinen Tracker.',
     steps=['Royal Ruby Emerus: Vespucci Mansion auf Vespucci Island (bewacht).', 'Purple Drank Emerus: offener Container bei Chatfield Storage & Logistics, Waxman Island. Dort steht auch ein Tresor mit 9.000–10.000 $.',
            'Black Widow Emerus (ca. 30.000 $): gelber SCOOP-Container im Hafen von Vice City. Du brauchst den Trennschleifer aus „Meet the Heders“ (Kap. 3).'],
     status='unbestaetigt', note='Dexerto nennt den Black Widow vor Vanessas Growler (20.600 $).', p='Waxman Island',
     tags=VT + ['teuerste', 'kostbarste', 'wertvollste', 'verkaufen', 'verkaufswert', 'emerus', 'geld'], src=[GG_SELL, GIGA_UL])
CLS = [
 ('Supersportwagen (Handling)', 'Dantes Pegassi Vitello', 'Laut Red Bull der Supersportwagen mit dem besten Handling. Steht in Dantes Villa auf Starfish Island, du brauchst den Key Cloner (Schlüsselkloner).', 'Starfish Island', 'supersportwagen vitello'),
 ('Sportwagen', 'Pfister Comet S2', 'Laut Dexerto der beste Sportwagen (29,9/50). Du kannst ihn in „Company Cars“ (Kap. 4) als Jasons Auto wählen. Nach reinem Tempo ist der Pfister Class Act Comet (8,5) schneller.', None, 'sportwagen comet'),
 ('Muscle-Car', 'Bravado Devil’s Rope Gauntlet', 'Höchster Tempo-Wert der Muscle-Cars (8,3), Verkaufswert ca. 21.890 $. Steht in der Hog Stars Garage in Ambrosia, bewacht von Bikern.', 'Ambrosia', 'muscle gauntlet'),
 ('Geländewagen', 'Mer-Can Outlaw', 'Laut Red Bull und Dexerto der beste Offroader. Steht am Cottonmouth Lake (Mariana), ist aber evtl. nur in der Ultimate Edition. Alternativen: ’72 Western Cliffhanger oder ’67 Vapid Dominator Buggy.', 'Grassrivers', 'gelaende offroad'),
 ('Motorrad', 'Principe Burnished Alvino', 'Höchstes Serientempo der Motorräder (7,6), in einer Villengarage auf Starfish Island. Beste Straßenmaschine: Nagasaki SFB 1000 (7,1, getunt 8,2). Bestes Dirtbike: ’72 Western Cliffhanger.', 'Starfish Island', 'motorrad bike'),
 ('Boot', 'Shitzu Squalo', 'Laut Red Bull das beste Boot. Ohne Ultimate Edition stiehlst du es mit dem Schlüsselkloner in den Häfen von Ocean Beach oder Washington Beach.', 'Ocean Beach', 'boot'),
 ('Flugzeug', 'Mammoth Dodo (Wasserflugzeug)', 'Laut Red Bull das vielseitigste Flugzeug: Ostküste von Goose Key, südlich von Capri oder am Steg im Norden von Lummox. Der Luxusjet Cellerica Shamal ist ein Ultra-Luxe-Fahrzeug nach Andys Questreihe (Kap. 3).', 'Goose Key', 'flugzeug jet'),
 ('Hubschrauber', 'Nagasaki Sea Sparrow', 'Für Luftfahrzeuge zeigt das Spiel keine Werte. Empfohlen wird der Sea Sparrow (kann auf dem Wasser landen). Dazu kommen die Ultra-Luxe-Helis.', 'Watson Bay', 'hubschrauber heli'),
]
for i, (cls, name, txt, p, kw) in enumerate(CLS):
    best(f'b_vc{i}', 'Fahrzeuge', f'Bestes Fahrzeug – {cls}: {name}', cls, txt, status='unbestaetigt' if i in (1, 3, 7) else None,
         note='Nur eine Quelle oder Quellen uneinig.' if i in (1, 3, 7) else None, p=p, tags=VT + ['beste'] + kw.split(), src=[GL_FAST, GIGA_UL])
best('b_v_rare', 'Fahrzeuge', 'Seltenste Fahrzeuge: die 19 Ultra-Luxe-Fahrzeuge', 'Fortschritt → Fahrzeuge → Außergewöhnliche',
     'Die 19 Ultra-Luxe-Fahrzeuge sind die seltensten Einzelstücke. Einige davon sind verpassbar!',
     steps=['VERPASSBAR: 1010 Cheetah (fünf 1010-Wandbilder scannen).', 'VERPASSBAR: Drachentor-Furia (Dragon Gate Furia), nur in Kap. 4 vor dem Y Hotel.', 'VERPASSBAR: Gentrifizierer-Comet, Questreihe in Kap. 3.',
            'Ultimate Edition: Grotti Preziosa Cheetah und Shitzu Typhoon Squalo.', 'Außerdem: Dantes Vitello, Dolce Vita RSX, Diamant-Jubilee, Fatstaks Dubsta, Honigwaben-Emerus, Mosaik-Dibnah (Jacht), Rauls Tempesta, Royal Ruby Emerus, Purple Drank Emerus, Andrew Node’s Thrax, Cellerica Shamal (Jet) sowie Ultra-Luxe-Hubschrauber (Atlantik-Volatus, Lawinen-Supervolito, Libellen-Volatus).'],
     tags=VT + ['seltenste', 'selten', 'ultra luxe', 'verpassbar', 'einzigartig'], src=[GIGA_UL])
best('b_v_early', 'Fahrzeuge', 'Beste Autos am Anfang (gratis)', 'ohne Tracker',
     'Ohne Tracker und gratis mitzunehmen: die drei Emerus-Sondermodelle und Andrew Node’s Thrax (siehe oben). Weitere Tipps:',
     steps=['Rauls Tempesta: Geschenk von Randy nach „Delivery Day“ (dt. „Liefertag“).', 'Für Raubzüge: Kastenwagen wie Burrito oder Speedo transportieren mehr Beute als Sportwagen (Mein-MMO).',
            'Gunrunner Kamacho mit Seilwinde für Geldautomaten-Raub (Leonida Carrier Warehouse, Balsero).'],
     tags=VT + ['anfang', 'gratis', 'kostenlos', 'beste', 'van', 'raub'], src=[GG_SELL, MMO])

# ---------- Geld & Sonstiges ----------
best('b_money', 'Geld & Sonstiges', 'Beste Geldquellen (Rangliste)', 'bis 205.000 $ pro Raub',
     'GIGA und KeenGamer kommen zur selben Reihenfolge:',
     steps=['Große Banktresore: bis 205.000 $ (meist 100.000–200.000 $). Ab Yasmanis Mission „That’s Where the Money Is…“ (dt. „Da ist das Geld…“), Ende Kap. 4. 8 Tresore, sofort 4 Sterne.',
            'Randys Wunschliste: beworben mit 30.000 $+ pro Auto (Kap. 3). Spieler berichten von 6.400–20.600 $ Grundpreis plus Zustandsbonus. Spitze: Granforma Zorrusso 21.250 $ + bis 10.000 $ Bonus.',
            'Kleine Banken: 5.000–45.000 $ (ab „Credit Check“, dt. „Kreditwürdigkeit“).', 'Juweliere: 10.000–25.000 $ (Kap. 3).', 'Pilot Petes Lieferungen: 10.000–20.000 $ (nur Jason, Kap. 4).',
            'Andere Kriminelle ausrauben: 1.000–15.000 $.', 'Demolition Derby in Ambrosia: 3.800–6.300 $ pro Sieg.', 'Jagd für Bret (ab Kap. 2).', 'Gestohlene Autos an Moses: 1.000–5.000 $.'],
     tips=['Drogen verkaufst du am besten bei Tyrone, Schmuck bei Yasmani.', 'Früher Tipp: Lagerhalle von Apollo Aggregates östlich von Hamlet (ca. 14.400 $).'],
     tags=['geld', 'beste', 'reich', 'verdienen', 'money', 'tresor', 'bank'], src=[GIGA_G, KG_M, PPX_R])
best('b_heist', 'Geld & Sonstiges', 'Höchste Raub-Auszahlung', 'Große Banktresore: bis 205.000 $',
     'Die großen Banktresore zahlen am meisten. Bei den Story-Coups bringt „VCIA Takedown“ fest 250.000 $, „The Cartel Heist“ etwa 120.000 $.',
     tags=['raub', 'heist', 'beste', 'teuerste', 'geld', 'tresor', 'coup'], src=[GIGA_G, PPX_R])
best('b_garage', 'Geld & Sonstiges', 'Beste Garage & Unterkunft', 'Pegassi Residences (gratis, 3 Plätze)',
     'Häuser oder Firmen kannst du nicht kaufen. Die beste Garage ist die Pegassi Residences Garage: gratis, 3 Stellplätze, aus „Operation Salvage Glory“ (Kap. 5). Die beste Unterkunft ist die Pegassi Towers Residence (Kap. 5). Die günstigste Kauf-Garage ist das Mitchell Auto Center (4.000 $), die teuerste Atlantic Court (40.000 $).',
     status='unbestaetigt', note='Eine Quelle verbindet die Pegassi-Garage mit Sondereditionen/GTA+.', tags=['garage', 'immobilie', 'beste', 'unterkunft', 'safehouse'], src=[GL_PROP])
best('b_armor', 'Geld & Sonstiges', 'Beste Schutzweste', 'Es gibt nur eine Sorte',
     'Alle Westen schützen gleich, die Farbe ändert nur den Preis: 225 $ bei Chuck’s Tackle & Shot (Key Lento), sonst 250 $ (Grün/Braun) oder 275 $ (Braun-Tarn). Kaputte Westen lassen sich nicht reparieren, eine neue musst du selbst anlegen.',
     p='Key Lento', tags=['schutzweste', 'weste', 'beste', 'ruestung', 'guenstigste'], src=[BEEBOM])
best('b_collect', 'Geld & Sonstiges', 'Wertvollstes Sammelobjekt', 'keine gesicherte Angabe',
     'Doppelte Sammelkarten, Meteoriten und Gold-Dublonen verkaufst du im Pfandhaus. Eine einzelne Quelle nennt die Karte „Leroy Rook (Gold)“ mit 8.500 $ als wertvollste. Angebliche „500.000-$-Schätze“ stammen von unseriösen Seiten.',
     status='unbestaetigt', tags=['sammelobjekt', 'wertvollste', 'teuerste', 'karte', 'schatz'], src=[])
