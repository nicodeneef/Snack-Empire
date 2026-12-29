# Speelt dag 21 (level 5, les 21) door. Gebruik: python3 dag21.py <seed> <breedte> [map voor schermafdrukken]
import asyncio, random, sys, re, os
from playwright.async_api import async_playwright
seed=int(sys.argv[1]); W=int(sys.argv[2]); OUT=sys.argv[3] if len(sys.argv)>3 else None
random.seed(seed); BAD=re.compile(r'undefined|NaN|\[object|\bnull\b|Infinity')
HTML='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','frietbaas.html'))
B="hasSpaar:true,friteuse:true,partytent:true,happy:50,hasBank:true"
# 0-2: les 16 t/m 19 gespeeld; 3: niets gespeeld; 4: alleen level 3; 5: les 19 gemist, met lening
STARTS=['{20:{cash:0,bank:170,spaar:0,opa:0,schuld:0,kas:667.85,%s}}'%B,'{20:{cash:0,bank:60,spaar:0,opa:0,schuld:0,kas:167,%s}}'%B,'{20:{cash:20,bank:98.5,spaar:0,opa:0,schuld:0,kas:952,%s}}'%B,'{}','{15:{cash:7.5,bank:203.5,spaar:81,opa:0,schuld:0,%s}}'%B,'{19:{cash:0,bank:2,spaar:0,opa:350,schuld:0,kas:531,%s}}'%B]
P=[2.75,2.5,3,None,None,None][seed%6]; DUUR=(seed//2)%2 if P else 0; VRIJ=seed%3; MEE=(seed//2)%3; DOEL=(seed//3)%3; FOUT=seed%2
MK=[('poster','zak'),('bank','tafel'),('zak','bank'),('poster','tafel'),('poster','bank'),('zak','tafel')][seed%6]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await br.new_page(viewport={'width':W,'height':900 if W>600 else 844}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.clock.install(); await pg.goto(HTML); await pg.clock.run_for(500)
        await pg.evaluate("startTrial()"); await pg.clock.run_for(500)
        await pg.evaluate(f"state={{...freshState(),avatar:{{skin:'#C98E5C',hair:'#4A2C17',style:'krul',shirt:'#1B6FB5',extra:'geen'}},hasBank:true,dayStart:{STARTS[seed%6]}}}; if({str(bool(P)).lower()}){{[16,17,18,19].forEach(n=>state.days[n]={{done:true,bestStars:2,bestScore:70,flags:{{...STORY_DEFAULT[n],prijs:{P or 0},duurzaam:{str(bool(DUUR)).lower()}}}}});state.prijs={P or 0};state.duurzaam={str(bool(DUUR)).lower()};state.machine=true;state.kraam={{a:'Knapperige',b:'Aardappel',k:'#1B6FB5'}};state.bordjes={{16:80,17:70,18:90,19:85}};}} startDay(21)")
        kas0=await pg.evaluate('state.kas'); w0=await pg.evaluate('waarde()'); n=0; seen=set(); stappen=0
        async def shot(name):
            nonlocal n
            if OUT and name not in seen:
                seen.add(name); n+=1; await pg.wait_for_timeout(150); await pg.screenshot(path=f'{OUT}/{W}_{n:03d}_{name}.png',full_page=W<600)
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
            if st['t']=='prijsmeester' and await pg.query_selector('#start'):
                await pg.click('#start'); R=await pg.evaluate('PRIJSRONDES'); verwacht=0
                for d,Z in enumerate(R):
                    mis=FOUT and d in(1,3); await shot(f'pm{d}_raad'); keus=Z['dir'] if not mis else ('daalt' if Z['dir']=='stijgt' else 'stijgt')
                    await pg.click(f'[data-d="{keus}"]'); await check(await pg.inner_text('#app')); await shot(f'pm{d}_raad2'); await pg.click('#nx'); await shot(f'pm{d}_schuif')
                    g=[x[1] for x in Z['p']].index(Z['aanbod']); i=Z['start']
                    assert (g>i)==(Z['dir']=='stijgt') and g!=i and sum(x[1]==Z['aanbod'] for x in Z['p'])==1
                    if not (FOUT and d==2):
                        while i!=g: await pg.click('#plus' if g>i else '#min'); i+=1 if g>i else -1
                    await pg.click('#vG'); await check(await pg.inner_text('#app')); await shot(f'pm{d}_klaar'); verwacht+=(0 if mis else 10)+(0 if FOUT and d==2 else 10); await pg.click('#nx')
                s=await pg.evaluate('state.frietjes[21]'); print('prijsmeester',s,'OK' if s==verwacht else 'FOUT'); await shot('puntzak'); await pg.click('#go'); continue
            if st['t']=='kiesvak' and await pg.query_selector('#start'):
                await pg.click('#start'); N=await pg.evaluate("run.steps[run.i-1].items.length")
                for i in range(N):
                    t=await pg.inner_text('.item .it'); k=await pg.evaluate("t=>run.steps[run.i-1].items.find(x=>x[1]===t)[2]",t)
                    if FOUT and i==1: k=await pg.evaluate("k=>run.steps[run.i-1].vakken.find(v=>v[0]!==k)[0]",k)
                    await pg.click(f'.k4kratten [data-k="{k}"]'); await shot(f"{st['i']}_vak{min(i,1)}"); await check(await pg.inner_text('#app')); await pg.click('#nx')
                await shot(f"{st['i']}_vakeind"); await pg.click('#go'); continue
            if await pg.query_selector('[data-m]'):
                for k in MK: await pg.click(f'[data-m="{k}"]')
                ander=[k for k in('poster','zak','bank','tafel') if k not in MK][0]; await pg.click(f'[data-m="{ander}"]'); assert 'al twee' in await pg.inner_text('#app')
                await shot('mkt_keus'); await pg.click('#go'); await pg.clock.run_for(6000); await check(await pg.inner_text('#app')); await shot('mkt_na'); await pg.click('#go'); continue
            if await pg.query_selector('.k4kleur'): await pg.click(f'.k4kleur >> nth={(seed*2+1)%6}'); await pg.click('#go'); continue
            if await pg.query_selector('#stop'):
                for i in range(25):
                    if await pg.query_selector('#tIn'): await pg.fill('#tIn','1,00'); await pg.click('#tGo')
                    else: await (await pg.query_selector_all('.opt'))[0].click()
                    await check(await pg.inner_text('#app')); await pg.click('#nx')
                await pg.click('#stop'); continue
            if await pg.query_selector('#start'): await pg.click('#start'); await pg.clock.run_for(300); await shot(f"{st['t']}_spel"); continue
            if await pg.query_selector('#qIn:not([disabled])'):
                a=await pg.evaluate("txt(run.steps[run.i-1].answer)")
                if FOUT: await pg.fill('#qIn','122,32'); await pg.click('#qGo'); await shot('mis_'+st['id'])
                if await pg.query_selector('#qIn:not([disabled])'): await pg.fill('#qIn',str(a).replace('.',',')); await pg.click('#qGo')
                await shot('na_'+st['id']); await check(await pg.inner_text('#app')); await pg.click('#go'); continue
            if await pg.query_selector('#nx'): await pg.click('#nx'); continue
            op=await pg.query_selector_all('.opt:not([disabled])')
            if op and not (await pg.query_selector('#go')):
                await (op[VRIJ] if 'Een vrije zaterdag' in txt else op[MEE] if 'Even eerlijk' in txt else op[DOEL] if 'Je plan voor deze maand' in txt or 'JE PLAN' in txt else random.choice(op)).click(); await pg.clock.run_for(600); await check(await pg.inner_text('#app'))
                if st['t'] in('choice','fn') : await shot(f"{st['i']}_reactie")
                await pg.clock.run_for(6500)
                if await pg.query_selector('#go'): await pg.click('#go')
                elif await pg.query_selector('#nx'): await pg.click('#nx')
                continue
            if await pg.query_selector('#go:not([disabled])'): await pg.click('#go'); continue
            print('VAST',st,txt[:200]); await shot('vast'); break
        d=await pg.evaluate("({s:state.days[21],end:state.dayStart[22],kas:state.kas,w:waarde(),opa:state.opa,mk:state.marketing,n:run.steps.length})"); f=d['s']['flags']; pr=f['prijs']; g=.7 if f['duurzaam'] else .6
        a=sum({2.5:(125,165),2.75:(120,160),3:(100,135)}[pr]); kas=kas0+a*(pr-g)-192-50+(12 if VRIJ==0 else 0); ok=lambda a,b:'OK' if abs(a-b)<.005 else 'FOUT'; eigen=w0+17.5-(4.5 if VRIJ==2 else 0)-(1.82 if MEE==0 else 0)
        print(seed,W,'prijs',pr,'stevig',f['duurzaam'],'kas',kas0,'->',d['kas'],ok(kas,d['kas']),'doel',f['goal'],'gehaald',d['kas']>=f['goal'],'(verwacht',DOEL<2 or VRIJ==0,') eigen',ok(eigen,d['w']),d['w'],'opa',d['opa'],'mk',d['mk'],'stappen',d['n'],'score',d['s']['bestScore'])
        await pg.click('#go'); await pg.clock.run_for(1500); await check(await pg.inner_text('#app')); await shot('menu')
        for t in('lijst','verhaal','proef'):
            await pg.evaluate(f"study=null;openStudy('{t}',5)"); await pg.clock.run_for(800); await check(await pg.inner_text('#app')); await shot(t)
        print('fouten',errs); await br.close()
asyncio.run(main())
