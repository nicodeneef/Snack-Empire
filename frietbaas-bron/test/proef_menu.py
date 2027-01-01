"""Menu in de proefmodus (begin, verder spelen, opnieuw beginnen), menu van een leerling en hoofdletters in de begeleiderssleutel.
Gebruik: python3 proef_menu.py <pad naar frietbaas.html> [map voor plaatjes]"""
import asyncio, sys
from playwright.async_api import async_playwright
M = sys.argv[2] if len(sys.argv) > 2 else None
LV = "[...document.querySelectorAll('#app .banner')].map(x=>x.textContent.trim().split(' ·')[0]).filter(x=>x.startsWith('Level')).join(' ')"
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for W in (1300, 390):
      pg = await b.new_page(viewport={'width':W, 'height':900}); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
      await pg.goto('file://' + sys.argv[1]); await pg.wait_for_timeout(1200); await pg.evaluate('localStorage.clear()')
      await pg.evaluate('startTrial()'); await pg.wait_for_timeout(1200)
      assert 'Ik ben meneer De Neef' in await pg.inner_text('#app'), 'nieuwe proefspeler begint niet bij les 1'
      for klaar, wil, lv in (([], 'dag 1', 1), ([1], 'dag 2', 1), ([1,2,3,4], 'checkpoint 1', 1), (list(range(1,6)), 'level 2, maand 1', 2), ([1,2,22], 'level 5, maand 3', 5), (list(range(1,26)), 'Kies een les', 5)):
        await pg.evaluate("k=>{state=freshState();state.avatar=0;k.forEach(n=>state.days[n]={done:true,bestStars:2,bestScore:70,flags:{}});return saveNow()}", klaar)
        await pg.evaluate('openMenu()'); await pg.wait_for_timeout(500)
        t = await pg.inner_text('.profile'); lvs = await pg.evaluate(LV); dicht = await pg.evaluate("!document.getElementById('andereLv').open")
        ok = wil in t and lvs.startswith(f'Level {lv}') and len(lvs.split('Level')) == 6 and dicht and await pg.evaluate("document.querySelectorAll('.day').length") == 25
        print(W, klaar[-1:] or 0, '|', ' '.join(t.split())[-60:], '|', lvs, '| breed', await pg.evaluate('document.documentElement.scrollWidth'), 'OK' if ok else 'BAD')
        if M: await pg.screenshot(path=f'{M}/{W}_{len(klaar)}.png', full_page=True)
      await pg.click('#andereLv>summary'); await pg.wait_for_timeout(200)
      await pg.click('#proefNieuw'); await pg.wait_for_timeout(300)
      if M: await pg.screenshot(path=f'{M}/{W}_vraag.png')
      await pg.get_by_text('Ja, opnieuw').click(); await pg.wait_for_timeout(1200)
      print(W, 'opnieuw', 'OK' if 'Ik ben meneer De Neef' in await pg.inner_text('#app') and not await pg.evaluate('Object.keys(state.days).length') else 'BAD')
      # leerling: les 1 t/m 7 open, 1 t/m 6 klaar
      await pg.evaluate("()=>{const st=freshState();st.avatar=0;[1,2,3,4,5,6].forEach(n=>st.days[n]={done:true,bestStars:2,bestScore:70,flags:{}});isOpen=async n=>n<=7;loadState=async()=>st;saveNow=async()=>{};loadRanking=()=>{};session={student:{id:'x',name:'Test Leerling',class:'2E'},pin:'0',trial:false};return openMenu()}"); await pg.wait_for_timeout(500)
      t = ' '.join((await pg.inner_text('.profile')).split()); lvs = await pg.evaluate(LV)
      print(W, 'leerling |', t[-60:], '|', lvs, 'OK' if 'Vandaag speel je level 2, maand 2' in t and lvs == 'Level 2 Level 1' and not await pg.query_selector('#andereLv,#proefNieuw,#tkOpen') else 'BAD')
      if W == 1300: # sleutel (nagemaakt): kleine letters, hoofdletter, sleutel mét hoofdletters, fout
        for typ, goed in (('geheim-1-test', 1), ('Geheim-1-test ', 1), ('EIGEN-Sleutel', 1), ('eigen-sleutel', 0), ('onzin', 0)):
          r = await pg.evaluate("async typ=>{sb={rpc:async(n,a)=>['geheim-1-test','EIGEN-Sleutel'].includes(a.p_key)?{data:[{label:'T',classes:['2A']}]}:{data:null,error:{message:'wrong_key'}}};teacher=null;teacherPanel=async()=>{};showTeacherLogin();document.getElementById('tKey').value=typ;await document.getElementById('tGo').onclick();return teacher?teacher.key:''}", typ)
          print('sleutel', repr(typ), 'OK' if bool(r) == bool(goed) else 'BAD')
      print(W, 'fouten', E); await pg.close()
    await b.close()
asyncio.run(main())
