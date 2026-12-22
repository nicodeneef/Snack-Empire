# Van Zakgeld tot Frietbaas – bronbestanden

Bron van `../frietbaas.html` (economie klas 2, Gemini College Lekkerkerk).

- `frietbaas.template.html` – het spel; `__PORTRAITS__` en `__ANON__` worden bij het bouwen ingevuld.
- `portraits.json` – portretten als kleine webp (dezelfde als in het gepubliceerde spel).
- `build.py` – bouwt `../frietbaas.html`. De Supabase anon-sleutel staat ook in het gepubliceerde spel; hier via `ANON` of `anon.txt` (niet in de repo).
- `rekentrainer.template.html` + `build_rekentrainer.py` – de Frietbaas Rekentrainer (`../frietbaas-rekentrainer.html`); stijl wordt overgenomen uit de hoofdtemplate. Opslag: spelsleutel `klas2_reken`, zichtbaar in het begeleiderspaneel (kolom Rekentrainer).
- `test/` – Playwright-tests (Chrome): `final.py <seed>` speelt level 1 helemaal door; `schermafdrukken_vergelijken.py` voor voor/na-vergelijking.
- `lesbrieven/`, `noodopdrachten/` – scripts die de pdf's maken.

Bewust NIET in deze map: leerlingenlijst, inlogcodes, pincodes, begeleiderssleutels, proefcodes.
Ontwerpkeuzes: projectnotitie `claude/klas2-ontwerpkeuzes.md`.
