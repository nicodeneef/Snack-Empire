# Van Zakgeld tot Frietbaas – bronbestanden

Bron van `../frietbaas.html` (economie klas 2, Gemini College Lekkerkerk).

- `frietbaas.template.html` – het spel; `__PORTRAITS__` en `__ANON__` worden bij het bouwen ingevuld.
- `portraits.json` – portretten als kleine webp (dezelfde als in het gepubliceerde spel).
- `build.py` – bouwt `../frietbaas.html`. De Supabase anon-sleutel staat ook in het gepubliceerde spel; hier via `ANON` of `anon.txt` (niet in de repo).
- `rekentrainer.template.html` + `build_rekentrainer.py` – de Frietbaas Rekentrainer (`../frietbaas-rekentrainer.html`); stijl wordt overgenomen uit de hoofdtemplate. Opslag: spelsleutel `klas2_reken`, zichtbaar in het begeleiderspaneel (kolom Rekentrainer).
- `test/` – Playwright-tests (Chrome): `final.py <seed>` speelt level 1 helemaal door; `schermafdrukken_vergelijken.py` voor voor/na-vergelijking; `dag6.py <seed> <breedte> [map]` speelt level 2, maand 1 (les 6) door; `menu_en_paneel.py <map>` controleert menu en begeleiderspaneel met een nagemaakte database.
- `test/` level 2: `dag6.py` t/m `dag9.py`, `checkpoint2.py`, `menu_en_paneel.py`; Rekentrainer: `rekentrainer_sommen.js` (narekenen), `rekentrainer_spelen.py`, `rekentrainer_open.py`, `paneel_rekentrainer.py`.
- Rekentrainer: `rekentrainer_lager.py` test de knop "Makkelijkere sommen" (een stap terug, groen blijft).
- Rekentrainer level 5: `rekentrainer_level5.py`, zelfde gebruik als level 4.
- Rekentrainer level 4: `rekentrainer_level4.py <testversie/rekentrainer/index.html> <map>`.
- Rekentrainer level 3: `rekentrainer_level3.py <testversie/rekentrainer/index.html> <map>`. Grafieken en `MINLOON` haalt `build_rekentrainer.py` uit de hoofdtemplate; na een wijziging van het minimumloon dus beide bouwen.
- `lesbrieven/level1.py <map>` + `lesbrieven/level1/*.md`: alleen lesbrief 0 en les 5 (gewijzigd na 23-12-2026).
- `testversie/bouw.py` – maakt de testversies voor de docent (privé-artifact, zonder databasesleutel).
- `lesbrieven/level2.py <map>` + `lesbrieven/level2/*.md`, `noodopdrachten/mk.py <map>` (level 1), `noodopdrachten/level2.py <map>` en `noodopdrachten/uitleg.py` – maken de pdf's.
- `sql/README.md` – uitgevoerde databasewijzigingen.
- `anon.txt` ontbreekt na het clonen. Haal de (openbare) sleutel uit het gepubliceerde spel: `grep -oP 'SUPABASE_ANON_KEY = "\K[^"]+' ../frietbaas.html > anon.txt`.

Bewust NIET in deze map: leerlingenlijst, inlogcodes, pincodes, begeleiderssleutels, proefcodes.
Ontwerpkeuzes: projectnotitie `claude/klas2-ontwerpkeuzes.md`.

Level 2: in de code zijn de lessen dag 6 t/m 10; leerlingen zien "Maand 1 t/m 4" en "Checkpoint 2". Dagen met `soon:true` in `DAYS` zijn nog niet gebouwd.

Level 3: lessen dag 11 t/m 15 ("Level 3 · Maand 1 t/m 4" en "Checkpoint 3"). Alles is gebouwd; checkpoint testen met `checkpoint2.py <seed> <breedte> "" 2E goed 3`. Tests per les: `dag11.py` t/m `dag14.py <seed> <breedte> [map]`. De testversie voor level 3 gebruikt `testversie/staart_spel_level3.html`.
Minimumloon (les 13): alle bedragen staan in `MINLOON` in de template. Elk half jaar (1 januari en 1 juli) controleren op rijksoverheid.nl.
Level 5: lessen dag 21 t/m 25; les 25 is checkpoint 5 (`CP5_KENNIS`, `CP5_OPEN`, `cpBuild5`, `cpSlot`: na het inleveren de aftiteling), testen met `checkpoint2.py <seed> <breedte> "" 2E goed 5`. Test: `dag21.py`, `dag22.py`, `dag23.py` en `dag24.py <seed> <breedte> [map]`. De testversie gebruikt `testversie/staart_spel_level5.html`. De Gouden Puntzak staat in `state.frietjes`, de marketingkeuze in `state.marketing`, de opslag op cola in `state.opslag` en de voorraad blikjes in `state.cola`. De btw (les 23) staat in `state.potje` en telt niet mee voor de kas.

Pdf's level 4: `lesbrieven/level4.py <map>` + `lesbrieven/level4/*.md` (tekst uit het Claude Doc) en `noodopdrachten/level4.py <map>` (gebruikt de hulpfuncties uit `noodopdrachten/level3.py`).

Pdf's level 3: `lesbrieven/level3.py <map>` + `lesbrieven/level3/*.md` en `noodopdrachten/level3.py <map>`. De minimumloonbedragen staan daar ook in (`ML` in `noodopdrachten/level3.py`).

Stofkamcontrole level 1 (23-12-2026): bij een rekenvraag met `geheim:true` staat er "€ ?" in de scorebalk tot de vraag klaar is. Maak in checkpointvragen de foute antwoorden even lang als het goede, en laat een kennisvraag geen open vraag weggeven.

Terugkijken (23-12-2026, tijdelijk): met de proeflogin staat in het menu de knop "Terugkijken", waarmee je naar elk onderdeel van elke les springt. Leerlingen zien hem niet en er wordt niets opgeslagen. Weghalen: het blok `TERUGKIJKEN` in de template, de stijl `.tkbalk`/`.tklijst`/`.tkm`, de regels met `terug`/`tkOpen` in `saveNow`, `openMenu`, `logout` en `nextStep`, en `if (terug)` in `testversie/staart_spel_level3.html`. Testen: `test/terugkijken.py <breedte> <leeg|gespeeld> [map of -] [lessen]`.

## Getekende poppetjes en aftiteling
- Poppetje van de leerling: `avKop(a)`, `avatarSvg`, `avObj`, `chooseAvatar` in de template. Op het schoolplein blijft het een pixelpoppetje (`person`).
- Aftiteling: los bestand `../frietbaas-aftiteling.js`, muziek in `../frietbaas-aftiteling-muziek.js` (pas geladen na een klik). Bouwen: `python3 aftiteling/bouw_aftiteling.py`. In het spel: `aftiteling(klaar)`; de knop komt na checkpoint 5. Tests: `test/aftiteling.py` en `test/aftiteling_tijd.py`.
- `aftiteling/maken/` – scripts waarmee de poppetjes en het filmpje zijn gemaakt (paden van de werkomgeving).

Menu in de proefmodus (1-1-2027): eerstvolgende les op volgorde, andere levels dichtgeklapt, knop "Opnieuw beginnen". Test: `test/proef_menu.py <pad naar frietbaas.html> [map]`.
