# Bouwt ../../frietbaas-aftiteling.js uit aftiteling.js + poppen.json + plaatjes.   Gebruik: python3 aftiteling/bouw_aftiteling.py
import json, os, base64, glob
H = os.path.dirname(os.path.abspath(__file__)); b = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
s = open(os.path.join(H, 'aftiteling.js'), encoding='utf-8').read()
s = s.replace('__POPPEN__', json.dumps(json.load(open(os.path.join(H, 'poppen.json'))), ensure_ascii=False)).replace('__HOOFDEN__', json.dumps({os.path.basename(p)[:-5]: b(p) for p in sorted(glob.glob(os.path.join(H, 'hoofden', '*.webp')))})).replace('__LEVELS__', json.dumps([b(os.path.join(H, f'level{n}.webp')) for n in range(1, 6)]))
open(os.path.join(H, '..', '..', 'frietbaas-aftiteling.js'), 'w', encoding='utf-8').write(s); print(len(s))
open(os.path.join(H, '..', '..', 'frietbaas-aftiteling-muziek.js'), 'w').write('window.AF_MUZIEK="' + b(os.path.join(H, 'muziek.mp3')) + '";')
