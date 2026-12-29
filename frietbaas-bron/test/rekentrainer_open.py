# Welke onderwerpen ziet een leerling als er 0, 1 of alle lessen van hoofdstuk 2 open zijn?
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for op in ([],[1],[1,2,3,4],[6],[6,7,8,9],[6,7,8,9,11],[6,7,8,9,11,12,13,14],[6,7,8,9,11,12,13,14,16,17,18,19]):
      pg=await b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('file:///home/claude/snack-empire/frietbaas-rekentrainer.html')
      r=await pg.evaluate("""async op=>{ sb={rpc:async(n,a)=>n==='game_is_unlocked'?{data:op.includes(+a.p_game.replace('klas2_dag',''))}:n==='game_load'?{data:{v:1,n:4,g:3,t:{noteren:{n:4,g:3,s:1,lv:1,m:false}}}}:{data:null}};
        session={student:{id:'a',name:'Anna Test',class:'2A'},pin:'0000',trial:false}; await start();
        const mix=new Set(); if(openTopics().length) for(let i=0;i<300;i++){practice('mix');mix.add(cur.id)} home();
        return [[...document.querySelectorAll('.tile2 .tt')].map(x=>x.textContent).join(', '), mix.size, document.querySelectorAll('.hkop').length]; }""",op)
      print(op,r,errs)
    await b.close()
asyncio.run(main())
