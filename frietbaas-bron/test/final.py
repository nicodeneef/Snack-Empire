import asyncio, random, sys, re
random.seed(int(sys.argv[1]))
BAD=re.compile(r'undefined|NaN|\[object|null\b|€ -|Infinity')
badseen=set()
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
            m=BAD.search(txt)
            if m and txt[:80] not in badseen: badseen.add(txt[:80]); print('BAD', m.group(0), '|', txt[max(0,m.start()-80):m.end()+40].replace('\n',' '))
            money=await pg.evaluate('state?[state.cash,state.bank]:[0,0]')
            if min(money)< -0.001: print('NEG', money, txt[:60].replace('\n',' '))
            if 'Dagrapport' in txt:
                await pg.clock.run_for(3000)
                if 'Dag 4 voltooid' in txt:
                    break
                nd = 4 if 'Dag 3 voltooid' in txt else (3 if 'Dag 2 voltooid' in txt else 2)
                await pg.click('#go'); await pg.clock.run_for(1500)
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
            if await pg.query_selector('.avmaker'):
                await pg.click('#rand'); await pg.click('#go'); continue
            if await pg.query_selector('.game .bin'):
                if not shots['game']: await pg.screenshot(path='i_game.png'); shots['game']=1
                for i in range(70):
                    if not await pg.query_selector('.game .bin'): break
                    await pg.click(random.choice(['#bL','#bR'])); await pg.clock.run_for(1000)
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
                await random.choice(opts).click(); await pg.clock.run_for(7000)
                if await pg.query_selector('#go'): await pg.click('#go')
                continue
            if await pg.query_selector('#go'):
                await pg.click('#go'); continue
            print('stuck', step, txt[:200].replace('\n',' ')); await pg.screenshot(path=f'stuck_{sys.argv[1]}.png'); break
        pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
        await pg.evaluate("openCheckpoint(1)"); await pg.clock.run_for(800); await pg.click('#go'); await pg.clock.run_for(300)
        for k in range(40):
            t2=await pg.inner_text('#app')
            m=BAD.search(t2)
            if m: print('BADCP', m.group(0), t2[max(0,m.start()-80):m.end()+40].replace('\n',' '))
            if 'ingeleverd' in t2: break
            if 'Start deel' in t2: await pg.click('#go'); continue
            if await pg.query_selector('.cps'):
                for j in range(4): await pg.click(f'[data-j="{j}"][data-s="{random.choice("lr")}"]')
            elif await pg.query_selector('.opt'): await random.choice(await pg.query_selector_all('.opt')).click()
            elif await pg.query_selector('#nIn'): await pg.fill('#nIn','3,45')
            elif await pg.query_selector('#oIn'): await pg.fill('#oIn','Giraal geld, want geld op de bank.')
            await pg.click('#nx'); await pg.clock.run_for(200)
            if await pg.query_selector('#askJa'): await pg.click('#askJa'); await pg.clock.run_for(200)
        await pg.clock.run_for(800); t2=await pg.inner_text('#app')
        print('CP', 'ingeleverd' in t2, bool(BAD.search(t2)))
        await pg.evaluate("study=null; openStudy()"); await pg.clock.run_for(1500)
        await pg.screenshot(path='i_lijst.png', full_page=True)
        for tab in ['verhaal','kaart','spel','reken','proef']:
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
            t3=await pg.inner_text('#app'); m=BAD.search(t3)
            if m: print('BADSTUDY', tab, t3[max(0,m.start()-80):m.end()+40].replace('\n',' '))
        print('study', await pg.evaluate("JSON.stringify(state.study)"), await pg.evaluate("study.items.length"))
        print('errors',errs[:5])
        print(await pg.evaluate("JSON.stringify({s:[1,2,3,4].map(n=>state.days[n]&&state.days[n].bestScore), st:[1,2,3,4].map(n=>!!(state.days[n]&&state.days[n].story)), f1:state.days[1].flags, av:state.avatar})"))
        await b.close()
asyncio.run(main())
