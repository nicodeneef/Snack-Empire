import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':800})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("startDay(2)"); await pg.wait_for_timeout(300)
        await pg.evaluate("(()=>{const st=DAY_DEFS[2].steps(); STEP.sort(st.find(x=>x.key==='d2_ruilmiddel'))})()")
        await pg.wait_for_timeout(7000); await pg.click('#start'); await pg.wait_for_timeout(800)
        await pg.screenshot(path='emo1.png')
        await pg.click('#bL'); await pg.wait_for_timeout(300); await pg.click('#bL'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='emo2.png')
        print(errs); await b.close()
asyncio.run(main())
