"""Knop 'Makkelijkere sommen' in de Rekentrainer. Gebruik: python3 rekentrainer_lager.py <testversie/rekentrainer/index.html> [map]"""
import asyncio, sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for W in (1280, 390):
      g = await b.new_page(viewport={'width':W, 'height':844}); er = []; g.on('pageerror', lambda e: er.append(str(e)))
      await g.goto('file://' + sys.argv[1]); await g.wait_for_timeout(400)
      for t in ('btw', 'procenten'):
        await g.evaluate("t=>{state.t[t]={n:9,g:9,s:0,lv:1,m:false};practice(t)}", t); assert not await g.query_selector('#lager')
        await g.evaluate("t=>{state.t[t]={n:9,g:9,s:2,lv:3,m:true};practice(t)}", t)
        if len(sys.argv) > 2 and t == 'btw': await g.screenshot(path=f'{sys.argv[2]}/lager_{W}.png', full_page=True)
        for lv in (2, 1):
          await g.click('#lager'); st = await g.evaluate("t=>[state.t[t].lv,state.t[t].s,state.t[t].m,cur.id]", t); assert st == [lv, 0, True, t], st
        assert not await g.query_selector('#lager')
      await g.evaluate("()=>{TOPICS.forEach(x=>state.t[x.id].lv=2);practice('mix')}"); i = await g.evaluate('cur.id'); await g.click('#lager')
      assert await g.evaluate('[cur.id,cur.mode,state.t[cur.id].lv]') == [i, 'mix', 1]
      print(W, 'OK', er, await g.evaluate('document.documentElement.scrollWidth'))
asyncio.run(main())
