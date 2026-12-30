# Speelt dag 23 (level 5, les 23) door. Gebruik: python3 dag23.py <seed> <breedte> [map voor schermafdrukken]
import asyncio, random, sys, re, os
from playwright.async_api import async_playwright
seed=int(sys.argv[1]); W=int(sys.argv[2]); OUT=sys.argv[3] if len(sys.argv)>3 else None
random.seed(seed); BAD=re.compile(r'undefined|NaN|\[object|\bnull\b|Infinity')
HTML='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','frietbaas.html'))
B="hasSpaar:true,friteuse:true,partytent:true,happy:50,hasBank:true"
# 0-2: les 16 t/m 22 gespeeld; 3: niets gespeeld; 4: alleen level 3; 5: les 22 gemist
STARTS=['{23:{cash:0,bank:205,spaar:0,opa:0,schuld:0,kas:1577.05,%s}}'%B,'{23:{cash:0,bank:77.5,spaar:0,opa:0,schuld:0,kas:990,%s}}'%B,'{23:{cash:20,bank:107,spaar:0,opa:0,schuld:0,kas:1840.2,%s}}'%B,'{}','{15:{cash:7.5,bank:203.5,spaar:81,opa:0,schuld:0,%s}}'%B,'{22:{cash:0,bank:2,spaar:0,opa:0,schuld:0,kas:891,%s}}'%B]
P=[2.75,2.5,3,None,None,None][seed%6]; DUUR=(seed//2)%2 if P else 0; VRIJ=seed%3; OPS=(seed//2)%3; CEES=(seed//3)%3; DOEL=(seed//3)%3; FOUT=seed%2
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await br.new_page(viewport={'width':W,'height':900 if W>600 else 844}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.clock.install(); await pg.goto(HTML); await pg.clock.run_for(500)
        await pg.evaluate("startTrial()"); await pg.clock.run_for(500)
        await pg.evaluate(f"state={{...freshState(),avatar:{{skin:'#C98E5C',hair:'#4A2C17',style:'krul',shirt:'#1B6FB5',extra:'geen'}},hasBank:true,dayStart:{STARTS[seed%6]}}}; if({str(bool(P)).lower()}){{[16,17,18,19,21,22].forEach(n=>state.days[n]={{done:true,bestStars:2,bestScore:70,flags:{{...STORY_DEFAULT[n],prijs:{P or 0},duurzaam:{str(bool(DUUR)).lower()},...(n===22?{{opslag:{[75,85,95][OPS]}}}:{{}})}}}});state.opslag={[75,85,95][OPS]};state.prijs={P or 0};state.duurzaam={str(bool(DUUR)).lower()};state.machine=true;state.kraam={{a:'Knapperige',b:'Aardappel',k:'#1B6FB5'}};state.bordjes={{16:80,17:70,18:90,19:85}};}} startDay(23)")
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
            if st['t']=='scanfout' and await pg.query_selector('#start'):
                await pg.click('#start'); verw=0
                for q in range(8):
                    await shot(f'scan{min(q,3)}'); await pg.click('[data-p]:not([disabled])'); await shot(f'scan_open{min(q,1)}'); t=await pg.inner_text('.k5pist'); k=await pg.evaluate("t=>{const x=SCAN.find(p=>t.includes(p[1]));return x[2]===x[3]}",t)
                    if FOUT and q==1: k=not k
                    else: verw+=1
                    await pg.click('#kJa' if k else '#kNee'); await check(await pg.inner_text('#app')); await shot(f'scan_na{min(q,2)}')
                await pg.click('#nx'); print('scan','OK' if f'{verw} van 8 goed' in await pg.inner_text('#app') else 'FOUT'); await shot('scan_eind'); await pg.click('#go'); continue
            if st['t']=='kluizen' and await pg.query_selector('#start'):
                await pg.click('#start'); R=await pg.evaluate('KLUIS'); verwacht=0
                for d,(e,naam,C,T) in enumerate(R):
                    V=round(C/(100+T)*100,2); B_=round(C-V,2); await shot(f'kl{d}_a'); mis=FOUT and d in(0,1)
                    await shot(f'kl{d}_b')
                    if d==0: await pg.click('#ksT'); await shot('kl_tip')
                    a,b=(V,B_) if not mis else (C,.1) if d==0 else (V,1); await pg.fill('#ksA',str(a).replace('.',',')); await pg.fill('#ksB',str(b).replace('.',',')); await pg.click('#ksG'); verwacht+=(12 if a==V else 0)+(8 if b==B_ else 0); await pg.clock.run_for(900); await check(await pg.inner_text('#app')); await shot(f'kl{d}_c'); await pg.click('#nx')
                s=await pg.evaluate('state.frietjes[23]'); print('kluizen',s,'OK' if s==verwacht else 'FOUT'); await shot('puntzak'); await pg.click('#go'); continue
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
            if st['t']=='argue':
                goed=await pg.evaluate("run.steps[run.i-1].args.findIndex(a=>a.ok)"); fout=await pg.evaluate("run.steps[run.i-1].args.findIndex(a=>!a.ok)")
                if FOUT: await pg.click(f'.opt[data-i="{fout}"]'); await check(await pg.inner_text('#app'))
                await pg.click(f'.opt[data-i="{goed}"]'); await shot('leon'); await pg.clock.run_for(7000); await pg.click('#go'); continue
            op=await pg.query_selector_all('.opt:not([disabled])')
            if op and not (await pg.query_selector('#go')):
                await (op[VRIJ] if 'Het is Moederdag' in txt else op[CEES] if 'nieuwe parasol' in txt else op[DOEL] if 'Je plan voor deze maand' in txt or 'JE PLAN' in txt else random.choice(op)).click(); await pg.clock.run_for(600); await check(await pg.inner_text('#app'))
                if st['t'] in('choice','fn') : await shot(f"{st['i']}_reactie")
                await pg.clock.run_for(6500)
                if await pg.query_selector('#go'): await pg.click('#go')
                elif await pg.query_selector('#nx'): await pg.click('#nx')
                continue
            if await pg.query_selector('#go:not([disabled])'): await pg.click('#go'); continue
            print('VAST',st,txt[:200]); await shot('vast'); break
        d=await pg.evaluate("({s:state.days[23],kas:state.kas,w:waarde(),cola:state.cola,pot:state.potje,n:run.steps.length})"); f=d['s']['flags']; pr=f['prijs']; g=.7 if f['duurzaam'] else .6
        n=2*{2.5:165,2.75:160,3:135}[pr]; o,v,c,cb=[(75,1.4,100,.13),(85,1.48,95,.13),(95,1.56,75,.14)][OPS if P else 1]; assert f['opslag']==o; pb={2.5:.23,2.75:.25,3:.27}[pr]
        kas=kas0+n*(pr-g)-192-2*c*.8+2*c*v+(12 if VRIJ==0 else 0); ok=lambda a,b:'OK' if abs(a-b)<.005 else 'FOUT'; eigen=w0+17.5-(5 if VRIJ==1 else 0)
        print(seed,W,'prijs',pr,'opslag',o,'kas',kas0,'->',d['kas'],ok(kas,d['kas']),'potje',d['pot'],ok(n*pb+2*c*cb,d['pot']),'voorraad',d['cola'],ok(200-2*c,d['cola']),'doel',f['goal'],'gehaald',d['kas']>=f['goal'],ok((d['kas']>=f['goal']),DOEL<2 or VRIJ==0),'eigen',ok(eigen,d['w']),'stappen',d['n'],'score',d['s']['bestScore'])
        await pg.click('#go'); await pg.clock.run_for(1500); await check(await pg.inner_text('#app')); await shot('menu')
        for t in('lijst','verhaal','proef'):
            await pg.evaluate(f"study=null;openStudy('{t}',5)"); await pg.clock.run_for(800); await check(await pg.inner_text('#app')); await shot(t)
        print('fouten',errs); await br.close()
asyncio.run(main())
