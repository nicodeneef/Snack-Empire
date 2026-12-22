import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1440,'height':900})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("state.avatar=0; state.study={spelBest:120,spelLast:90,rekenGood:14,rekenDone:18,proefBest:8,proefLast:6}; study=null; openStudy()"); await pg.wait_for_timeout(800)
        await pg.screenshot(path='st1.png')
        await pg.click('[data-tab="kaart"]'); await pg.wait_for_timeout(300); await pg.click('#turn'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='st2.png')
        print(errs); await b.close()
asyncio.run(main())
