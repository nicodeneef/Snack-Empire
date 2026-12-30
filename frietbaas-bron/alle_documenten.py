# Maakt alle pdf's voor Teams in één keer, met de code van de docent in de naam en op het blad.
# Gebruik: python3 alle_documenten.py <uitvoermap> [map met cp1..cp5, elk met maakN.py]
# De scripts van de checkpoints staan NIET op GitHub (zie de projectdocs checkpoint-papier-generator).
import asyncio, os, re, runpy, shutil, sys, tempfile, datetime
from playwright.async_api import Page
H = os.path.dirname(os.path.abspath(__file__)); UIT = os.path.abspath(sys.argv[1]); CP = sys.argv[2] if len(sys.argv) > 2 else None
DATUM = datetime.date.today().strftime('%d-%m-%Y')
def nieuw(b):  # oude naam -> (map, nieuwe naam, code)
    m = re.match(r'Lesbrief (?:0|level (\d)) - Voor alle lessen', b)
    if m: n = 5 * (int(m[1] or 1) - 1) + 1; return 'Lesbrieven', f'{n:02d} Lesbrief - Algemeen les {n} tm {n + 4}', f'Lesbrief {n:02d} algemeen'
    m = re.match(r'(Lesbrief|Noodopdracht) les (\d+) - (.+)', b)
    if m: return ('Lesbrieven' if m[1] == 'Lesbrief' else 'Noodopdrachten'), f'{int(m[2]):02d} {m[1]} - {m[3]}', f'{m[1]} {int(m[2]):02d}'
    m = re.match(r'Antwoorden noodopdrachten level (\d)', b)
    if m: n = 5 * (int(m[1]) - 1) + 1; return 'Noodopdrachten', f'{n:02d} Noodopdracht - Antwoorden les {n} tm {n + 4}', f'Noodopdracht {n:02d} antwoorden'
    m = re.match(r'Checkpoint (\d) op papier - (versie ([AB])|antwoorden)', b); n = int(m[1])
    return 'Checkpoints', f"{n:02d}{m[3] or ''} Checkpoint {n} (les {5 * n}) - {m[2]}", f"Checkpoint {n:02d}{m[3] or ''}" + ('' if m[3] else ' antwoorden')
zet, druk = Page.set_content, Page.pdf
async def set_content(self, html, **k): self._bron = html; return await zet(self, html, **k)
async def pdf(self, path=None, **k):
    map_, naam, code = nieuw(os.path.basename(path)[:-4]); h, n = re.subn(r"(<div class='top'><span>.*?</span><span>)(.*?)(</span></div>)", lambda m: m[1] + f"<span style='white-space:nowrap'>{m[2].split(' · ')[0]} · {code} · {DATUM}</span>" + m[3], self._bron, count=1, flags=re.S); assert n, naam
    await zet(self, h); r = await druk(self, path=path, **k); d = f'{UIT}/{map_}'; os.makedirs(d, exist_ok=True); shutil.copy(path, f'{d}/{naam}.pdf'); return r
Page.set_content, Page.pdf = set_content, pdf
def draai(p, *a):
    sys.argv = [p, *a]; sys.path.insert(0, os.path.dirname(p)); os.chdir(os.path.dirname(p)); runpy.run_path(p, run_name='__main__'); sys.path.pop(0)
T = tempfile.mkdtemp()
for n in range(1, 6): draai(f'{H}/lesbrieven/level{n}.py', T)
for n in range(1, 6): draai(f"{H}/noodopdrachten/{'mk' if n == 1 else f'level{n}'}.py", T)
if CP:
    for n in range(1, 6): draai(f'{os.path.abspath(CP)}/cp{n}/maak{n}.py', f'{H}/frietbaas.template.html', T)
