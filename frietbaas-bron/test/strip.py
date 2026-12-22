import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':900})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("state.avatar={skin:'#E8B48A',hair:'#4A2C17',style:'staart',shirt:'#1B6FB5',extra:'geen'}; startDay(3); run.flags={schoenen:1,plakken:1,patat:1,bakken:1}; run.i=run.steps.findIndex(x=>x.t==='story'); nextStep();"); await pg.wait_for_timeout(600)
        await pg.screenshot(path='strip.png', full_page=True)
        print(errs); await b.close()
asyncio.run(main())
