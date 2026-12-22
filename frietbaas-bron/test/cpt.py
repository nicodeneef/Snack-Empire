import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':900})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(1500)
        await pg.evaluate("state.avatar=0; state.days[1]={done:true,bestScore:86,flags:{film:1}}; state.days[2]={done:true,bestScore:83,flags:{pin:1}}; state.days[3]={done:true,bestScore:76}; state.days[4]={done:true,bestScore:83,flags:{kop:'C'}}; state.bank=14.37; state.cash=2.10; saveNow().then(openMenu)"); await pg.wait_for_timeout(800)
        await pg.screenshot(path='cp0.png', full_page=True)
        await pg.click('.day[data-day="5"]'); await pg.wait_for_timeout(500)
        await pg.click('#go'); await pg.wait_for_timeout(300)
        shot=0
        for k in range(40):
            txt=await pg.inner_text('#app')
            if 'ingeleverd' in txt: break
            if await pg.query_selector('#go') and 'Start deel' in txt: await pg.click('#go'); continue
            if await pg.query_selector('.cps'):
                await pg.screenshot(path='cp_sort.png'); 
                for j in range(4): await pg.click(f'[data-j="{j}"][data-s="l"]')
            elif await pg.query_selector('.opt'): await pg.click('.opt')
            elif await pg.query_selector('#nIn'):
                if 'cp_num' not in str(shot): await pg.screenshot(path='cp_num.png'); shot='cp_num'
                await pg.fill('#nIn','2,85')
            elif await pg.query_selector('#oIn'):
                await pg.screenshot(path='cp_open.png'); await pg.fill('#oIn','Giraal geld, want met je pas betaal je met geld op je bankrekening.')
            await pg.click('#nx'); await pg.wait_for_timeout(150)
        await pg.wait_for_timeout(600)
        await pg.screenshot(path='cp_res.png', full_page=True)
        print(await pg.evaluate("JSON.stringify({k:cpGrade(state.cp[1],null), r:state.cp[1].qs.reken.map(q=>[q.q.replace(/<[^>]+>/g,''),q.a])})"))
        print(errs); await b.close()
asyncio.run(main())
