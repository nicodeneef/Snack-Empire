import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':1100})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("state.avatar=0; startDay(3); run.flags={game:1,plakken:1,patat:1,bakken:1}; run.i=run.steps.findIndex(x=>x.t==='story'); nextStep();"); await pg.wait_for_timeout(500)
        await pg.screenshot(path='s1.png', full_page=True)
        await pg.click('.bg'); await pg.wait_for_timeout(200); await pg.screenshot(path='s1b.png')
        await pg.evaluate("document.querySelector('.card button.btn') && 0")
        print(await pg.evaluate("run.steps.map(s=>s.t).join(',')"))
        await pg.evaluate("startDay(4); nextStep; "); await pg.wait_for_timeout(500)
        await pg.screenshot(path='s2.png', full_page=True)
        await pg.evaluate("run.kop=KOP[2]; run.flags={bond:1}; run.i=run.steps.findIndex(x=>x.t==='story'); nextStep();"); await pg.wait_for_timeout(500)
        await pg.screenshot(path='s3.png', full_page=True)
        print(errs); await b.close()
asyncio.run(main())
