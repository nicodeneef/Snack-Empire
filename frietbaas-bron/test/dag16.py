# Speelt dag 16 (level 4, les 16) door. Gebruik: python3 dag16.py <seed> <breedte> [map voor schermafdrukken]
import asyncio, random, sys, re, os
from playwright.async_api import async_playwright
seed=int(sys.argv[1]); W=int(sys.argv[2]); OUT=sys.argv[3] if len(sys.argv)>3 else None
random.seed(seed); BAD=re.compile(r'undefined|NaN|\[object|\bnull\b|Infinity')
HTML='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','frietbaas.html'))
B="hasSpaar:true,friteuse:true,partytent:true,happy:50,hasBank:true"
STARTS=['{15:{cash:17.5,bank:103.85,spaar:112,opa:0,schuld:0,%s}}'%B,'{15:{cash:0,bank:0,spaar:0,opa:42,schuld:12.5,%s}}'%B,'{15:{cash:20,bank:300,spaar:81,opa:0,schuld:0,%s}}'%B,'{}','{14:{cash:2.5,bank:14.35,spaar:12,opa:0,schuld:0,%s}}'%B,'{15:{cash:0,bank:349.99,spaar:0,opa:0,schuld:0,%s}}'%B]
GEKOZEN=seed%3
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await br.new_page(viewport={'width':W,'height':900 if W>600 else 844}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.clock.install(); await pg.goto(HTML); await pg.clock.run_for(500)
        await pg.evaluate("startTrial()"); await pg.clock.run_for(500)
        await pg.evaluate(f"state={{...freshState(),avatar:{{skin:'#C98E5C',hair:'#4A2C17',style:'krul',shirt:'#1B6FB5',extra:'geen'}},hasBank:true,dayStart:{STARTS[seed%6]}}}; startDay(16)")
        w0=await pg.evaluate('waarde()'); n=0; seen=set(); teksten=0
        async def shot(name):
            nonlocal n
            if OUT and name not in seen:
                seen.add(name); n+=1; await pg.wait_for_timeout(150); await pg.screenshot(path=f'{OUT}/{W}_{n:02d}_{name}.png',full_page=W<600)
        async def check(txt):
            m=BAD.search(txt)
            if m: print('BAD',m.group(0),txt[max(0,m.start()-60):m.end()+40].replace('\n',' '))
            if min(await pg.evaluate('[state.cash,state.bank,state.spaar||0,state.opa||0,state.schuld||0,state.kas||0]'))<-.001: print('NEG',txt[:80])
            if await pg.evaluate('document.documentElement.scrollWidth-innerWidth')>0: print('BREED',txt[:60].replace('\n',' '))
        for step in range(400):
            await pg.clock.run_for(7000); txt=await pg.inner_text('#app'); await check(txt)
            st=await pg.evaluate("run?{i:run.i,t:(run.steps[run.i-1]||{}).t,id:(run.steps[run.i-1]||{}).id||(run.steps[run.i-1]||{}).word||''}:null")
            if 'Maandrapport' in txt: await pg.clock.run_for(3000); await shot('rapport'); break
            await shot(f"{st['i']}_{st['t']}_{re.sub(r'[^a-zA-Z0-9]','',st['id'])}")
            if st['t']=='ketting' and await pg.query_selector('#start'):
                await pg.click('#start'); slecht=seed%2; sommen=0
                for r in range(3):
                    L=await pg.evaluate(f"KETTINGEN()[{r}].L.map(x=>x[1])"); k=await pg.evaluate(f"KETTINGEN()[{r}].k[1]"); await shot(f'ketting{r}')
                    if slecht: await pg.click(f'.k4los [data-n="{k}"]'); await shot('ketting_klant'); await pg.click(f'.k4los [data-n="{L[2]}"]'); await shot('ketting_mis')
                    for x in L: await pg.click(f'.k4los [data-n="{x}"]'); await check(await pg.inner_text('#app'))
                    await shot(f'ketting{r}_af'); await pg.click('#klaar'); await shot(f'ketting{r}_klaar'); await check(await pg.inner_text('#app')); await pg.click('#nx')
                for i in range(2):
                    a=await pg.evaluate(f"KETTINGEN()[2].som[{i}].a"); await pg.fill('#vI','1,00' if slecht and i else str(a).replace('.',',')); await pg.click('#vG'); await shot(f'som{i}'); await pg.click('#nx')
                pt=await pg.evaluate('state.bordjes[16]'); print('ketting',pt,'verwacht',60 if slecht else 100); await shot('bordje'); await pg.click('#go'); continue
            if st['t']=='kratten' and await pg.query_selector('#start'):
                await pg.click('#start')
                for i in range(9):
                    t=await pg.inner_text('.item .it'); k=await pg.evaluate("t=>KRAT_DING.find(x=>x[1]===t)[2]",t)
                    if seed%2 and i==3: k={'n':'a','a':'k','k':'n'}[k]
                    await pg.click(f'.k4kratten [data-k="{k}"]'); await shot('krat%d'%i if i in(0,3,7) else 'krat0'); await pg.click('#nx')
                await shot('krat_eind'); await pg.click('#go'); continue
            if await pg.query_selector('.k4kleur'):
                await pg.click(f'[data-key="b"] >> nth={seed%6}'); await pg.click(f'.k4kleur >> nth={(seed*2+1)%6}'); await shot('naam'); await pg.click('#go'); continue
            if await pg.query_selector('#stop'):
                for i in range(25):
                    await pg.fill('#tIn','1,00'); await pg.click('#tGo'); await check(await pg.inner_text('#app')); await pg.click('#nx')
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
                await (op[GEKOZEN] if '€ 2,50: goedkoper' in txt else random.choice(op)).click(); await pg.clock.run_for(600); await check(await pg.inner_text('#app'))
                if st['t'] in('choice','argue'): await shot(f"{st['i']}_reactie")
                await pg.clock.run_for(6500)
                if await pg.query_selector('#go'): await pg.click('#go')
                elif await pg.query_selector('#nx'): await pg.click('#nx')
                continue
            if await pg.query_selector('#go:not([disabled])'): await pg.click('#go'); continue
            print('VAST',st,txt[:200]); await shot('vast'); break
        d=await pg.evaluate("({s:state.days[16],start:state.dayStart[16],end:state.dayStart[17],kas:state.kas,w:waarde(),opa:state.opa})"); f=d['s']['flags']
        q={2.5:115,2.75:100,3:80}[f['prijs']]; kas=200+2*(q*f['prijs']-(92+.6*q))+(9 if f.get('poster') else 0); eigen=w0+17.5-(6 if f.get('schaats') else 0)-350
        print(seed,W,'prijs',f['prijs'],'kas',d['kas'],'verwacht',round(kas,2),'OK' if abs(kas-d['kas'])<.005 else 'FOUT','| eigen geld',d['w'],'verwacht',round(eigen,2),'OK' if abs(d['w']-eigen)<.005 else 'FOUT','| eind',d['end'],'score',d['s']['bestScore'])
        await pg.click('#go'); await pg.clock.run_for(1500); await check(await pg.inner_text('#app')); await shot('menu')
        await pg.evaluate("study=null;openStudy('lijst',4)"); await pg.clock.run_for(800); await check(await pg.inner_text('#app')); await shot('leerlijst')
        await pg.evaluate("openStudy('verhaal')"); await pg.clock.run_for(500); await check(await pg.inner_text('#app')); await shot('verhaal')
        await pg.evaluate("openStudy('proef')"); await pg.clock.run_for(500); await check(await pg.inner_text('#app'))
        print('fouten',errs); await br.close()
asyncio.run(main())
