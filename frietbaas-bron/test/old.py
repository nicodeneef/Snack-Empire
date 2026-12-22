import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':900})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(1500)
        await pg.evaluate("state.avatar=0; state.days[3]={done:true, story:'<p>Oude tekst zonder plaatjes</p>', flags:{schoenen:1,plakken:1,patat:1,bakken:1}}; startDay(4)"); await pg.wait_for_timeout(600)
        print(await pg.evaluate("[document.querySelectorAll('.spanel2').length, document.querySelectorAll('.spanel2 .face').length]"))
        print(errs); await b.close()
asyncio.run(main())
