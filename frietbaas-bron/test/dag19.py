# Speelt dag 19 (level 4, les 19) door. Gebruik: python3 dag19.py <seed> <breedte> [map voor schermafdrukken]
import asyncio, random, sys, re, os
from playwright.async_api import async_playwright
seed=int(sys.argv[1]); W=int(sys.argv[2]); OUT=sys.argv[3] if len(sys.argv)>3 else None
random.seed(seed); BAD=re.compile(r'undefined|NaN|\[object|\bnull\b|Infinity')
HTML='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','frietbaas.html'))
B="hasSpaar:true,friteuse:true,partytent:true,happy:50,hasBank:true"
STARTS=['{19:{cash:0,bank:52.5,spaar:0,opa:119,schuld:0,kas:703.75,%s}}'%B,'{19:{cash:0,bank:42.5,spaar:0,opa:392,schuld:12.5,kas:510,%s}}'%B,'{19:{cash:20,bank:98.5,spaar:0,opa:0,schuld:0,kas:760,%s}}'%B,'{}','{15:{cash:7.5,bank:203.5,spaar:81,opa:0,schuld:0,%s}}'%B,'{19:{cash:0,bank:2,spaar:0,opa:350,schuld:0,kas:531,%s}}'%B]
OUD=[2.75,2.5,3,None,None,2.5][seed%6]; NIEUW=[2.5,2.75,3][seed%3]
DUUR=seed%2 if OUD else 0; VRIJ=(seed//2)%3; LOON=[50,100,0][seed%3]; SLECHT=seed%2
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await br.new_page(viewport={'width':W,'height':900 if W>600 else 844}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.clock.install(); await pg.goto(HTML); await pg.clock.run_for(500)
        await pg.evaluate("startTrial()"); await pg.clock.run_for(500)
        await pg.evaluate(f"state={{...freshState(),avatar:{{skin:'#C98E5C',hair:'#4A2C17',style:'krul',shirt:'#1B6FB5',extra:'geen'}},hasBank:true,dayStart:{STARTS[seed%6]}}}; if({str(OUD or 0)}){{state.days[16]={{done:true,bestStars:2,bestScore:70,flags:{{...STORY_DEFAULT[16],prijs:{OUD or 0}}}}};state.days[18]={{done:true,bestStars:2,bestScore:70,flags:{{...STORY_DEFAULT[18],prijs:{OUD or 0},duurzaam:{str(bool(DUUR)).lower()}}}}};state.prijs={OUD or 0};state.duurzaam={str(bool(DUUR)).lower()};state.kraam={{a:'Knapperige',b:'Aardappel',k:'#1B6FB5'}};state.bordjes={{16:80,17:70,18:90}};}} startDay(19)")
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
            if st['t']=='markt' and await pg.query_selector('#start'):
                await pg.click('#start'); W_={x[1].lower():x[2] for x in await pg.evaluate('MARKT_WEER')}
                for d in range(5):
                    t=await pg.inner_text('.item .it'); k=W_[t.split(': ')[1].strip().lower()]; await shot(f'markt{d}_koop'); x=k
                    if SLECHT and d in(1,3):
                        keus=[int(await o.get_attribute('data-k')) for o in await pg.query_selector_all('.opt')]; x=[y for y in keus if y!=k][d//2]
                    await pg.click(f'.opt[data-k="{x}"]'); await shot(f'markt{d}_koop2'); await check(await pg.inner_text('#app')); await pg.click('#nx')
                    a=min(x,k); R=round(a*2.75-(x*.6+92),2)
                    if d==0: await pg.click('#vG'); await check(await pg.inner_text('#app'))
                    mis=SLECHT and d==2; await pg.click('[data-s="%s"]'%('winst' if (R>0)!=bool(mis) else 'verlies')); await pg.fill('#vI',('%.2f'%abs(R)).replace('.',',')); await pg.click('#vG')
                    if not mis and not await pg.query_selector('#vF .goed'): print('SOM FOUT',k,x,R)
                    await shot(f'markt{d}_som'); await check(await pg.inner_text('#app')); await pg.click('#nx')
                print('markt',await pg.evaluate('state.bordjes[19]'),'verwacht',80 if SLECHT and False else ('85' if SLECHT else 100)); await shot('bordje'); await pg.click('#go'); continue
            if st['t']=='kiesvak' and await pg.query_selector('#start'):
                await pg.click('#start'); N=await pg.evaluate("run.steps[run.i-1].items.length")
                for i in range(N):
                    t=await pg.inner_text('.item .it'); k=await pg.evaluate("t=>run.steps[run.i-1].items.find(x=>x[1]===t)[2]",t)
                    if seed%2 and i==1: k=await pg.evaluate("k=>run.steps[run.i-1].vakken.find(v=>v[0]!==k)[0]",k)
                    await pg.click(f'.k4kratten [data-k="{k}"]'); await shot(f"{st['i']}_vak{min(i,1)}"); await check(await pg.inner_text('#app')); await pg.click('#nx')
                await shot(f"{st['i']}_vakeind"); await pg.click('#go'); continue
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
                await (op[VRIJ] if 'wat een rekenweek' in txt else op[[2.5,2.75,3].index(NIEUW)] if 'Een lage prijs lokt' in txt else op[[50,100,0].index(LOON)] if 'Hoeveel neem je' in txt else random.choice(op)).click(); await pg.clock.run_for(600); await check(await pg.inner_text('#app'))
                if st['t'] in('choice','argue'): await shot(f"{st['i']}_reactie")
                await pg.clock.run_for(6500)
                if await pg.query_selector('#go'): await pg.click('#go')
                elif await pg.query_selector('#nx'): await pg.click('#nx')
                continue
            if await pg.query_selector('#go:not([disabled])'): await pg.click('#go'); continue
            print('VAST',st,txt[:200]); await shot('vast'); break
        d=await pg.evaluate("({s:state.days[19],start:state.dayStart[19],end:state.dayStart[20],kas:state.kas,w:waarde(),opa:state.opa,schuld:state.schuld})"); f=d['s']['flags']
        n={2.5:200,2.75:192,3:160}[NIEUW]; C=n*(.7 if DUUR else .6)+96; W1=n*NIEUW-C; W2=30*NIEUW-C; O0=d['start']['opa']; kas=d['start']['kas']+W1+W2-O0-LOON; eigen=w0+17.5+LOON+O0-(5 if VRIJ==0 else 0); ok=lambda a,b:'OK' if abs(a-b)<.005 else 'FOUT'
        print(seed,W,'prijs',f['prijs'],'duurzaam',f['duurzaam'],'winst',f['winst'],round(W1+W2,2),ok(f['winst'],W1+W2),'kas',d['kas'],'verwacht',round(kas,2),ok(kas,d['kas']),'| eigen',d['w'],round(eigen,2),ok(eigen,d['w']),'| opa',O0,d['opa'],'kas0',d['start']['kas'],'eindstart',d['end']['kas'],'score',d['s']['bestScore'])
        await pg.click('#go'); await pg.clock.run_for(1500); await check(await pg.inner_text('#app')); await shot('menu')
        await pg.evaluate("study=null;openStudy('lijst',4)"); await pg.clock.run_for(800); await check(await pg.inner_text('#app')); await shot('leerlijst')
        await pg.evaluate("openStudy('verhaal')"); await pg.clock.run_for(500); await check(await pg.inner_text('#app')); await shot('verhaal')
        await pg.evaluate("openStudy('proef')"); await pg.clock.run_for(500); await check(await pg.inner_text('#app'))
        print('fouten',errs); await br.close()
asyncio.run(main())
