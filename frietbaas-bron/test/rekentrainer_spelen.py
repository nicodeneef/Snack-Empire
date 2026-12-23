import asyncio, os, sys
from playwright.async_api import async_playwright
F='file:///home/claude/snack-empire/frietbaas-rekentrainer.html'
FILL="""(ok)=>{const q=cur.q;q.fields.forEach((f,i)=>{ if(f.kind==='mc'){const j=ok?f.opts.indexOf(f.ans):f.opts.findIndex(o=>o!==f.ans);document.querySelectorAll('[data-mc]')[j].click();}
 else {let v=f.kind==='fmt'?f.canon:(f.kind==='num'&&!f.eur?numNL(f.ans)+(f.pct?'%':''):(f.tol&&f.tol<0.005?vE(f.ans):eur(f.ans))); if(!ok) v='1'; document.getElementById('f'+i).value=v;}}); check();}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for W,H,tag in [(1280,860,'L'),(390,844,'M')]:
      mob=W<600
      pg=await b.new_page(viewport={'width':W,'height':H},device_scale_factor=2 if mob else 1,is_mobile=mob,has_touch=mob); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(F); await pg.wait_for_timeout(500); await pg.evaluate("()=>localStorage.clear()")
      await pg.screenshot(path=f'/tmp/rt_{tag}_login.png')
      await pg.fill('#lCode',os.environ['PC']); await pg.fill('#lPin',os.environ['PP']); await pg.click('#lGo'); await pg.wait_for_timeout(800)
      await pg.screenshot(path=f'/tmp/rt_{tag}_home.png',full_page=True)
      for tid in ['noteren','afronden','saldo','procenten','gemiddelde','maand','rente','lening','risico','netto','cirkel','minloon','lijn']:
        await pg.evaluate(f"()=>practice('{tid}')")
        # 5 goed -> level up, dan 1 fout
        for k in range(10):
          await pg.evaluate(FILL,True); await pg.evaluate("()=>practice(cur.mode)")
        await pg.evaluate(FILL,False); await pg.wait_for_timeout(200)
        if tid in ('procenten','saldo','maand','rente','lening','risico'): await pg.screenshot(path=f'/tmp/rt_{tag}_{tid}_fout.png',full_page=True)
        await pg.evaluate("()=>practice(cur.mode)")
        if tid in ('procenten','rente','lening','risico'): await pg.screenshot(path=f'/tmp/rt_{tag}_{tid}_vraag.png',full_page=True)
      # mix 30 random
      for k in range(30):
        await pg.evaluate("()=>practice('mix')"); await pg.evaluate(FILL,k%3!=0)
      await pg.evaluate("()=>{saveNow();home()}"); await pg.wait_for_timeout(300)
      await pg.screenshot(path=f'/tmp/rt_{tag}_home2.png',full_page=True)
      st=await pg.evaluate("()=>JSON.parse(localStorage.getItem('frietbaas_reken_proef'))")
      print(tag,'errors',errs,'n',st['n'],'g',st['g'],{k:(v['lv'],v['m'],v['n']) for k,v in st['t'].items()})
    await b.close()
asyncio.run(main())
