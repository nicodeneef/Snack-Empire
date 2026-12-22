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
        for step in range(1200):
            txt=await pg.inner_text('#app')
            if 'Dagrapport' in txt:
                await pg.clock.run_for(3000)
                if 'Dag 4 voltooid' in txt:
                    await pg.screenshot(path='i_end.png',full_page=True); break
                nd = 4 if 'Dag 3 voltooid' in txt else (3 if 'Dag 2 voltooid' in txt else 2)
                await pg.click('#go'); await pg.clock.run_for(1500)
                await pg.screenshot(path='i_menu.png',full_page=True)
                print(await pg.evaluate("[...document.querySelectorAll('.day')].map(b=>b.dataset.day+':'+b.disabled).join(',')"))
                await pg.click(f'.day[data-day="{nd}"]', timeout=5000); continue
            if await pg.query_selector('#give'):
                await pg.click('#give'); await pg.click('#nx'); continue
            if 'Reken mee' in txt and 'Woensdagmiddag' in txt and not shots.get('w2'):
                await pg.screenshot(path='i_cees.png'); shots['w2']=1
            if 'Wisselgeld' in txt and await pg.query_selector('[data-d]') and not shots.get('wg'):
                await pg.screenshot(path='i_wissel.png'); shots['wg']=1
            await pg.clock.run_for(7000)
            if 'Bij de kraam van Cees' in txt and not shots.get('teach'):
                await pg.screenshot(path='i_teach.png'); shots['teach']=1
            if 'Maandagpauze' in txt and await pg.query_selector('.opt') and not shots.get('choice'):
                await pg.screenshot(path='i_choice.png'); shots['choice']=1
            if await pg.query_selector('.av') and 'Kies eerst' in txt:
                await pg.click('.avatars .av'); await pg.click('#go'); continue
            if await pg.query_selector('.game .bin'):
                if not shots['game']: await pg.screenshot(path='i_game.png'); shots['game']=1
                for i in range(70):
                    if not await pg.query_selector('.game .bin'): break
                    await pg.click('#bL'); await pg.clock.run_for(1000)
                continue
            if 'Ondertussen' in txt and not shots['clock']:
                await pg.screenshot(path='i_clock.png'); shots['clock']=1
            if 'Extra sterren' in txt and await pg.query_selector('#stop'):
                if not shots['trainer']: await pg.screenshot(path='i_trainer.png'); shots['trainer']=1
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
                ans=await pg.evaluate("(()=>{const s=run.steps[run.i-1]||{}; const st=run.steps.find(x=>x.t==='q'&&x.kind==='num'&&document.querySelector('#app').innerText.includes(String(txt(x.text)).slice(0,25))); return st? txt(st.answer): (run.day===2?state.bank:r2(run.received-run.spent));})()")
                await pg.fill('#qIn',str(ans).replace('.',',')); await pg.click('#qGo'); await pg.click('#go'); continue
            if await pg.query_selector('.board'):
                for o in await pg.query_selector_all('.opt'):
                    if (await o.inner_text()) in ('€ 2,50','€ 1,80','€ 3,-'): await o.click(); break
                await pg.click('#pGo'); continue
            if await pg.query_selector('#nx') and not await pg.query_selector('.opt:not([disabled])'):
                await pg.click('#nx'); continue
            opts=await pg.query_selector_all('.opt:not([disabled])')
            if opts:
                v=await pg.query_selector('.opt[data-v="a"]')
                await (v or opts[0]).click(); await pg.clock.run_for(7000)
                if await pg.query_selector('#go'): await pg.click('#go')
                continue
            if await pg.query_selector('#go'):
                await pg.click('#go'); continue
            print('stuck', step); await pg.screenshot(path='i_stuck.png'); break
        await pg.evaluate("study=null; openStudy()"); await pg.clock.run_for(1500)
        await pg.screenshot(path='i_lijst.png', full_page=True)
        for tab in ['kaart','spel','reken','proef']:
            await pg.click(f'[data-tab="{tab}"]'); await pg.clock.run_for(800)
            if tab=='kaart': await pg.click('#turn'); await pg.clock.run_for(300)
            if tab=='spel': await pg.click('#go'); await pg.clock.run_for(500)
            if tab=='proef':
                await pg.click('#go')
                for k in range(10):
                    if await pg.query_selector('#tIn'): await pg.fill('#tIn','1,00'); await pg.click('#tGo')
                    else: await pg.click('.opt')
                    await pg.click('#nx')
                await pg.clock.run_for(500)
            await pg.screenshot(path=f'i_{tab}.png', full_page=True)
        print('study', await pg.evaluate("JSON.stringify(state.study)"), await pg.evaluate("study.items.length"))
        print('errors',errs[:5])
        print(await pg.evaluate('JSON.stringify({d4:{score:state.days[4].bestScore, story:!!state.days[4].story}, d1:state.days[1].flags, d3s:(state.days[3].story||'').slice(0,200), cash:state.cash, bank:state.bank, notes:Object.keys(state.learnedAll)})'))
        await b.close()
asyncio.run(main())
