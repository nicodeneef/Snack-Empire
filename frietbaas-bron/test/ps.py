import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':1000})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("state.avatar=0; startDay(2)"); await pg.wait_for_timeout(500)
        print(await pg.evaluate("[run.i, run.steps[0].t, document.querySelector('#app').innerText.slice(0,200)]"))
        await pg.screenshot(path='s4.png')
        print(errs); await b.close()
asyncio.run(main())
