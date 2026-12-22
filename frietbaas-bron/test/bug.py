import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':900})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(1500)
        await pg.evaluate("state.avatar=0; state.cash=0.65; state.bank=3.10; state.hasBank=false; state.dayStart={}; startDay(3); run.i=run.steps.findIndex(x=>x.t==='choice'&&x.who==='cees'); nextStep();"); await pg.wait_for_timeout(5000)
        await pg.screenshot(path='bug.png')
        print(errs); await b.close()
asyncio.run(main())
