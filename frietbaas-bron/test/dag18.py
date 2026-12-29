# Speelt dag 18 (level 4, les 18) door. Gebruik: python3 dag18.py <seed> <breedte> [map voor schermafdrukken]
import asyncio, random, sys, re, os
from playwright.async_api import async_playwright
seed=int(sys.argv[1]); W=int(sys.argv[2]); OUT=sys.argv[3] if len(sys.argv)>3 else None
random.seed(seed); BAD=re.compile(r'undefined|NaN|\[object|\bnull\b|Infinity')
HTML='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','frietbaas.html'))
B="hasSpaar:true,friteuse:true,partytent:true,happy:50,hasBank:true"
STARTS=['{18:{cash:0,bank:35,spaar:0,opa:119,schuld:0,kas:768.5,%s}}'%B,'{18:{cash:0,bank:30,spaar:0,opa:392,schuld:12.5,kas:683,%s}}'%B,'{18:{cash:20,bank:86,spaar:0,opa:0,schuld:0,kas:768,%s}}'%B,'{}','{15:{cash:7.5,bank:203.5,spaar:81,opa:0,schuld:0,%s}}'%B,'{18:{cash:0,bank:2,spaar:0,opa:350,schuld:0,kas:704,%s}}'%B]
PRIJS=[2.75,2.5,3,None,None,2.5][seed%6]
DUUR=seed%2 if PRIJS else 0; VRIJ=(seed//2)%3; DOEL=2 if VRIJ==0 else seed%2; SLECHT=seed%2
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await br.new_page(viewport={'width':W,'height':900 if W>600 else 844}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.clock.install(); await pg.goto(HTML); await pg.clock.run_for(500)
        await pg.evaluate("startTrial()"); await pg.clock.run_for(500)
        await pg.evaluate(f"state={{...freshState(),avatar:{{skin:'#C98E5C',hair:'#4A2C17',style:'krul',shirt:'#1B6FB5',extra:'geen'}},hasBank:true,dayStart:{STARTS[seed%6]}}}; if({str(PRIJS or 0)}){{state.days[17]={{done:true,bestStars:2,bestScore:70,flags:{{...STORY_DEFAULT[17],prijs:{PRIJS or 0},duurzaam:{str(bool(DUUR)).lower()}}}}};state.prijs={PRIJS or 0};state.duurzaam={str(bool(DUUR)).lower()};state.kraam={{a:'Knapperige',b:'Aardappel',k:'#1B6FB5'}};}} startDay(18)")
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
            if st['t']=='traag' and await pg.query_selector('#start'):
                await pg.click('#start')
                for beurt in range(3 if OUT or not SLECHT else 1):
                    Z=await pg.evaluate(f"TRAAG[{beurt}]"); S=Z['S']; mn=min(x[2] for x in S); await shot(f'traag{beurt}_1'); fout=SLECHT and beurt==0
                    if fout: await pg.click(f"[data-i=\"{max(range(4),key=lambda i:S[i][2])}\"]"); await shot('traag_mis1')
                    await pg.click(f"[data-i=\"{[x[2] for x in S].index(mn)}\"]"); await shot(f'traag{beurt}_1af'); await check(await pg.inner_text('#app')); await pg.click('#nx')
                    goed=[(a,b) for a in range(4) for b in range(a+1,4) if S[a][4]+S[b][4]<=Z['geld'] and min(S[i][5] if i in(a,b) else S[i][2] for i in range(4))>=Z['doel']]
                    een=[a for a in range(4) if S[a][4]<=Z['geld'] and min(S[i][5] if i==a else S[i][2] for i in range(4))>=Z['doel']]
                    if len(goed)!=1 or een: print('NIET EENDUIDIG',beurt,goed,een)
                    if fout:
                        await pg.click('#test'); await shot('traag_mis2')
                        for i in range(4): await pg.click(f'[data-i="{i}"]')
                        await pg.click('#test'); await shot('traag_duur'); await check(await pg.inner_text('#app'))
                        for i in range(4): await pg.click(f'[data-i="{i}"]')
                    for i in goed[0]: await pg.click(f'[data-i="{i}"]')
                    await pg.click('#test'); await shot(f'traag{beurt}_2af'); await check(await pg.inner_text('#app')); await pg.click('#nx')
                    for som in range(2):
                        v=(mn if som==0 else min(S[i][5] if i in goed[0] else S[i][2] for i in range(4)))/Z['mens']
                        if v!=int(v): print('GEEN HEEL GETAL',v)
                        await pg.fill('#vI','7' if fout and som==0 else str(int(v))); await pg.click('#vG'); await shot(f'traag{beurt}_3{som}'); await check(await pg.inner_text('#app')); await pg.click('#nx')
                    print('traag',beurt,await pg.evaluate('state.bordjes[18]'), 'fout' if fout else ''); await shot('bordje')
                    if beurt<(2 if OUT or not SLECHT else 0): await pg.click('#again')
                await pg.click('#go'); continue
            if st['t']=='volgorde':
                await shot('volg0')
                if SLECHT: await pg.click('.opt[data-i="2"]'); await shot('volg_mis')
                for i in range(3): await pg.click(f'.opt[data-i="{i}"]')
                await shot('volg_af'); await check(await pg.inner_text('#app')); await pg.click('#go'); continue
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
                await (op[VRIJ] if 'We hebben een vrije zaterdag' in txt else op[DOEL] if 'Hoeveel wil jij aan het eind' in txt else random.choice(op)).click(); await pg.clock.run_for(600); await check(await pg.inner_text('#app'))
                if st['t'] in('choice','argue'): await shot(f"{st['i']}_reactie")
                await pg.clock.run_for(6500)
                if await pg.query_selector('#go'): await pg.click('#go')
                elif await pg.query_selector('#nx'): await pg.click('#nx')
                continue
            if await pg.query_selector('#go:not([disabled])'): await pg.click('#go'); continue
            print('VAST',st,txt[:200]); await shot('vast'); break
        d=await pg.evaluate("({s:state.days[18],start:state.dayStart[18],end:state.dayStart[19],kas:state.kas,w:waarde(),opa:state.opa})"); f=d['s']['flags']
        p=PRIJS or 2.75; K1,K2=(172.5,208) if DUUR else (161,192); kas=d['start']['kas']-480+115*p-K1+160*p-K2+(12 if VRIJ==0 else 0); eigen=w0+17.5-(5 if VRIJ==1 else 0); ok=lambda a,b:'OK' if abs(a-b)<.005 else 'FOUT'
        print(seed,W,'prijs',f['prijs'],'duurzaam',f['duurzaam'],'kas',d['kas'],'verwacht',round(kas,2),ok(kas,d['kas']),'doel',f['goal'],'| eigen',d['w'],round(eigen,2),ok(eigen,d['w']),'| opa',d['opa'],'kas0',d['start']['kas'],'score',d['s']['bestScore'],d['s']['last'])
        await pg.click('#go'); await pg.clock.run_for(1500); await check(await pg.inner_text('#app')); await shot('menu')
        await pg.evaluate("study=null;openStudy('lijst',4)"); await pg.clock.run_for(800); await check(await pg.inner_text('#app')); await shot('leerlijst')
        await pg.evaluate("openStudy('verhaal')"); await pg.clock.run_for(500); await check(await pg.inner_text('#app')); await shot('verhaal')
        await pg.evaluate("openStudy('proef')"); await pg.clock.run_for(500); await check(await pg.inner_text('#app'))
        print('fouten',errs); await br.close()
asyncio.run(main())
