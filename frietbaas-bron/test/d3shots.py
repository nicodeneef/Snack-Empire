import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':900})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("state.avatar=0; startDay(3)"); await pg.wait_for_timeout(300)
        for key,name in [("d3_korting","h_reken"),("d3_basis","h_sort")]:
            await pg.evaluate(f"(()=>{{const st=run.steps; const i=st.findIndex(x=>x.id==='{key}'||x.key==='{key}'); run.i=i; nextStep();}})()")
            await pg.wait_for_timeout(500)
            if key=='d3_korting':
                await pg.fill('#qIn','0,65'); await pg.click('#qGo'); await pg.wait_for_timeout(300)
            else:
                await pg.wait_for_timeout(7000); await pg.click('#start'); await pg.wait_for_timeout(600)
            await pg.screenshot(path=name+'.png')
        print(errs); await b.close()
asyncio.run(main())
