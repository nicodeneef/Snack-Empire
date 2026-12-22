import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':900})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        for d,fl,name in [(1,"{d1patat:1,lucky:1,film:1,lent:1,schrift:1,strand:1}","strip_d1"),(2,"{ruil:1,contant:1,opnemen:1,veilig:1}","strip_d2"),(4,"{bond:1}","strip_d4")]:
            await pg.evaluate(f"state.avatar={{skin:'#C98E5C',hair:'#1A120C',style:'krul',shirt:'#E3171F',extra:'pet'}}; startDay({d}); run.flags={fl}; run.kop=KOP[2]; run.i=run.steps.findIndex(x=>x.t==='story'); nextStep();"); await pg.wait_for_timeout(600)
            await pg.screenshot(path=name+'.png', full_page=True)
        await pg.evaluate("state.days[3]={story:STORY[3]({game:1,fietsenmaker:1},null).html}; startDay(4)"); await pg.wait_for_timeout(600)
        await pg.screenshot(path='strip_prev.png', full_page=True)
        print(errs); await b.close()
asyncio.run(main())
