import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':900})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.clock.install()
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.clock.run_for(500)
        await pg.evaluate('startTrial()'); await pg.clock.run_for(500)
        shots={'clock':0,'game':0,'trainer':0,'gameend':0}
        for step in range(800):
            txt=await pg.inner_text('#app')
            if 'Dagrapport' in txt:
                await pg.clock.run_for(3000)
                if 'Dag 2 voltooid' in txt:
                    await pg.screenshot(path='g_end.png',full_page=True); break
                await pg.click('#go'); await pg.clock.run_for(1500)
                await pg.screenshot(path='g_menu.png',full_page=True)
                print(await pg.evaluate("[...document.querySelectorAll('.day')].map(b=>b.dataset.day+':'+b.disabled).join(',')"))
                await pg.click('.day[data-day="2"]', timeout=5000); continue
            if await pg.query_selector('#give'):
                await pg.click('#give'); await pg.click('#nx'); continue
            if 'Woensdagmiddag' in txt and 'speciaalsaus' in txt and not shots.get('w2'):
                await pg.screenshot(path='g_cees.png'); shots['w2']=1
            if 'Wisselgeld' in txt and await pg.query_selector('[data-d]') and not shots.get('wg'):
                await pg.screenshot(path='g_wissel.png'); shots['wg']=1
            await pg.clock.run_for(7000)
            if 'Bij de kraam van Cees' in txt and not shots.get('teach'):
                await pg.screenshot(path='g_teach.png'); shots['teach']=1
            if 'Maandagpauze' in txt and await pg.query_selector('.opt') and not shots.get('choice'):
                await pg.screenshot(path='g_choice.png'); shots['choice']=1
            if await pg.query_selector('.av') and 'Kies eerst' in txt:
                await pg.click('.avatars .av'); await pg.click('#go'); continue
            if await pg.query_selector('.game .bin'):
                if not shots['game']: await pg.screenshot(path='g_game.png'); shots['game']=1
                for i in range(70):
                    if not await pg.query_selector('.game .bin'): break
                    await pg.click('#bL'); await pg.clock.run_for(1000)
                continue
            if 'Ondertussen' in txt and not shots['clock']:
                await pg.screenshot(path='g_clock.png'); shots['clock']=1
            if 'Extra sterren' in txt and await pg.query_selector('#stop'):
                if not shots['trainer']: await pg.screenshot(path='g_trainer.png'); shots['trainer']=1
                for i in range(12):
                    if await pg.query_selector('#tIn'):
                        await pg.fill('#tIn','1,00'); await pg.click('#tGo')
                    else:
                        await pg.click('.opt')
                    await pg.click('#nx')
                await pg.click('#stop'); continue
            if await pg.query_selector('#start'):
                await pg.click('#start'); continue
            if await pg.query_selector('#qIn'):
                ans=await pg.evaluate('run.day===2?state.bank:r2(run.received-run.spent)')
                await pg.fill('#qIn',str(ans).replace('.',',')); await pg.click('#qGo'); await pg.click('#go'); continue
            if await pg.query_selector('.board'):
                for o in await pg.query_selector_all('.opt'):
                    if (await o.inner_text()) in ('€ 2,50','€ 1,80','€ 3,-'): await o.click(); break
                await pg.click('#pGo'); continue
            opts=await pg.query_selector_all('.opt:not([disabled])')
            if opts:
                v=await pg.query_selector('.opt[data-v="a"]')
                await (v or opts[0]).click(); await pg.clock.run_for(7000)
                if await pg.query_selector('#go'): await pg.click('#go')
                continue
            if await pg.query_selector('#go'):
                await pg.click('#go'); continue
            print('stuck', step); await pg.screenshot(path='g_stuck.png'); break
        print('errors',errs[:5])
        print(await pg.evaluate('JSON.stringify({d2:state.days[2], cash:state.cash, bank:state.bank, notes:Object.keys(state.learnedAll)})'))
        await b.close()
asyncio.run(main())
