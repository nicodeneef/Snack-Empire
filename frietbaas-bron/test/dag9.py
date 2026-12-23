# Speelt dag 9 (level 2, les 9) door. Gebruik: python3 dag9.py <seed> <breedte> [map voor schermafdrukken]
import asyncio, random, sys, re, os
from playwright.async_api import async_playwright
seed=int(sys.argv[1]); W=int(sys.argv[2]); OUT=sys.argv[3] if len(sys.argv)>3 else None
random.seed(seed); BAD=re.compile(r'undefined|NaN|\[object|\bnull\b|Infinity')
HTML='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','frietbaas.html'))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':W,'height':900 if W>600 else 844}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.clock.install(); await pg.goto(HTML); await pg.clock.run_for(500)
        await pg.evaluate("startTrial()"); await pg.clock.run_for(500)
        c,k,sch=random.choice([(0,0,14),(0,8.5,5),(3.2,24.15,0),(0,59.9,0)]); gemist=seed%5==0
        await pg.evaluate(f"state={{...freshState(),avatar:{{skin:'#C98E5C',hair:'#4A2C17',style:'krul',shirt:'#1B6FB5',extra:'geen'}},hasBank:true,l2:true,friteuse:true,duel:{{6:70,7:40,8:30}},dayStart:{{{'8' if gemist else '9'}:{{cash:{c},bank:0,spaar:{k},hasSpaar:true,hasBank:true,happy:50{'' if gemist else ',friteuse:true,schuld:'+str(sch)}}}}},days:{'{}' if gemist else '{8:{done:true,bestStars:2,bestScore:72,flags:{...STORY_DEFAULT[8],_n:{left:'+str(round(c+k,2))+',waarde:50}}}}'}}}; startDay(9)")
        n=0; seen=set()
        async def shot(name):
            nonlocal n
            if OUT and name not in seen:
                seen.add(name); n+=1; await pg.wait_for_timeout(250); await pg.screenshot(path=f'{OUT}/{W}_{n:02d}_{name}.png')
        async def check(txt):
            m=BAD.search(txt)
            if m: print('BAD',m.group(0),txt[max(0,m.start()-60):m.end()+40].replace('\n',' '))
            mon=await pg.evaluate('[state.cash,state.bank,state.spaar||0]')
            if min(mon)<-.001: print('NEG',mon,txt[:80])
            ov=await pg.evaluate('document.documentElement.scrollWidth-innerWidth')
            if ov>0: print('BREED',ov,txt[:60].replace('\n',' '))
        for step in range(400):
            await pg.clock.run_for(7000); txt=await pg.inner_text('#app'); await check(txt)
            st=await pg.evaluate("run?{i:run.i,t:(run.steps[run.i-1]||{}).t,id:(run.steps[run.i-1]||{}).id||(run.steps[run.i-1]||{}).word||''}:null")
            if 'Maandrapport' in txt: await pg.clock.run_for(3000); await shot('rapport'); break
            await shot(f"{st['i']}_{st['t']}_{re.sub(r'[^a-zA-Z0-9]','',st['id'])}")
            if await pg.query_selector('.kaart:not([disabled])'):
                want=await pg.evaluate("(()=>{const t=document.querySelector('.game .stat').innerText;const r=+/Ronde (\\d)/.exec(t)[1]-1;return BALANS[r].k.concat(BALANS[r].extra?[BALANS[r].extra]:[]).filter(c=>c[3]!=='x').map(c=>c[0])})()")
                for j in range(len(await pg.query_selector_all('.kaart'))):
                    el=(await pg.query_selector_all('.kaart'))[j]; nm=await (await el.query_selector('b')).inner_text(); on=await el.get_attribute('aria-pressed')=='true'
                    if (nm in want)!=on and (seed%2==0 or random.random()<.7): await el.click()
                await shot('kaarten_'+str(step)); await pg.click('#klaar'); await pg.clock.run_for(500); await shot('kaarten_na_'+str(step))
                if await pg.query_selector('#nx'): await pg.click('#nx')
                continue
            if await pg.query_selector('#sPlus'):
                await shot('spaar_kies')
                for _ in range(random.randint(0,3)):
                    if await pg.query_selector('#sPlus:not([disabled])'): await pg.click('#sPlus')
                await pg.click('#go'); await pg.clock.run_for(600); await shot('spaar_na'); await pg.click('#go'); continue
            if await pg.query_selector('#v_eten'):
                await shot('begroting_start')
                for _ in range(random.randint(0,6)):
                    bs=await pg.query_selector_all('#app [data-k]:not([disabled])')
                    if bs: await random.choice(bs).click()
                await shot('begroting_klaar'); await pg.click('#go'); continue
            if await pg.query_selector('.kt') and not await pg.query_selector('.kt button[disabled]'):
                for j in range(6): await pg.click(f'[data-j="{j}"][data-s="{random.choice("ues")}"]')
                await pg.click('#go'); await pg.clock.run_for(300); await shot('karin_na'); await pg.click('#go'); continue
            if await pg.query_selector('.game .bin'):
                for i in range(70):
                    if not await pg.query_selector('.game .bin'): break
                    await pg.click(random.choice(['#bL','#bR'])); await pg.clock.run_for(1000)
                await shot('sort_na'); await pg.click('#go'); continue
            if await pg.query_selector('#stop'):
                for i in range(12):
                    if await pg.query_selector('#tIn'): await pg.fill('#tIn','1,00'); await pg.click('#tGo')
                    else: await pg.click('.opt')
                    await check(await pg.inner_text('#app')); await pg.click('#nx')
                await pg.click('#stop'); continue
            if await pg.query_selector('.pr:not([disabled])'):
                goed=seed%2==0
                Z=await pg.evaluate("(()=>{const r=+/Zaak (\\d)/.exec(document.querySelector('.game .stat').innerText)[1]-1;return [r,ZAKEN[r].r,ZAKEN[r].b]})()")
                await shot('polis_%d'%Z[0]); k=Z[1] if goed else random.randint(0,3)
                await pg.click(f'.pr[data-i="{k}"]')
                if goed: await pg.click(f'.bd[data-b="{Z[2]}"]')
                else: await random.choice(await pg.query_selector_all('.bd')).click()
                await check(await pg.inner_text('#app')); await shot('polis_na_%d'%Z[0]); await pg.click('#nx'); await pg.clock.run_for(400)
                if not await pg.query_selector('.pr'): await shot('duel_uitslag'); await pg.click('#go')
                continue
            if await pg.query_selector('#maand:not([disabled])'): await pg.click('#maand'); await pg.clock.run_for(5000); await shot('honderd_na'); await pg.click('#go'); continue
            if await pg.query_selector('#start'): await pg.click('#start'); await pg.clock.run_for(300); await shot(f"{st['t']}_spel"); continue
            if await pg.query_selector('#qIn:not([disabled])'):
                a=await pg.evaluate("txt(run.steps[run.i-1].answer)")
                if seed%2: await pg.click('#qTip'); await shot('tip_'+st['id'])
                await pg.fill('#qIn',str(a).replace('.',',')); await pg.click('#qGo'); await shot('na_'+st['id']); await pg.click('#go'); continue
            if await pg.query_selector('#nx'): await pg.click('#nx'); continue
            op=await pg.query_selector_all('.opt:not([disabled])')
            if op and not (await pg.query_selector('#go')):
                await random.choice(op).click(); await pg.clock.run_for(600); t2=await pg.inner_text('#app'); await check(t2)
                if st['t']=='choice': await shot(f"{st['i']}_reactie")
                if await pg.query_selector('#go'): await pg.click('#go')
                elif await pg.query_selector('#nx'): await pg.click('#nx')
                continue
            if await pg.query_selector('#go:not([disabled])'): await pg.click('#go'); continue
            print('VAST',st,txt[:200]); await shot('vast'); break
        d=await pg.evaluate("({s:state.days[9],start:state.dayStart[9],end:state.dayStart[10],duel:state.duel,w:waarde(),t:totaal(),schuld:state.schuld,opa:state.opa||0,tent:state.partytent})")
        f=d['s']['flags']; pr=1.5 if f.get('verzER') else 2.5 if f.get('verzVol') else 0; exp=32.5-10-pr-f['eten']-(3 if f.get('park') else 0)-(2 if f.get('patatverz') else 0)+(10 if f.get('klus') else 0)
        st0=d['start']['cash']+d['start']['bank']+(d['start'].get('spaar') or 0)+45-(d['start'].get('schuld') or 0)
        ok=abs(f['saved']-exp)<.005 and abs(d['w']-st0-exp+f['pech'])<.005 and d['tent'] and d['end']['partytent'] and abs(d['end']['opa']-d['opa'])<.005 and f['pech']==(15 if f.get('verzER') else 0 if f.get('verzVol') else 60)
        print(seed,W,'gespaard',f['saved'],'verwacht',round(exp,2),'OK' if ok else 'FOUT','start',st0,'pech',f['pech'],'voor',f['voor'],'opa',d['opa'],'schuld nu',d['schuld'],'geld nu',d['t'],'waarde',d['w'],'score',d['s']['bestScore'],'duel',d['duel'],[k for k,v in f.items() if v is True])
        await pg.click('#go'); await pg.clock.run_for(1500); await check(await pg.inner_text('#app')); await shot('menu'); 
        await pg.click('#studyBtn2'); await pg.clock.run_for(800); await shot('leerlijst')
        for tab in ['verhaal','kaart','spel','reken','proef']:
            await pg.click(f'[data-tab="{tab}"]'); await pg.clock.run_for(500); await check(await pg.inner_text('#app'))
            if tab=='proef':
                await pg.click('#go')
                for k in range(14):
                    if await pg.query_selector('#tIn'): await pg.fill('#tIn','1,00'); await pg.click('#tGo')
                    elif await pg.query_selector('.opt'): await pg.click('.opt')
                    if await pg.query_selector('#nx'): await pg.click('#nx')
                await shot('oefencheckpoint'); await check(await pg.inner_text('#app'))
        print('study2',await pg.evaluate('JSON.stringify([state.study,state.study2])'),'fouten',errs[:4]); await b.close()
asyncio.run(main())
