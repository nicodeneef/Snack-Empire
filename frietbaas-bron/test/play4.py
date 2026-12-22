import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for W,H,name in [(1366,768,'n_1366'),(1024,768,'n_1024')]:
            pg=await b.new_page(viewport={'width':W,'height':H}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
            await pg.clock.install()
            await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.clock.run_for(300)
            await pg.evaluate('startTrial()'); await pg.clock.run_for(300)
            for i in range(40):
                txt=await pg.inner_text('#app')
                if 'Maandagpauze' in txt and await pg.query_selector('.opt'): break
                await pg.clock.run_for(7000)
                if await pg.query_selector('.avatars .av'): await pg.click('.avatars .av'); await pg.click('#go'); continue
                await pg.click('#go')
            if W<1200: await pg.click('#notesBtn')
            await pg.clock.run_for(800)
            await pg.screenshot(path=name+'.png'); print(name, errs)
        await b.close()
asyncio.run(main())
