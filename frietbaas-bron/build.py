# Bouwt frietbaas.html uit de template + portretten.
# Gebruik: python3 build.py   (anon-sleutel van Supabase in omgevingsvariabele ANON of bestand anon.txt)
import json, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'frietbaas.template.html'), encoding='utf-8').read()
P = json.load(open(os.path.join(here, 'portraits.json')))
anon = os.environ.get('ANON') or open(os.path.join(here, 'anon.txt')).read().strip()
out = src.replace('__PORTRAITS__', json.dumps(P)).replace('__ANON__', anon)
open(os.path.join(here, '..', 'frietbaas.html'), 'w', encoding='utf-8').write(out)
print(len(out))
