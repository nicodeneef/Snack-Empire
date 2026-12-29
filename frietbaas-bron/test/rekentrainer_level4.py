"""Speelt de nieuwe onderwerpen van level 4 in de testversie (geen proefcode nodig). Gebruik: python3 rekentrainer_level4.py <testversie/rekentrainer/index.html> <map voor plaatjes>"""
import asyncio, re, sys
from pathlib import Path
from playwright.async_api import async_playwright
FILL = re.search(r'FILL="""(.*?)"""', (Path(__file__).parent / 'rekentrainer_spelen.py').read_text(), re.S).group(1)
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for W, H in [(1280, 860), (390, 844)]:
      pg = await b.new_page(viewport={'width':W, 'height':H}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
      await pg.goto('file://' + sys.argv[1]); await pg.wait_for_timeout(400); breed = 0
      await pg.screenshot(path=f'{sys.argv[2]}/{W}_start.png', full_page=True)
      for t in ['waarde', 'kostprijs', 'duurzaam', 'afschrijving', 'winst']:
        for st in (1, 2, 3):
          for k in range(12):
            await pg.evaluate("([t,s])=>{state.t[t].lv=s;state.t[t].s=0;practice(t)}", [t, st])
            assert await pg.evaluate("[...document.querySelectorAll('.legenda>div')].every(d=>d.offsetHeight<34)"), 'naam past niet in de legenda'
            if k == 0: await pg.screenshot(path=f'{sys.argv[2]}/{W}_{t}{st}_vraag.png', full_page=True)
            await pg.evaluate(FILL, k > 0)
            breed = max(breed, await pg.evaluate("document.documentElement.scrollWidth"))
            if k == 0: await pg.screenshot(path=f'{sys.argv[2]}/{W}_{t}{st}_fout.png', full_page=True)
            else: assert await pg.query_selector('.fb.good'), (t, st)
        await pg.evaluate("t=>{state.t[t]={n:0,g:0,s:0,lv:1,m:false};practice(t)}", t)
        for k in range(15): await pg.evaluate(FILL, True); await pg.evaluate("practice(cur.mode)")
        assert await pg.evaluate("t=>state.t[t].lv===3&&state.t[t].m", t), t
      print(W, 'breedste', breed, 'fouten', errs)
    await b.close()
asyncio.run(main())
