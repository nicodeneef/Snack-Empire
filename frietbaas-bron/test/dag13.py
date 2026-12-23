# Speelt dag 13 (level 3, les 13) door. Gebruik: python3 dag13.py <seed> <breedte> [map voor schermafdrukken]
import asyncio, random, sys, re, os
from playwright.async_api import async_playwright
seed=int(sys.argv[1]); W=int(sys.argv[2]); OUT=sys.argv[3] if len(sys.argv)>3 else None
random.seed(seed); BAD=re.compile(r'undefined|NaN|\[object|\bnull\b|Infinity')
HTML='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','frietbaas.html'))
STARTS=['{13:{cash:0,bank:0,spaar:0,hasSpaar:true,friteuse:true,partytent:true,opa:20,schuld:0,happy:50,hasBank:true}}','{13:{cash:2.5,bank:14.35,spaar:12,hasSpaar:true,friteuse:true,partytent:true,opa:0,schuld:0,happy:50,hasBank:true}}','{13:{cash:0,bank:0,spaar:0,hasSpaar:true,friteuse:true,partytent:true,opa:47.5,schuld:12.5,happy:50,hasBank:true}}','{10:{cash:0,bank:3,spaar:0,hasSpaar:true,friteuse:true,partytent:true,opa:55,schuld:12,happy:50,hasBank:true}}','{}']
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await br.new_page(viewport={'width':W,'height':900 if W>600 else 844}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.clock.install(); await pg.goto(HTML); await pg.clock.run_for(500)
        await pg.evaluate("startTrial()"); await pg.clock.run_for(500)
        await pg.evaluate(f"state={{...freshState(),avatar:{{skin:'#C98E5C',hair:'#4A2C17',style:'krul',shirt:'#1B6FB5',extra:'geen'}},hasBank:true,dayStart:{STARTS[seed%5]}}}; startDay(13)")
        w0=await pg.evaluate('run.startTotal'); n=0; seen=set()
        async def shot(name):
            nonlocal n
            if OUT and name not in seen:
                seen.add(name); n+=1; await pg.wait_for_timeout(200); await pg.screenshot(path=f'{OUT}/{W}_{n:02d}_{name}.png')
        async def check(txt):
            m=BAD.search(txt)
            if m: print('BAD',m.group(0),txt[max(0,m.start()-60):m.end()+40].replace('\n',' '))
            if min(await pg.evaluate('[state.cash,state.bank,state.spaar||0,state.opa||0,state.schuld||0]'))<-.001: print('NEG',txt[:80])
            ov=await pg.evaluate('document.documentElement.scrollWidth-innerWidth')
            if ov>0: print('BREED',ov,txt[:60].replace('\n',' '))
        for step in range(400):
            await pg.clock.run_for(7000); txt=await pg.inner_text('#app'); await check(txt)
            st=await pg.evaluate("run?{i:run.i,t:(run.steps[run.i-1]||{}).t,id:(run.steps[run.i-1]||{}).id||(run.steps[run.i-1]||{}).word||''}:null")
            if 'Maandrapport' in txt: await pg.clock.run_for(3000); await shot('rapport'); break
            await shot(f"{st['i']}_{st['t']}_{re.sub(r'[^a-zA-Z0-9]','',st['id'])}")
            if st['t']=='rooster':
                if seed%2: await pg.click('.srv[data-i="2"]'); await shot('rooster_mis')
                for i in (0,1,3,4): await pg.click(f'.srv[data-i="{i}"]'); await check(await pg.inner_text('#app'))
                await shot('rooster_af'); await pg.click('#go'); continue
            if st['t']=='zoek':
                await pg.click('#start'); await pg.clock.run_for(300); await shot('zoek_kraam')
                P=await pg.evaluate('PLEKKEN.map(p=>p.a)'); volg=list(range(8)); random.shuffle(volg); fout=0
                for k,i in enumerate(volg):
                    await pg.locator(f'.plek[data-i="{i}"] text').first.click(); 
                    if k<2: await shot(f'zoek_kijk{k}')
                    w=P[i]
                    if seed%2 and k%3==1: w='ok' if w!='ok' else 'arbo'; fout+=14 if P[i]!='ok' else 10
                    await pg.click(f'[data-w="{w}"]'); await check(await pg.inner_text('#app'))
                    if k<2: await shot(f'zoek_na{k}')
                    if k==6: await pg.click('#nx'); await shot('zoek_zeven')
                    else: await pg.click('#nx')
                await shot('zoek_uitslag'); w=await pg.evaluate('state.wvm'); print('zoek',w,'verwacht',100-fout); await check(await pg.inner_text('#app')); await pg.click('#go'); continue
            if st['t']=='memory':
                await pg.click('#start'); await pg.clock.run_for(300); await shot('memory_dicht')
                gezien={}; klaar=set()
                async def tik(j):
                    await pg.click(f'.mk[data-j="{j}"]'); t=(await pg.inner_text(f'.mk[data-j="{j}"] b')).replace('\u00ad',''); gezien[j]=await pg.evaluate("t=>MEMO.findIndex(m=>m.slice(1).some(x=>x.replace('|','')===t))",t); return gezien[j]
                for r in range(40):
                    if len(klaar)==12: break
                    paar=next(((a,b) for a in gezien for b in gezien if a<b and gezien[a]==gezien[b] and a not in klaar),None)
                    if paar: a,b=paar; await tik(a); await tik(b)
                    else:
                        a=next(j for j in range(12) if j not in gezien); g=await tik(a); b=next((j for j in gezien if j!=a and gezien[j]==g),None)
                        if b is None: b=next(j for j in range(12) if j not in gezien)
                        await tik(b)
                    if gezien[a]<0: print('MEMO onbekend')
                    if gezien[a]==gezien[b]: klaar|={a,b}
                    if r<3: await shot(f'memory_{r}')
                    if len(klaar)<12: await pg.clock.run_for(1400)
                await pg.clock.run_for(1200); await shot('memory_af'); print('memory',await pg.evaluate('run.games')); await check(await pg.inner_text('#app'))
                ov=await pg.evaluate("[...document.querySelectorAll('.mk')].filter(b=>b.scrollWidth>b.clientWidth+1||b.scrollHeight>b.clientHeight+1).map(b=>b.innerText)")
                if ov: print('KAART TE VOL',ov)
                await pg.click('#go'); continue
            if await pg.query_selector('.game .bin'):
                for i in range(70):
                    if not await pg.query_selector('.game .bin'): break
                    await pg.evaluate("k=>{const b=document.querySelector(k);if(b)b.click();}", random.choice(['#bL','#bR','#bM'] if await pg.query_selector('#bM') else ['#bL','#bR'])); await pg.clock.run_for(1000)
                await pg.click('#go'); continue
            if await pg.query_selector('#stop'):
                for i in range(15):
                    if await pg.query_selector('#tIn'): await pg.fill('#tIn','1,00'); await pg.click('#tGo')
                    else: await pg.click('.opt')
                    await check(await pg.inner_text('#app')); await pg.click('#nx')
                await pg.click('#stop'); continue
            if await pg.query_selector('#start'): await pg.click('#start'); await pg.clock.run_for(300); await shot(f"{st['t']}_spel"); continue
            if await pg.query_selector('#qIn:not([disabled])'):
                a=await pg.evaluate("txt(run.steps[run.i-1].answer)")
                if seed%2: await pg.fill('#qIn','122,32'); await pg.click('#qGo'); await shot('mis_'+st['id'])
                if await pg.query_selector('#qIn:not([disabled])'): await pg.fill('#qIn',str(a).replace('.',',')); await pg.click('#qGo')
                await shot('na_'+st['id']); await check(await pg.inner_text('#app')); await pg.click('#go'); continue
            if await pg.query_selector('#nx'): await pg.click('#nx'); continue
            op=await pg.query_selector_all('.opt:not([disabled])')
            if op and not (await pg.query_selector('#go')):
                await random.choice(op).click(); await pg.clock.run_for(600); await check(await pg.inner_text('#app'))
                if st['t'] in('choice','argue'): await shot(f"{st['i']}_reactie")
                await pg.clock.run_for(6500)
                if await pg.query_selector('#go'): await pg.click('#go')
                elif await pg.query_selector('#nx'): await pg.click('#nx')
                continue
            if await pg.query_selector('#go:not([disabled])'): await pg.click('#go'); continue
            print('VAST',st,txt[:200]); await shot('vast'); break
        d=await pg.evaluate("({s:state.days[13],start:state.dayStart[13],end:state.dayStart[14],w:waarde()})"); f=d['s']['flags']
        exp=32.5-15+f['uren']*4.5-(8 if f.get('strand') else 0)-(4 if f.get('zwem') else 0)
        print(seed,W,'over',f['saved'],'verwacht',exp,'OK' if abs(f['saved']-exp)<.005 and abs(d['w']-w0-exp)<.005 else 'FOUT','start',d['start'],'eind',d['end'],'score',d['s']['bestScore'],list(f))
        await pg.click('#go'); await pg.clock.run_for(1500); await check(await pg.inner_text('#app')); await shot('menu')
        await pg.click('#studyBtn3'); await pg.clock.run_for(800); await shot('leerlijst')
        for tab in ['verhaal','kaart','spel','reken','proef']:
            await pg.click(f'[data-tab="{tab}"]'); await pg.clock.run_for(500); await check(await pg.inner_text('#app'))
            if tab=='proef':
                await pg.click('#go')
                for k in range(14):
                    if await pg.query_selector('#tIn'): await pg.fill('#tIn','1,00'); await pg.click('#tGo')
                    elif await pg.query_selector('.opt'): await pg.click('.opt')
                    if await pg.query_selector('#nx'): await pg.click('#nx')
                await shot('oefencheckpoint'); await check(await pg.inner_text('#app'))
        print('fouten',errs[:4]); await br.close()
asyncio.run(main())
