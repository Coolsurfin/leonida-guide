# -*- coding: utf-8 -*-
# 100 %, Nebenmissionen, Sammelobjekte, Trophaeen, Raubzuege. Eigene Zusammenfassungen.
from part_core import add, pos, U, W
P = lambda name, url: {'name': 'PowerPyx – ' + name, 'url': url}
S_100 = [P('100 %-Checkliste', 'https://www.powerpyx.com/gta-6-100-completion-checklist-guide/'), {'name': 'games.gg – Checkliste', 'url': 'https://games.gg/grand-theft-auto-vi/guides/gta-6-complete-checklist/'},
         {'name': 'StealthyGaming – 100 %', 'url': 'https://stealthygaming.com/gta-6-100-percent-checklist/'}, {'name': 'Push Square – 100 %', 'url': 'https://www.pushsquare.com/guides/gta-6-100percent-completion-checklist'}]
S_SF = [P('Strangers & Freaks', 'https://powerpyx.com/gta-6-all-strangers-freaks-side-missions')]
S_TR = [P('Trophäen-Leitfaden', 'https://powerpyx.com/gta-6-grand-theft-auto-vi-trophy-guide-roadmap')]
S_DB = P('Sammelobjekt-Datenbank', 'https://www.powerpyx.com/gta-6-collectible-guide-progress-database/')

# ---------- 100 %-Checkliste (35 Punkte) ----------
H = [
 # (Abschnitt, Titel, Ziel, Gewicht, Hinweis, Link-Liste, status, note)
 ('Story & Aufgaben', 'Story abschließen', 'Alle Hauptmissionen', '50 %', 'Siehe Kategorie Story-Missionen.', [], None, None),
 ('Story & Aufgaben', 'Optionale Aufgaben', '100 Stück', '6 %', 'Nebenmissionen und Handlungsstränge: Lieferungen für Moses und Randy, Kitty-Litter-Labore, Angeln mit Cal, Meditationen, Strangers & Freaks. Es gibt geschätzt 200–300.', S_SF, None, None),
 ('Story & Aufgaben', 'Gang-Operationen', '39 / 39', '3 %', '9 Gangs, Fortschritt unter Pause → Fortschritt → Gangs. Operationen erscheinen nach einiger Zeit neu.', [P('Gang-Operationen', 'https://www.powerpyx.com/gta-6-all-illegal-gang-operations-locations/')], None, None),
 ('Story & Aufgaben', 'Bank-Jobs', '22 / 22 (14 kleine, 8 große)', '2 %', 'Kleine Banken ab Kap. 3 „Credit Check“, Tresore ab Kap. 4 „That’s Where the Money Is…“.', [P('Bank-Jobs', 'https://www.powerpyx.com/gta-6-all-bank-jobs-locations-bank-vaults/')], None, None),
 ('Story & Aufgaben', 'Payday-Loan-Jobs', '7 / 7', '2 %', 'Ab Kap. 3 „Credit Check“. Alle in Vice-Dale außer Cash Flow (County Kelly). Meist 5.000–15.000 $.', [P('Payday Loans', 'https://www.powerpyx.com/gta-6-all-payday-loans-jobs-locations/')], None, None),
 ('Story & Aufgaben', 'Smash ’N’ Grabs', '34 / 35', '2 %', '20 Juweliere und 15 Pfandhäuser. Pfandhäuser ab Kap. 2 „Coffee Break“, Juweliere ab Kap. 3 „Yasmani’s Jewelry Jobs“. Den Tresor im Hinterzimmer öffnen.', [P('Smash ’N’ Grabs', 'https://www.powerpyx.com/gta-6-all-smash-n-grabs-locations/')], None, None),
 ('Story & Aufgaben', 'Ladenüberfälle (Stick Ups)', '50 / 91', '2 %', 'Jeder Überfall muss in einem anderen Laden sein.', [], None, None),
 ('Story & Aufgaben', 'Drogen verkauft (Fence)', '100.000 $', '2 %', 'Kokain aus den Flamingos zählt mit.', [P('Hehler', 'https://www.powerpyx.com/gta-6-all-fence-locations-how-to-fence-stolen-goods/')], W, 'Im Flamingo-Abschnitt von PowerPyx steht 200.000 $.'),
 ('Story & Aufgaben', 'Schmuck verkauft', '100.000 $', '2 %', '', [], None, None),
 ('Story & Aufgaben', 'Markierte Scheine gewaschen', '250.000 $', '2 %', 'Du brauchst den Farbpatronen-Störsender aus Kap. 3 „Credit Check“.', [], None, None),
 ('Story & Aufgaben', 'Tresore ausgeraubt', '8 / 8', '2 %', 'Ab Kap. 4 „That’s Where the Money Is…“.', [], None, None),
 ('Story & Aufgaben', 'Fahrzeuge verkauft', '200.000 $', '2 %', 'Ab Kap. 2 bei Moses. Randys Wunschliste zahlt mehr.', [], None, None),
 ('Erkundung & Aktivitäten', 'Kenton-Sets', '5 / 7', '1 %', 'Tauchplätze mit dem Metalldetektor.', [P('Kenton-Sets', 'https://www.powerpyx.com/gta-6-all-kenton-sets-locations-search-the-dive-sites/')], None, None),
 ('Erkundung & Aktivitäten', 'Sammelkarten-Sets', '15 / 18 vollständige Sets', '1 %', 'Mindestens 372 Karten.', [P('Kartensets', 'https://powerpyx.com/gta-6-all-collectible-card-sets-locations')], None, None),
 ('Erkundung & Aktivitäten', 'WAiNK-Orte', '100 / 108', '1 %', 'Landmarks 31, Kuriositäten 35, Skulpturen 23, Peewees-Plakate 4, No-Flusher-Tags 15.', [P('Landmarks', 'https://www.powerpyx.com/gta-6-all-landmark-scan-locations/')], None, None),
 ('Erkundung & Aktivitäten', 'Unterwasser-Entdeckungen', '33 / 33', '1 %', '', [P('Unterwasser', 'https://powerpyx.com/gta-6-all-underwater-discoveries-locations')], None, None),
 ('Erkundung & Aktivitäten', 'Magazine / Bücher / Comics', '30 / 34', '1 %', '27 Lesestoffe und 7 Bücher-Tauschregale.', [P('Magazine', 'https://www.powerpyx.com/gta-6-all-magazines-books-comics-locations/')], None, None),
 ('Erkundung & Aktivitäten', 'Meditationen', '15 / 18', '1 %', '10 Orte, die Orte 2–10 zählen je einmal für Jason und für Lucia.', [P('Meditation', 'https://powerpyx.com/gta-6-all-meditation-spot-locations')], None, None),
 ('Erkundung & Aktivitäten', 'Kokain-Flamingos', '100 / 125', '1 %', 'Pinke Flamingos mit schwarz-weißem Schnabel. Auf den Körper schießen, das Kokain beim Hehler verkaufen.', [P('Flamingos', 'https://www.powerpyx.com/gta-6-all-cocaine-flamingo-locations/')], None, None),
 ('Erkundung & Aktivitäten', 'Einzigartige Playlists', '2 / 2', '1 %', 'Plakate mit WAiNK scannen.', [], None, None),
 ('Erkundung & Aktivitäten', 'Entdeckte Styles', '70 / 79', '1 %', 'Jason-Magazin 13, Lucia-Magazin 15, Tattoos aus Magazinen 17, Luxusuhren 34.', [], None, None),
 ('Erkundung & Aktivitäten', 'Einzigartige Rennen gewonnen', '30 / 40', '1 %', '', [P('Rennen', 'https://www.powerpyx.com/gta-6-all-unique-race-locations-racing-activities/')], None, None),
 ('Erkundung & Aktivitäten', 'Renn-Herausforderungen Gold', '10 / 13', '1 %', '', [], W, 'Push Square (noch in Arbeit) nennt 30.'),
 ('Erkundung & Aktivitäten', 'Schießstand Gold', '42 / 42', '1 %', '14 Herausforderungen × 3 an 2 Schießständen (Griffin und Rodgers). Der Tagespass kostet 5 $.', [], None, None),
 ('Erkundung & Aktivitäten', 'Videospiele', '4 / 4', '1 %', 'Jedes Spiel einmal starten reicht.', [], None, None),
 ('Erkundung & Aktivitäten', 'Billard-Gegner', '5 / 7', '1 %', '', [], None, None),
 ('Erkundung & Aktivitäten', 'Minigolf', '2 / 3', '1 %', 'King Gator, Frontier, Dino Golf Challenge. Normales Golf zählt nicht.', [], None, None),
 ('Erkundung & Aktivitäten', 'Basketballkörbe', '90 / 100', '1 %', '', [], None, None),
 ('Erkundung & Aktivitäten', 'Drohnen-Zeitrennen', '42 / 42', '1 %', 'Top Fun: 14 Orte × 3.', [P('Drohnen', 'https://www.powerpyx.com/gta-6-all-top-fun-drone-race-time-trial-locations/')], None, None),
 ('Erkundung & Aktivitäten', 'Stunts', '300 / 397', '1 %', '130 Stuntsprünge, 202 Unter-Brücken-Flüge, 40 Messerflüge, 25 BASE-Sprünge.', [P('Stuntsprünge', 'https://www.powerpyx.com/gta-6-all-stunt-jump-locations/'), P('Unter Brücken', 'https://www.powerpyx.com/gta-6-all-under-the-bridges-locations/'), P('Messerflüge', 'https://www.powerpyx.com/gta-6-all-knife-flight-locations/'), P('BASE-Sprünge', 'https://www.powerpyx.com/gta-6-all-base-jump-locations/')], None, None),
 ('Erkundung & Aktivitäten', 'Herausforderungen', '70 / 80', '1 %', '8 Kategorien mit je 10: Kampf, Kriminell, Erkundung, Fitness, Shopping, Sport, Überleben, Fahrzeug.', [P('Herausforderungen', 'https://www.powerpyx.com/gta-6-all-challenges-guide/')], None, None),
 ('Erkundung & Aktivitäten', 'Brets Jagd-Decks', '15 / 15', '1 %', 'Nur als Jason, ab Kap. 2 „Veteran Hunted“.', [P('Jagd-Decks', 'https://www.powerpyx.com/gta-6-all-brets-target-decks-locations-brets-hunts/')], None, None),
 ('Entdeckung', 'Basis-Fahrzeuge gescannt', '200 / 277', '1 %', 'Standouts zählen nicht. Mit WAiNK scannen.', [], None, None),
 ('Entdeckung', 'Standardwaffen', '50 / 66', '1 %', 'Die Waffe einmal in der Hand halten reicht. Nahkampf- und Wurfwaffen zählen mit.', [], None, None),
 ('Entdeckung', 'Tiere studiert', '100 / 255', '1 %', 'Mit dem Fernglas betrachten reicht. Vögel und Fische zählen mit.', [], None, None),
]
for i, (sec, t, goal, wgt, hint, links, st, note) in enumerate(H, 1):
    add(id=f'h{i}', cat='hundert', group=sec, num=i, title=t, sub=f'Ziel: {goal} · Gewicht {wgt}', facts={'Ziel': goal, 'Anteil am 100 %': wgt + ' (Gewichtung laut GTABase, unbestätigt)'},
        text=hint, status=st, note=note, tags=['100', 'hundert', 'checkliste', 'komplett'] + t.lower().split(), src=links + S_100, hundred=True)
add(id='h_info', cat='hundert', group='Wichtig', title='So funktioniert die 100 %-Liste', check=False, video=False,
    steps=['Die Liste ist bis zum Ende der Story verborgen und steht dann unter Pause → Fortschritt → Statistiken → 100 % Abschluss.',
           'Bei 100 % gibt es die Gold-Trophäe „A Long Road“.',
           'Keine Zeile ist endgültig verpassbar, weil jede Kategorie Reserve hat.',
           'Verpassbare Einzelinhalte: Shirleys 2 Besorgungen (Kap. 1), Race Against Yago, die Balkon-Meditation (Kap. 1), Pick up Shayna, No Paws Clause und die 1010-Wandbilder.',
           'Es gibt keine Wiederholung von Missionen und kein New Game+. Es gibt 15 manuelle Speicherplätze und 1 Autosave. Vor großen Coups manuell speichern.'],
    tags=['100', 'verpassbar', 'missable', 'speichern'], src=S_100)

# ---------- Nebenmissionen ----------
SF = [
 ('Dr. Merle / No Flushers', None, 'The Final Flush (Treffen bei Frank’s Waffles)', True), ('Freddie', None, 'Retest Freddie’s Defenses', True),
 ('Dodos-Rising-Demonstranten', None, 'Bring Out the Chimp · Sisters of the Sea · Twin Flames (Fracking-Gelände) · Dodo Rise', True), ('Scarlet', None, 'Scarlet Sun', False),
 ('Shirley', 1, 'Get Shirley’s Rum · Steal the Scooter. VERPASSBAR, nur in Kapitel 1!', False),
 ('Kenton Rees', 1, 'Search the Dive Sites · Check in with Kenton · Maritime Dispute (Kap. 3, Trophäe „This Was No Boat Accident“)', False),
 ('Cal', 1, 'Catch a Bigger Fish: Angeln, Trophäe „Baited My Tackle“', False),
 ('Kirk', 1, 'Search for the Skunk Ape (nachts) · Search for Tree Effigies · Help Kirk Find Mr. Mangrove (nachts). Endet in Kap. 2.', True),
 ('Kyle', 2, 'Check Out McKittrick Farm · Collect Chemicals for Kyle · Buddy?', True), ('Alvan', 2, 'Gellhorn’s Missing Tourists · Missing Person (Trophy Room)', True),
 ('Moses', 2, 'Steal Vehicles for Moses · Collect Moses’ Gift', False), ('Bret Vogel', 2, 'Veteran Hunted (nur Jason) · danach die 15 Jagd-Decks', False),
 ('Billy', 2, 'Thrillbillies (Mud Club) · Twist Wrist, Smash, Grab · Mall Rats · The Impaler · Hometown Heroes (Trophäe „The Lone Rider“)', False),
 ('Wyman', 2, 'Find Cars for Wyman: 5 Autos, nur Ultimate Edition', False),
 ('Yago', 3, 'Join a Street Race · Bumper to Bumper (Jason) · Race Against Yago (zeitbegrenzt, VERPASSBAR) · Brother to Brother (Jason)', True),
 ('Andy', 3, 'Nur Lucia: Climbing the Cellerichain 1–3 · Pay the Cellerica Fee · Peach! · Read the Label · Puff Puff Pass (Trophäe „Road to Rehabilitation“)', False),
 ('Yasmani', 3, 'Jewelry Jobs · ATM Jobs · Payday Loan Jobs · Steal the Gold Blammer · Bank Jobs · That’s Where the Money Is… · Tail the Security Van', False),
 ('Randy', 3, 'Randys Wunschliste · Steal the Coquette D10 · Dale Mamba · Mansion Thrax · Delivery Day (Trophäe „Supply & Demand“) · Collect the Tempesta. Belohnung: Garage Domestic Timbers.', False),
 ('Tyrone', 3, 'Take Out Kitty Litter (Labore) · Spin On This (Trophäe) · Tyrone’s Gift', False), ('Dunk', 3, 'Dunk’s Robbery Tips', False),
 ('Papa Audacity / Unknown Stuntman', 3, 'The Unknown Stuntman · Trial by Tire · Quit Your Job, Sell Your House · AudaCity Stunts · Catching a Whale · The Audacity', True),
 ('Eddie Acosta', 4, 'Attend Eddie Acosta’s Party', False), ('Pilot Pete', 4, 'Nur Jason: The Last Mile: Passing the Torch · The Last Mile: Backseat Pilot · Pete’s Deliveries (Southpoint Airfield)', True),
 ('Shayna', 4, 'Pick up Shayna: nur Lucia, VERPASSBAR', False),
 ('Geheim: Furries', None, 'No Paws Clause, VERPASSBAR', False), ('Geheim: Mind Maze Mushroom', None, 'Nicht markiert', False), ('Geheim: Hyde Island Kidnapper', None, 'Nicht markiert', False),
 ('Geheim: Präsident Russo', None, 'Brainwashing', False), ('Geheim: UFO', None, 'Trophäe „The Truth Is Out There“', False),
]
for i, (who, ch, ms, trophy) in enumerate(SF):
    add(id=f'sf{i}', cat='neben', group='Strangers & Freaks / Handlungsstränge', title=who, sub=('Kapitel %d' % ch if ch else 'jederzeit') + (' · zählt für Trophäe' if trophy else ''),
        chapter=ch, text=ms, status=W if i == 0 else None, note='Für die Silber-Trophäe „Strangers & Freaks“ brauchst du 8 zählende Stränge (PowerPyx markiert 9). Die Angaben zur Gesamtzahl der Nebenmissionen schwanken zwischen 26 und über 60.' if i == 0 else None,
        tags=['nebenmission', 'strangers', 'freaks', 'side', who.lower()] + (['verpassbar'] if 'VERPASSBAR' in ms else []), src=S_SF, hundred=True)
MED = [('Jasons Balkon', 'Nur Lucia, Kap. 1, VERPASSBAR. Wenn verpasst, ersetzt „Learn to Meditate Together“ ihn in Kap. 2.', 'Key Lento'),
       ('Smooth Sand', 'Sandbank vor der Westküste von Capri (Mariana)', 'Capri'), ('Swamp', 'Steg am Aussichtsturm, Buckskin Swamp (Kelly)', 'Pelican Valley'),
       ('Worn Stone', 'Ufer des Emerald River, Camp Moonflower (Kelly)', 'Ambrosia'), ('Red Rocks', 'Bahnübergang im Manifest Canyon (Kelly)', 'Ambrosia'),
       ('Water Wheel', 'Ruine der Papiermühle, Süd-Moreau (Lummox)', 'Millport'), ('Jutting Cliff', 'Turm über einer Mine, Mount Kalaga NP', 'Mount Kalaga'),
       ('Waterfall', 'Nordwestlich von Tallaloko (Lummox)', 'Lake Tallaloko'), ('Seaside', 'Felsen östlich von Waning Sands (Leonard)', 'Waning Sands'),
       ('Ascent Mountain', 'Steinkreis auf dem Gipfel des Mount Kalaga. Erscheint erst, wenn alle anderen Orte erledigt sind.', 'Mount Kalaga')]
for i, (nm, where, reg) in enumerate(MED, 1):
    add(id=f'med{i}', cat='neben', group='Meditationsorte (10)', num=i, title=nm, where=where, pos=pos(reg), region=reg, chapter=1 if i == 1 else None,
        tips=['Alle Orte ergeben die Trophäe „Positive Mental Attitude“. Die Orte 2–10 je einmal als Jason und als Lucia (18 insgesamt).'] if i == 1 else [],
        tags=['meditation', 'meditieren', 'fundort', reg.lower()], src=[P('Meditationsorte', 'https://powerpyx.com/gta-6-all-meditation-spot-locations')], hundred=True)
DECK = [('Weißwedel-Hirschkuh und -Bock (Gebiet Kalaga)', 'W-22 + 885 $'), ('Weißer Truthahn, Fleckenskunk, Wildschwein', '2.350 $'), ('Agakröte, Nutria, Nilwaran (Sumpf)', '920 $'),
        ('Goldfuchs, Diamant-Klapperschlange, Gürteltier', '3.100 $ + Kleidung'), ('Schwarzer Kojote, Schwarzfuchs, Schwarzer Panther', '7.250 $'), ('Krokodil, Wassermokassinotter, Sumpfkaninchen', '1.100 $'),
        ('Albino-Waschbär (nachts), Kanadagans, Flussotter', '3.755 $'), ('Opossum (nachts), gefleckter Eber, Schwarzbär', '3.500 $'), ('Dosenschildkröte, Blauer Leguan, Schwarzer Rotluchs', '5.100 $ + SMS-01 + Hemd'),
        ('Bisamratte, Florida-Ente, Albino-Alligator', '5.600 $'), ('Roter Leguan, Weichschildkröte, Schecken-Bock', '4.000 $'), ('Silberkojote, Baumwollschwanzkaninchen, Albino-Kaiman', '6.900 $'),
        ('Einzigartiger Panther: Belpoint Island westlich von Capri', '15.000 $'), ('Einzigartiger Kojote: Graben nördlich von Belville', '16.750 $'), ('Einzigartiger Weißfuchs: Feld zwischen Highway und Emerald Springs', '18.250 $ + Brets Rebel-Truck')]
for i, (animals, rew) in enumerate(DECK, 1):
    add(id=f'deck{i}', cat='neben', group='Brets Jagd-Decks (15, nur Jason)', num=i, chapter=2, title=f'Deck {i}', sub=rew, text='Tiere: ' + animals,
        tips=['Freischaltung nach „Veteran Hunted“ (Kap. 2). Nimm W-22, SM-69 oder Mediator. Die Kadaver müssen „Gut“ oder „Makellos“ sein. Bei starkem Regen verschwinden die Tiere.'] if i == 1 else [],
        tags=['jagd', 'bret', 'deck', 'tier', 'hunting'], src=[P('Jagd-Decks', 'https://www.powerpyx.com/gta-6-all-brets-target-decks-locations-brets-hunts/')], hundred=True)
LEG = [('Panther', 'Belpoint Island (Mariana)', 'Capri'), ('Schwarzbär', 'Südlich von Hamlet (Mariana)', 'Hamlet'), ('Alligator', 'Zwischen Wetman Bay und Cottonmouth Lake (Mariana)', 'Grassrivers'),
       ('Golfplatz-Alligator', 'Leaf Links, 4. Grün, früh morgens (Vice-Dale)', 'Leaf Links'), ('Kojote', 'Nördlich von Belville (Leonard)', 'Belville'),
       ('Weißfuchs', 'Bei der Howe Dairy, Emerald Springs (Kelly)', 'Ambrosia'), ('Wildschwein', 'Radar am Wild Hog Point (Kelly)', 'Pelican Valley'),
       ('Sumpf-Alligator', 'Buckskin Swamp (Kelly)', 'Pelican Valley'), ('Bock', 'Nordöstlich von Grayson (Lummox)', 'Mount Kalaga')]
for i, (nm, where, reg) in enumerate(LEG, 1):
    add(id=f'leg{i}', cat='neben', group='Legendäre Snapmatic-Tiere (9)', num=i, title=nm, where=where, pos=pos(reg), region=reg, status=W if i == 1 else None,
        note='Die Herausforderung „Legendary Hunter“ spricht von 8 einzigartigen Tieren.' if i == 1 else None,
        tips=['Den Hinweis dazu gibt dir vorher Bret. Bei Regen erscheinen die Tiere nicht. Belohnung ca. 6.400–28.000 $.'] if i == 1 else [],
        tags=['tier', 'legendaer', 'jagd', 'snapmatic', 'fundort'], src=[P('Legendäre Tiere', 'https://www.powerpyx.com/gta-6-all-unique-snapmatic-animal-locations-legendary-animals/')])
GANGS = [('Kingfishers', 'Fishing Shacks, Sunrise RV Park, Manatee Motel'), ('Kolts & Associates', 'Kingpin Bowling (Trophäe „Let’s Go Bowling“), June Warehouse, La Cascara Motel, Brooks Boatworks, Stash House'),
         ('M7', 'Compound, Weed Grow'), ('La Polilla Negra', 'Palmer Fishing Warehouse, Watson Bay Safehouse'), ('Final Chapter', 'Farm Fix Meth Lab, Biker Hideout, Hog Stars Garage, Irons Building Supply'),
         ('San4San', 'Sound4Sond Studio, La Perle Trap House, Illegal Sneaker Trade, JanJak’s Garage, Parlor Apartments'), ('PTT Youngin$', 'Southside Trap House, Kamar Devon Community Center'),
         ('Guardia Brothers', 'Saber Shipping Yard, Casa Guardia, Saber Shipping Facility'),
         ('Andere Kriminelle (13)', 'Exotic Animals Front, Mill Station Radar Base, Industrial Weed Grow, Slator Towing, Leonida Carrier Warehouse, Cigar Import Front, Chatfield Storage, Ocean Beach Lab, Vespucci Mansion, Gas Station Meth Front, Walker Farm, Backroom Weed Front, Carter Mining Boathouse')]
for i, (g, ops) in enumerate(GANGS):
    add(id=f'gang{i}', cat='neben', group='Gang-Operationen (39)', title=g, text='Operationen: ' + ops, tips=['Mindestens eine Operation pro Gang ergibt die Trophäe „Pest Control“.'] if i == 0 else [],
        tags=['gang', 'operation', 'illegal', 'raub'], src=[P('Gang-Operationen', 'https://www.powerpyx.com/gta-6-all-illegal-gang-operations-locations/')], hundred=True)
BANKS = [('Kleine Banken (14)', 3, 'Mariana: Fleeca Key Lento, Shorefront Watson Bay, Gibson Brothers. Vice-Dale: Lombank Peacock Bay, Fleeca Peacock Bay, Shorefront Downtown, Shorefront Rockridge, Lombank Bayside, Fleeca Washington Beach, Lombank Ocean Beach, Fleeca Ocean Beach, Shorefront Ocean Beach. Leonard: Druthers State Bank. Kelly: Shorefront Ambrosia. Beute 5.000–45.000 $. Kasse UND Tresor leeren.'),
         ('Große Tresore (8)', 4, 'Fleeca VCIA, Fleeca Tequesta, Lombank Downtown, Fleeca Downtown, Lombank Ocean Beach, Fleeca Ocean Beach, ein zweites Lombank Ocean Beach, Shorefront Ocean Beach. Beute 65.000–205.000 $. Einem Geldtransporter folgen, Yasmani verkauft Tipps für 10.000 $. Ein Tresorraub bringt 4 Sterne. Bei 5 Tresoren gibt es die Trophäe „Maximum Withdrawal“.'),
         ('Payday Loans (7)', 3, 'Quick Buck Hamlet, Payline Loans 247, Payday Loans Southside, Payday Loans Little Cuba (15.000–25.000 $), Payday Loans Rockridge, Quick Buck La Perle, Cash Flow (Kelly).'),
         ('Smash ’N’ Grabs (35)', 2, 'Mariana: The Siren’s Chest, Timeless Peculiars, Victoria Lee Jeweler. Leonard: Brilliant Cuts, Skala, Kowalski. Kelly: Buck’s Jewelry & Pawn, Avery Pawn, Florence & Co. Die übrigen 26 liegen in Vice-Dale, z. B. Hamlet Pawn, Vice City Pawn, Down Town Pawn, Fast Cash, Crown Jewels, Rococo Rich.')]
for i, (t, ch, txt) in enumerate(BANKS):
    add(id=f'bank{i}', cat='neben', group='Überfälle', title=t, chapter=ch, text=txt, tags=['raub', 'bank', 'ueberfall', 'tresor', 'juwelier', 'pfandhaus'],
        src=[P('Bank-Jobs', 'https://www.powerpyx.com/gta-6-all-bank-jobs-locations-bank-vaults/'), P('Payday Loans', 'https://www.powerpyx.com/gta-6-all-payday-loans-jobs-locations/'), P('Smash ’N’ Grabs', 'https://www.powerpyx.com/gta-6-all-smash-n-grabs-locations/')], hundred=True)
# Raubzuege
add(id='heist1', cat='neben', group='Große Coups (Story)', chapter=3, title='The Cartel Heist', sub='Ende Kapitel 3 · Sinfrontera National Bank, Tequesta', pos=pos('Tequesta'),
    steps=['Vorbereitungen: Company Property, The Missing Link, Safe Word, Hidden Charges. Der Planungsraum ist in Stockyard.',
           'Ablauf: Ladungen an den Funkmasten (ca. 11 Minuten), Lobby kontrollieren, mit Nicole den Tresor aufbohren, Polizei und SWAT abwehren, Nicole über die Lieferzone rausbringen, Flucht im Bus über den Freeway.',
           'Perfekter Lauf: leise raus, Nicole überlebt, Bewertung „Professional“ (keine bewaffneten Gegner töten). Wenn du laut vorgehst, kann Nicole sterben.'],
    facts={'Auszahlung': 'ca. 120.000 $', 'Trophäe': 'Break the Bank'}, status=W, note='Auszahlung: andere Seiten nennen 150.000 $ als erste Zahlung.', check=False,
    tags=['heist', 'coup', 'bank', 'raub', 'kartell'], src=[{'name': 'games.gg – Cartel Heist', 'url': 'https://games.gg/grand-theft-auto-vi/guides/grand-theft-auto-6-the-cartel-heist-walkthrough-payout-vault/'}, {'name': 'GameLeap – Heists', 'url': 'https://www.gameleap.com/articles/gta-6-heists-list'}])
add(id='heist2', cat='neben', group='Große Coups (Story)', chapter=4, title='VCIA Takedown', sub='Ende Kapitel 4 · Flughafen', pos=pos('Vice City Airport'),
    steps=['11 Vorbereitungen: Making Gainz, Too Much Baggage, Amateur Hour, Cash Injections, Dirty Work, Adventures in Babysitting, Power Play, Close Surveillance, Delivery Method, Team Building, Fully Catered. Dazu Dre’Quans „Headliners“.',
           'Vor dem Planungsraum manuell speichern.', 'Die Wein-Frage im Aufzug: Beide Antworten funktionieren.', 'Francisco an den Lkw-Türen erschießen, das spart später einen Kampf.',
           'Omar verschonen bringt den „Restrained“-Bonus.', 'Das LMG 6 kannst du mitnehmen.', 'Bleib unentdeckt, sonst wird der Flughafen abgeriegelt.'],
    facts={'Auszahlung': 'fest 250.000 $ auf BuckMe, egal wie du entscheidest', 'Trophäe': 'Hi-Jacked'}, check=False, tags=['heist', 'coup', 'flughafen', 'raub', 'airport'],
    src=[{'name': 'GameLeap – Heists', 'url': 'https://www.gameleap.com/articles/gta-6-heists-list'}])
# Garagen
GAR = [('Mitchell Auto Center', '4.000 $'), ('Persistence Road', '7.600 $'), ('7th Avenue', '12.000 $'), ('Store n’ Bolt', '16.800 $ (ab Kap. 3 „Dubious Provenance“)'), ('Wyatt Motors', '21.600 $'),
       ('Vela Rota Drive', '24.000 $'), ('Bonita Court', '34.000 $'), ('Atlantic Court', '40.000 $')]
for i, (g, pr) in enumerate(GAR):
    add(id=f'gar{i}', cat='neben', group='Garagen kaufen (8)', title=g, sub=pr, chapter=2, tags=['garage', 'immobilie', 'kaufen', 'property'],
        status=W if i == 7 else None, note='Eine Quelle nennt 50.000 $.' if i == 7 else None,
        tips=['Kauf über die App „Vice City Real Estate“ nach Kap. 2 „Daily Driver“. Jede Garage hat 1 Stellplatz. Alle 8 kosten zusammen 160.000 $ und ergeben die Trophäe „Little Boxes“. Häuser kann man nicht kaufen.'] if i == 0 else [],
        src=[P('Garagen', 'https://www.powerpyx.com/gta-6-all-garage-locations/')])
GAR2 = [('Port Gellhorn Station', 'Kap. 2 „Daily Driver“', 2), ('Thompson Court (2 Plätze)', 'Kap. 4 „Company Cars“', 4), ('NE 15th Street (2)', 'Kap. 5 „Operation Salvage Glory“', 5),
        ('Pegassi Residences (3)', 'Kap. 5 „Operation Salvage Glory“', 5), ('Mcclane Garage', 'Garagentor in der offenen Welt, nach Kap. 1 „Unwanted Attention“', 1), ('Southside Storage', 'Alle 5 1010-Wandbilder (verpassbar!), dazu ein 1010 Cheetah', None),
        ('Domestic Timbers', 'Randys Handlungsstrang', 3), ('Diablo Roofing', 'Alle 112 Ahol-Street-Art-Objekte scannen', None), ('Del Rio Boulevard', 'Code 92665 von Vanessas Laptop, Bayside-Wohnung (Kap. 3)', 3),
        ('Paradise Garage', 'Ultimate Edition', None), ('Caledonia Boulevard', 'GTA+', None), ('Shore Court', 'VC-Retro-Paket', None)]
for i, (g, how, ch) in enumerate(GAR2):
    add(id=f'gr{i}', cat='neben', group='Garagen als Belohnung', title=g, sub=how, chapter=ch, tags=['garage', 'belohnung'], src=[P('Garagen', 'https://www.powerpyx.com/gta-6-all-garage-locations/')], check=i < 9)

# ---------- Sammelobjekte ----------
CARDS = [('Vice City Flamingos', 24), ('Vice City Narcos', 24), ('Vice City Manatees', 24), ('Vice City Club De Fútbol', 30), ('Liberty City Swingers', 24), ('Liberty City Penetrators', 24),
         ('Liberty City Wrath', 24), ('Los Santos Corkers', 24), ('Los Santos Panic', 24), ('Los Santos Pounders', 24), ('Backyard Wrestling', 12), ('America’s Next Top Hooker', 24),
         ('Delights Dancers', 18), ('Jack of Hearts Dancers', 36), ('Nine1Nine Dancers', 36), ('The Legends of Ratface', 36), ('Right Wing: America’s Hero', 36), ('Ed Comics Universe', 36)]
for i, (s, n) in enumerate(CARDS, 1):
    add(id=f'card{i}', cat='sammeln', group='Sammelkarten (480 in 18 Sets)', num=i, title=s, sub=f'{n} Karten', chapter=1,
        tips=(['Ab Kap. 1 „Gone Fishing“. Drinnen liegen die Karten auf Tischen und an Wänden, draußen in gelben Telefonkästen oder Werkzeugkisten. Manche Türen lassen sich erst nach Kap. 3 „Yasmani’s Jewelry Jobs“ aufbrechen. Bronze, Silber und Gold zählen getrennt. Doppelte Karten verkaufst du im Pfandhaus für 20 bis über 1.000 $. 3 Sets ergeben die Trophäe „Don’t Touch My Deck“.'] if i == 1 else [])
        + (['Das ganze Set schaltet den Filter-Cheat „Bubblegum“ frei.'] if i == 1 else []),
        tags=['karte', 'karten', 'card', 'sammelkarte', 'sammelobjekt'], src=[P('Kartensets', 'https://powerpyx.com/gta-6-all-collectible-card-sets-locations'), {'name': 'FinalBoss – Kartenkarte', 'url': 'https://finalboss.io/game/gta-6/map/collectible-cards'}, {'name': 'ConquestCapped – Karten-Fundorte', 'url': 'https://conquestcapped.com/guides/gta-6/card-locations/'}], hundred=True)
LM = [('Old Goliath', 'Ambrosia, Kelly', 'Ambrosia'), ('Vice City Sign', 'Three Toe Lake', 'Grassrivers'), ('Bonanza Giant', 'Bonanza, Lummox', 'Mount Kalaga'), ('Bobcat Key Experimental Home', 'Mariana', 'Bobcat Key'),
      ('Lawton Co. Paper Mill', 'Moreau', 'Millport'), ('Farmer Scrumpy’s Apple Orchard', 'Manifest Canyon', 'Ambrosia'), ('IAA’s Friends of Freedom', 'Downtown VC', 'Downtown'),
      ('Unidentified Building', 'Little Hardin Island, Leonard', 'Sharktooth Island'), ('Thicc Herbie', 'Abismo Key', 'Leonida Keys'), ('Riquezas Keys Radome', 'Leonida Keys', 'Big Pine'),
      ('Gellhorn Fun Fair', 'Port Gellhorn', 'Port Gellhorn'), ('Downtown Periscope', 'Downtown VC', 'Downtown'), ('St. Lucia Lighthouse', 'Little Hardin Island', 'Sharktooth Island'),
      ('Sky Ride', 'Emerald Springs', 'Ambrosia'), ('Pelican Valley Observation Tower', 'Grassrivers', 'Pelican Valley'), ('Outlaw’s Cabin', 'Moreau', 'Millport'), ('Belpoint Lighthouse', 'Belpoint', 'Capri'),
      ('Kalaga Lookout', 'Mount Kalaga', 'Mount Kalaga'), ('Grayson Cairns', 'Mount Kalaga NP', 'Mount Kalaga'), ('Hoffman Observatory', 'Nord-Kelly', 'Yorktown'), ('Dock Ring', 'Downtown', 'Downtown'),
      ('Grayson Assembly', 'Grayson, Lummox', 'Mount Kalaga'), ('Wild Hog Point Radar Base', 'Kelly', 'Pelican Valley'), ('Howe Dairy Farm’s Big Udder', 'Emerald Springs', 'Ambrosia'),
      ('Badger R&D Tower', 'Key Lento', 'Key Lento'), ('Aqua Stadium', 'Gloriana Key', 'Vice Beach'), ('Tucker’s Citrus Farms Water Tower', 'Kelly', 'Ambrosia'), ('Sahara Arena', 'Downtown', 'Downtown'),
      ('Fleeca Field', 'Rockridge', 'Rockridge'), ('Tallaloko Amphitheater', 'Tallaloko', 'Lake Tallaloko'), ('Courtland Park Stadium', 'Catalan Key', 'Starfish Island')]
for i, (nm, where, reg) in enumerate(LM, 1):
    add(id=f'lm{i}', cat='sammeln', group='WAiNK-Landmarks (31 von 108 Scans)', num=i, title=nm, where=where, pos=pos(reg), region=reg, status=U,
        note='Die Kartenposition ist grob, die Region abgeleitet. Die genaue Lage steht im Quellen-Link.',
        tags=['wainK', 'scan', 'landmark', 'sehenswuerdigkeit', 'fundort'], src=[P('Landmarks', 'https://www.powerpyx.com/gta-6-all-landmark-scan-locations/')], hundred=True)
for nm, url, n in [('Kuriositäten', 'https://www.powerpyx.com/gta-6-all-curiosities-scan-locations/', 35), ('Skulpturen', 'https://www.powerpyx.com/gta-6-all-sculptures-scan-locations/', 23),
                   ('Peewees-Plakate', 'https://www.powerpyx.com/gta-6-all-peewees-billboard-locations/', 4), ('No-Flusher-Tags', 'https://www.powerpyx.com/gta-6-all-no-flusher-tag-utility-markings-locations/', 15)]:
    add(id='wk_' + nm[:5], cat='sammeln', group='Weitere WAiNK-Scans', title=nm, sub=f'{n} Stück', text='Die Einzel-Fundorte stehen mit Karte im Quellen-Link.', tags=['wainK', 'scan', nm.lower()], src=[P(nm, url)], check=False)
MAGS = [('Orca A Whole Different Animal', 'Chicky’s Tiki Bar, Southwind'), ('Remote Strike', 'Dock-Gebäude nordöstlich von Chicky’s'), ('Dicked Down in Deep Space', 'Hof eines Hauses östlich von Coastal Auto Care, Key Lento'),
        ('RX Men', '247-Laden Key Lento'), ('Off the Hook', '247-Laden Key Lento'), ('¡BOMBAZO!', '247-Laden Hamlet'), ('Special Friends Force', '247-Laden Hamlet'), ('Body Copy', '247-Laden Hamlet'),
        ('Law and Litigation in Leonida', 'Wohnung westlich von Mariana’s Cafeteria, Hamlet'), ('Two Pricks in the Bush', 'Haus an der Nordwest-Straße von Capri. Die Bewohner sind feindlich!'),
        ('Driveshaft', 'Xero Food Mart, Southside VC'), ('PÊCHE', 'Xero Food Mart, Southside VC'), ('High Rollerz', 'Pavillon an der Nordspitze von Tequesta Retreat'),
        ('Passion B.C.', 'Motel östlich von Fast Cash, Little Cuba'), ('Ratface', 'Ron Stop’n’Snack, Little Cuba'), ('Ashes of Glory', 'Haus nördlich von Tyrones, La Perle'),
        ('Lights, Camera, Affirmative Action', 'Büro in Stockyard'), ('Children of Wizard Wang', 'Dr-Froogal-Laden, Stockyard'), ('Lethal By Design', 'Wohnung in Ocean Beach'),
        ('Endowed', 'Nördlichstes Haus in Leaf Links, am Pool, 1 Wache'), ('Help Me Help You Help Me', 'Belville, Haus nördlich von Peewees'), ('The Johnsons', 'Alpha Convenience, Gellhorn'),
        ('11:59', 'Eager Beaver Express, Port Gellhorn'), ('Foiled', 'Eager Beaver Express, Port Gellhorn'), ('Manly Gaze', 'Farmer Scrumpy’s Orchard'),
        ('The Cowboy’s Prayer is to Die Young', 'Jacob’s Tavern, Millport'), ('Trigger Happy', 'Büro im Holzfällercamp, Millport')]
MREG = ['Key Lento', 'Key Lento', 'Key Lento', 'Key Lento', 'Key Lento', 'Hamlet', 'Hamlet', 'Hamlet', 'Hamlet', 'Capri', 'Southside', 'Southside', 'Tequesta', 'Little Cuba', 'Little Cuba', 'La Perle',
        'Vice City', 'Vice City', 'Ocean Beach', 'Leaf Links', 'Belville', 'Port Gellhorn', 'Port Gellhorn', 'Port Gellhorn', 'Ambrosia', 'Millport', 'Millport']
for i, ((nm, where), reg) in enumerate(zip(MAGS, MREG), 1):
    add(id=f'mag{i}', cat='sammeln', group='Magazine, Bücher & Comics (27 + 7 Tauschregale)', num=i, title=nm, where=where, pos=pos(reg), region=reg,
        tags=['magazin', 'buch', 'comic', 'lesen', 'fundort'], src=[P('Magazine', 'https://www.powerpyx.com/gta-6-all-magazines-books-comics-locations/')], hundred=True)
KEN = [('Etica Laxa', 5, 'nach „Island Dreams“'), ('De La Noche', 7, 'nach „Island Dreams“'), ('Urca De Cinco Torres', 6, 'nach „Check in with Kenton“'), ('Lujuriosa', 6, 'nach „Check in with Kenton“'),
       ('Urca De Santa Sierra', 6, 'nach „Check in with Kenton“'), ('Bobcat Dive Site', 6, 'Westküste Mariana, nach Kap. 3 „Maritime Dispute“'), ('Belpoint Strait', 5, 'nach Kap. 3 „Maritime Dispute“')]
for i, (nm, n, unl) in enumerate(KEN, 1):
    add(id=f'ken{i}', cat='sammeln', group='Kenton-Sets (7 Tauchplätze)', num=i, title=nm, sub=f'{n} Schätze · {unl}', chapter=1,
        tags=['kenton', 'tauchen', 'schatz', 'wrack', 'metalldetektor'], src=[P('Kenton-Sets', 'https://www.powerpyx.com/gta-6-all-kenton-sets-locations-search-the-dive-sites/')], hundred=True)
UW_M = ['Burg Facility 1', 'Burg Facility 4', 'Burg Facility 5', 'Wrecked Galleon', 'Downed Private Jet', 'Coral Farm', 'Nuestra Señora De Las Ética Laxa', 'Nuestra Señora De La Noche', 'Sunken Fishing Vessel',
        'Nuestra Señora Lujuriosa', 'Urca De Cinco Torres', 'Wrecked Submarine', 'Urca De Santa Sierra', 'Sunken Passenger Jet', 'Old Shipwreck', 'Submerged Fishing Boat', 'Freighter Wreck', 'Sunken Helicopter',
        'Wrecked Sailing Ship', 'Sunken Yacht', 'Sailboat Wreck', 'Sunken Fighter Plane', 'Nuestra Señora Del Ocio', 'Underwater Hotel', 'Trolley Car Reefs', 'Leonida Bay Carcass', 'Bobcat Key Carcass', 'Aquatic Bones', 'Capri Sound Carcass']
UW = [(x, 'County Mariana', 'Leonida Keys') for x in UW_M] + [('Burg Facility 3', 'County Kelly', 'Wetman Bay'), ('Selfie Circle', 'County Kelly', 'Wetman Bay'), ('Kraken Sculpture', 'County Vice-Dale', 'Vice Beach'), ('Burg Facility 2', 'County Leonard', 'Waning Sands')]
for i, (nm, cty, reg) in enumerate(UW, 1):
    add(id=f'uw{i}', cat='sammeln', group='Unterwasser-Entdeckungen (33)', num=i, title=nm, where=cty, region=reg,
        tips=['Tauchausrüstung findest du auf manchen Booten. Dublonen verkaufst du an Kenton.'] if i == 1 else [],
        tags=['unterwasser', 'tauchen', 'wrack', 'entdeckung'], src=[P('Unterwasser', 'https://powerpyx.com/gta-6-all-underwater-discoveries-locations')], hundred=True)
OTHER = [('Kokain-Flamingos', '125 (100 für 100 %)', 'Pinke Flamingos mit schwarz-weißem Schnabel. Auf den Körper schießen. 50 zerstörte schalten den Cheat „Aufblasbarer Flamingo“ frei.', 'https://www.powerpyx.com/gta-6-all-cocaine-flamingo-locations/'),
         ('Ahol Street Art', '112 Objekte', 'Alle scannen: Du bekommst die Garage Diablo Roofing.', None),
         ('1010-Wandbilder', '5, VERPASSBAR', 'Alle finden: Garage Southside Storage und ein 1010 Cheetah.', None),
         ('Fischarten', '35', 'Alle 35 ergeben die Herausforderung „Pro Angler“. 100 gefangene Fische schalten den Filter „Fisheye“ frei.', None),
         ('Basketballkörbe', '100 (90 für 100 %)', '', None), ('Einzigartige Playlists', '2 Plakate', 'Mit WAiNK scannen.', None), ('Arcade-Spiele', '4', 'Jedes einmal starten.', None),
         ('Tiere studieren', '255 (100 für 100 %)', 'Mit dem Fernglas. Vögel und Fische zählen mit.', None)]
for i, (nm, n, txt, url) in enumerate(OTHER):
    add(id=f'oc{i}', cat='sammeln', group='Weitere Sammelobjekte', title=nm, sub=n, text=txt, tags=['sammelobjekt', nm.lower()] + (['verpassbar'] if 'VERPASS' in n else []),
        src=([P(nm, url)] if url else []) + [S_DB], hundred=True)

# ---------- Trophaeen (Kurzbeschreibungen) ----------
TR = [('Vice Got a Price!', 'Platin', 'Alle anderen Trophäen'), ('Just Like Paradise', 'Bronze', 'Erste Mission in Kap. 1'), ('Paradise Lost', 'Bronze', 'Kapitel 1 beenden'),
      ('T**s Ass Drug Money', 'Bronze', 'Kapitel 2 beenden'), ('Vice City, Baby!', 'Bronze', 'Kapitel 3 beenden'), ('Top Of The World, Ma', 'Bronze', 'Kapitel 4 beenden'),
      ('You Gotta Know When to Get Off', 'Gold', 'Letzte Story-Mission'), ('Trust', 'Bronze', 'Story: Breakfast Run'), ('Break the Bank', 'Bronze', 'Story: The Cartel Heist'),
      ('Family Matters', 'Bronze', 'Story: Child’s Play'), ('DWNFALL', 'Bronze', 'Story: Headliners'), ('Hi-Jacked', 'Bronze', 'Story: VCIA Takedown'),
      ('Snow Storm', 'Bronze', 'Story: Operation Salvage Glory'), ('A Long Road', 'Gold', '100 % Abschluss'), ('Cunning Stunts', 'Silber', '250 Stunts'),
      ('Master of None', 'Bronze', 'Alle 9 Aktivitätsarten ausprobieren'), ('The Shootist', 'Silber', 'Alle Gold-Medaillen am Schießstand'), ('Top Fun', 'Bronze', 'An allen 14 Orten ein Drohnenrennen gewinnen'),
      ('Earn Cash, Not Kudos', 'Bronze', '20 verschiedene Rennen gewinnen'), ('Baited My Tackle', 'Bronze', 'Cal beim Angeln schlagen'), ('Stick Fiddler', 'Bronze', 'Alle Level eines Arcade-Spiels'),
      ('Road to Rehabilitation', 'Bronze', 'Andys letzte Quest'), ('This Was No Boat Accident', 'Bronze', 'Maritime Dispute'), ('The Lone Rider', 'Bronze', 'Billys letzte Quest'),
      ('Strangers & Freaks', 'Silber', '8 zählende Handlungsstränge'), ('Supply & Demand', 'Bronze', 'Randys letzte Quest'), ('Spin On This!', 'Bronze', 'Tyrones zweite Quest'),
      ('Positive Mental Attitude', 'Bronze', 'Alle Meditationsorte'), ('Fair Game', 'Bronze', 'Ein einzigartiges Tier zu Bret bringen'), ('Don’t Touch My Deck', 'Silber', '3 Kartensets'),
      ('You WAiNKer!', 'Silber', '100 WAiNK-Scans'), ('One Last Thing', 'Bronze', '50 Herausforderungen'), ('Hot Together', 'Bronze', 'Mit Partner 4 Sterne abschütteln'),
      ('Retail Therapy', 'Bronze', 'Mit Partner 3 Läden hintereinander ausrauben, ohne die Fahndung zu verlieren'), ('Whip It Good', 'Bronze', '100 Fahrzeuge entdecken'),
      ('Gunslinger', 'Bronze', '5 Kills in einem einzigen Kampf-Fokus'), ('Catch Me If You Can', 'Bronze', 'Am Terminal ein Flugzeug stehlen und vom VCIA abheben'),
      ('Challenging Tank', 'Bronze', 'Panzer stehlen und damit Gegner beschießen (Mile Zero)'), ('Sneakthief', 'Bronze', 'Juwelier unentdeckt ausrauben'),
      ('Maximum Withdrawal', 'Silber', '5 Tresore ausrauben und entkommen'), ('A Classic Blitz Play', 'Bronze', 'Geldtransporter überfallen und entkommen'),
      ('The Goodtime State', 'Bronze', 'Den Nebel auf der ganzen Karte aufdecken'), ('Pest Control', 'Bronze', 'Je eine Gang-Operation bei allen 9 Gangs'),
      ('In The Beginning…', 'Bronze', 'Cocktail in der Ocean View Rooftop Bar'), ('Capital Offense', 'Bronze', 'Mit einem blauen Banshee durch ein Schaufenster eines Autohauses'),
      ('Let’s Go Bowling', 'Bronze', '3 Wertsachen in Kingpin Bowling, dann fliehen'), ('Personal Best', 'Bronze', 'Maximale Stärke mit beiden Figuren'),
      ('Actions Speak Louder', 'Bronze', '500 Aktionen im kriminellen Profil'), ('Bad Luck, I Guess', 'Bronze', 'Als Lucia erneut den Prolog-Payday-Loan ausrauben und zu Fuß fliehen'),
      ('The Truth Is Out There', 'Bronze', 'UFO-Easter-Egg'), ('Ten Pin', 'Bronze', 'In 60 Sekunden 10 Passanten vom Rad treten'), ('Dime on the Dollar', 'Bronze', '250.000 $ markierte Scheine waschen'),
      ('Treat Yo Self', 'Bronze', '100.000 $ in Läden ausgeben'), ('Little Boxes', 'Bronze', 'Alle 8 Garagen kaufen'), ('On the Spot', 'Bronze', '10 Fahrzeuge in der Scooter-Bros-App registrieren')]
STORY_CH = {'Just Like Paradise': 1, 'Paradise Lost': 1, 'T**s Ass Drug Money': 2, 'Vice City, Baby!': 3, 'Top Of The World, Ma': 4, 'Trust': 2, 'Break the Bank': 3, 'Family Matters': 4, 'DWNFALL': 4, 'Hi-Jacked': 4, 'Snow Storm': 5, 'You Gotta Know When to Get Off': 5}
for i, (nm, rank, cond) in enumerate(TR, 1):
    add(id=f'tr{i}', cat='neben', group='Trophäen / Erfolge (55)', num=i, title=nm, sub=f'{rank} · {cond}', chapter=STORY_CH.get(nm),
        tips=['55 Trophäen: 1 Platin, 2 Gold, 6 Silber, 46 Bronze. Laut PowerPyx gibt es keine verpassbaren Trophäen, eine andere Quelle nennt eventuell 1. Für alles brauchst du ca. 200 Stunden. Cheats deaktivieren Trophäen.'] if i == 1 else [],
        tags=['trophaee', 'erfolg', 'achievement', rank.lower()], src=S_TR, video=True)
# Zufallsereignisse
RE = {'Florida Man': 'Gasoline Bathtub, Caleb’s Manure Revenge, Banana Robbery, Mobility Scooter Robber, Hunter in a Deer Costume, Choke Challenge, The Gentrifier, Jimmy the Drunken Sailor, Drive-Thru Cheese Meltdown, Screaming Balcony Lady u. a.',
      'Verbrechen & Polizei': 'Insurance Fraudster, Kitty Litter Raid, Jason and Lucia Lookalikes, Bikini Robbers, Dancing on a Cop Car, Shirley’s Favours, Bridge Jump Dare u. a.',
      'Kulte & Sonderlinge': 'No Paws Clause, Hollow Earther, Swamp Witch, Birds Aren’t Real Shrine, Man in the Sewer, Former AI CEO u. a.',
      'Übernatürliches': 'Scarlet Sun, Demon Summoning Ritual, UFO Van Abduction, UFO Snipers, Bigfoot Prankster, Voice in the Tall Grass, The Leviathan u. a.',
      'Tiere': 'Cool Dog, Tiger in the Van, Boar Ambush, Jumbo the Gator, Exploding Beached Whale, Shark vs Cocaine Boat, Talking Parrot, Bear in a Dumpster, Mutant Crocodile u. a.',
      'Unterwegs & auf See': 'Self-Driving Getaway, Bros on the Wonder Whale, WizzyJ!z Needs a Ride, Overpass Vandals u. a.'}
for i, (g, names) in enumerate(RE.items()):
    add(id=f're{i}', cat='neben', group='Zufallsereignisse (Auswahl)', title=g, text=names, status=U, check=False,
        note='Laut Entwicklern gibt es über 1.000 Begegnungen ohne Kartensymbol. Orte und Belohnungen sind meist unbekannt.' if i == 0 else None,
        tags=['zufallsereignis', 'random event', 'begegnung', 'encounter'], src=[{'name': 'Dexerto – NPC-Begegnungen', 'url': 'https://www.dexerto.com/wikis/gta-6/npc-encounter-locations/'}, {'name': 'GTABase – Karte Zufallsereignisse', 'url': 'https://www.gtabase.com/gta-6/map/?feature=random-event'}])
