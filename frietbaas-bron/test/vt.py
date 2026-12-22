import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':800})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("state.avatar=0; startDay(3)"); await pg.wait_for_timeout(300)
        await pg.evaluate("(()=>{const i=run.steps.findIndex(x=>x.note&&x.note.word==='Rekenen met procenten'); run.i=i; nextStep();})()")
        await pg.wait_for_timeout(500); await pg.screenshot(path='vt1.png')
        await pg.evaluate("nextStep()"); await pg.wait_for_timeout(400)
        await pg.click('#qTip'); await pg.fill('#qIn','0,60'); await pg.click('#qGo'); await pg.fill('#qIn','0,60'); await pg.click('#qGo'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='vt2.png')
        print(await pg.evaluate("[vtext(25,2.6), vtext(20,3.51), vtext(10,7.5), vtext(50,0.07), vtext(75,12)]"))
        print(errs); await b.close()
asyncio.run(main())
