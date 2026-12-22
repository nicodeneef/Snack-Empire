import asyncio, re
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':900})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e))); pg.on('console',lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(800)
        await pg.screenshot(path='/home/claude/frietbaas/test/s0_login.png')
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        shots=0
        for step in range(80):
            html=await pg.inner_text('#app')
            if 'Dagrapport' in html:
                await pg.screenshot(path='/home/claude/frietbaas/test/s_end.png',full_page=True); break
            if await pg.query_selector('.av'):
                await pg.click('.av'); await pg.click('#go'); continue
            if await pg.query_selector('#qIn'):
                ans=await pg.evaluate('r2(run.received-run.spent)')
                await pg.fill('#qIn',str(ans).replace('.',',')); await pg.click('#qGo'); await pg.wait_for_timeout(100)
                if shots<9: await pg.screenshot(path=f'/home/claude/frietbaas/test/s{step}.png'); shots+=1
                await pg.click('#go'); continue
            opts=await pg.query_selector_all('.opt:not([disabled])')
            if opts:
                v=await pg.query_selector('.opt[data-v="a"]')
                board=await pg.query_selector('.board')
                if board:
                    right=await pg.evaluate("document.querySelector('.speaker .text').textContent")
                    # choose correct by evaluating options with known answers
                    for o in opts:
                        t=await o.inner_text()
                        if t in ('€ 2,50','€ 1,80','€ 3,-'): await o.click(); break
                    await pg.click('#pGo'); continue
                if shots<9 and step%3==0: await pg.screenshot(path=f'/home/claude/frietbaas/test/s{step}.png'); shots+=1
                await (v or opts[0]).click(); await pg.wait_for_timeout(100)
                if await pg.query_selector('#go'): await pg.click('#go')
                continue
            if await pg.query_selector('#go'):
                if shots<9 and step%4==0: await pg.screenshot(path=f'/home/claude/frietbaas/test/s{step}.png'); shots+=1
                await pg.click('#go'); continue
            print('stuck at', step); await pg.screenshot(path='/home/claude/frietbaas/test/stuck.png'); break
        print('errors:',errs[:10])
        print(await pg.evaluate('JSON.stringify(state.days)'))
        await pg.click('#go'); await pg.wait_for_timeout(500)
        await pg.screenshot(path='/home/claude/frietbaas/test/s_menu.png')
        await b.close()
asyncio.run(main())
