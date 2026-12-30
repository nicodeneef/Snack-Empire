"""Bouwt de testversies voor de docent (privé-artifact): zonder databasesleutel, lettertypes ingebakken, start in de proefmodus.
Gebruik: python3 testversie/bouw.py <uitvoermap> [staart_spel_level5.html]
Maakt <uitvoermap>/spel/index.html en <uitvoermap>/rekentrainer/index.html. Eerst build.py en build_rekentrainer.py draaien.
Voor een nieuw level: maak een eigen staart (kopie van staart_spel_level3.html) die de vorige lessen als gespeeld invult."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', '..'); O = sys.argv[1]
lees = lambda *p: open(os.path.join(*p), encoding='utf-8').read()
kop = lees(H, 'kop.html')
def maak(bron, staart, titel, zoek, opslag, map_):
    s = lees(R, bron); k = re.sub(r'<title>.*?</title>', f'<title>{titel}</title>', kop); k = re.sub(r'(claude:search" content=")[^"]*', lambda m: m.group(1) + zoek, k)
    s = k + s[s.index(':root{'):s.index('\nshowLogin();\n</script>')] + lees(H, staart)
    s = re.sub(r'const SUPABASE_ANON_KEY = "[^"]+"', 'const SUPABASE_ANON_KEY = ""', s).replace(*opslag)
    assert 'eyJhbGci' not in s, 'databasesleutel zit er nog in'
    os.makedirs(os.path.join(O, map_), exist_ok=True); open(os.path.join(O, map_, 'index.html'), 'w', encoding='utf-8').write(s); print(map_, len(s))
maak('frietbaas.html', sys.argv[2] if len(sys.argv) > 2 else 'staart_spel_level5.html', 'Frietbaas – testversie level 5', 'Testversie van het economiespel Van Zakgeld tot Frietbaas, level 5 (les 21 t/m 25). Je verkoopt patat naast een concurrent, leert over vraag en aanbod en doet aan marketing. Educatieve browsergame in groene cartoonstijl met een pixelschoolplein.', ("'frietbaas_proef_'", "'frietbaas_testles6_'"), 'spel')
maak('frietbaas-rekentrainer.html', 'staart_rekentrainer.html', 'Frietbaas Rekentrainer – testversie', 'Testversie van de Frietbaas Rekentrainer', ("'frietbaas_reken_proef'", "'frietbaas_reken_test'"), 'rekentrainer')
import shutil; [shutil.copy(os.path.join(R, f), os.path.join(O, 'spel')) for f in ('frietbaas-aftiteling.js', 'frietbaas-aftiteling-muziek.js')]
