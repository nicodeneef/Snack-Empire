import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1440,'height':900})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("state.avatar=0; study=null; openStudy('proef')"); await pg.wait_for_timeout(800)
        await pg.click('#go'); await pg.wait_for_timeout(200)
        for k in range(10):
            if k==2: await pg.screenshot(path='oc1.png')
            if await pg.query_selector('#tIn'): await pg.fill('#tIn','1,00'); await pg.click('#tGo')
            else: await pg.click('.opt')
            await pg.click('#nx'); await pg.wait_for_timeout(100)
        await pg.click('#res'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='oc2.png')
        print(errs); await b.close()
asyncio.run(main())
