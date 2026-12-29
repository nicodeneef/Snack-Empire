import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1280,'height':800})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/snack-empire/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(1200)
        await pg.evaluate("""(()=>{
          const rk={v:1,n:34,g:28,last:new Date().toISOString(),t:{noteren:{n:10,g:9,s:5,lv:2,m:true},afronden:{n:8,g:7,s:5,lv:2,m:true},saldo:{n:6,g:4,s:1,lv:1,m:false},procenten:{n:10,g:8,s:2,lv:1,m:false},gemiddelde:{n:0,g:0,s:0,lv:1,m:false},maand:{n:12,g:9,s:0,lv:2,m:true},rente:{n:3,g:1,s:0,lv:1,m:false},netto:{n:9,g:8,s:0,lv:2,m:true},lijn:{n:4,g:2,s:0,lv:1,m:false},waarde:{n:6,g:6,s:0,lv:2,m:true},winst:{n:5,g:3,s:1,lv:1,m:false}}};
          const st1={days:{1:{done:true,bestScore:80,bestStars:2}}};
          sb={rpc:async(n,a)=>{ if(n==='klas2_overview') return {data:[{student_id:'a',name:'Anna Test',login_code:'2A01',game:SAVE_KEY,state:st1},{student_id:'a',name:'Anna Test',login_code:'2A01',game:'klas2_reken',state:rk},{student_id:'b',name:'Bram Test',login_code:'2A02',game:SAVE_KEY,state:st1},{student_id:'c',name:'Cas Test',login_code:'2A03',game:null,state:null}]};
            if(n==='klas2_list_unlocks') return {data:[]}; return {data:[]}; }};
          teacher={key:'x',label:'Boej',classes:['2A']}; teacherPanel('2A'); })()""")
        await pg.wait_for_timeout(800)
        el=await pg.query_selector('table'); await el.screenshot(path='/tmp/pan.png')
        await pg.evaluate("teacherPanel('2A',2)"); await pg.wait_for_timeout(500)
        await (await pg.query_selector('table')).screenshot(path='/tmp/pan2.png')
        await pg.evaluate("teacherPanel('2A',3)"); await pg.wait_for_timeout(500)
        await (await pg.query_selector('table')).screenshot(path='/tmp/pan3.png')
        await pg.evaluate("teacherPanel('2A',4)"); await pg.wait_for_timeout(500)
        await (await pg.query_selector('table')).screenshot(path='/tmp/pan4.png')
        print(errs); await b.close()
asyncio.run(main())
