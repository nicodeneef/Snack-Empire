# Checkpoint 1 t/m 5: leerling maakt en levert in, begeleider kijkt na en geeft vrij, leerling ziet cijfer. Nagemaakte database.
# Gebruik: python3 checkpoint2.py <seed> <breedte> [map] [niveauklas] [goed|fout] [checkpoint 1-5, standaard 2]
import asyncio,os,sys,random
from playwright.async_api import async_playwright
seed=int(sys.argv[1]); W=int(sys.argv[2]); OUT=sys.argv[3] if len(sys.argv)>3 else ''; KL=sys.argv[4] if len(sys.argv)>4 else '2E'; GOED=(sys.argv[5] if len(sys.argv)>5 else 'goed')=='goed'; NR=int(sys.argv[6]) if len(sys.argv)>6 else 2
random.seed(seed)
HTML='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','frietbaas.html'))
MOCK="""window.KL='%s';window.OPEN=new Set(['klas2_dag1','klas2_dag2','klas2_dag3','klas2_dag4','klas2_dag5','klas2_dag6','klas2_dag7','klas2_dag8','klas2_dag9','klas2_dag10'%s]);window.SAVE=null;window.GR=[];window.CLIP='';
navigator.clipboard.writeText=async t=>{CLIP=t};sb={rpc:async(n,a)=>{
 if(n==='klas2_login')return{data:[{id:'x',name:'Anna van den Test',class:KL}]};if(n==='game_load')return{data:SAVE};if(n==='game_save'){SAVE=JSON.parse(JSON.stringify(a.p_state));return{};}
 if(n==='game_is_unlocked')return{data:OPEN.has(a.p_game)};if(n==='klas2_verify_key')return{data:[{label:'Test',classes:[KL]}]};
 if(n==='klas2_set_unlock'){a.p_on?OPEN.add(a.p_game):OPEN.delete(a.p_game);return{};}
 if(n==='klas2_set_grade'){GR=GR.filter(g=>!(g.game===a.p_game&&g.question===a.p_question));GR.push({student_id:a.p_student_id,game:a.p_game,question:a.p_question,score:a.p_score});return{};}
 if(n==='klas2_grades_for')return{data:GR.filter(g=>g.game===a.p_game)};if(n==='klas2_my_grades')return{data:OPEN.has(a.p_game+'_vrij')?GR.filter(g=>g.game===a.p_game):[]};
 if(n==='klas2_list_unlocks')return{data:[...OPEN]};if(n==='klas2_overview')return{data:[{student_id:'x',name:'Anna van den Test',login_code:KL+'01',game:'klas2_h1',state:SAVE||{days:{}}}]};return{data:null};}}"""%(KL,",'klas2_dag11','klas2_dag12','klas2_dag13','klas2_dag14','klas2_dag15'"+(",'klas2_dag16','klas2_dag17','klas2_dag18','klas2_dag19','klas2_dag20'"+(",'klas2_dag21','klas2_dag22','klas2_dag23','klas2_dag24','klas2_dag25'" if NR==5 else "") if NR>=4 else "") if NR>=3 else "")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':W,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('dialog',lambda d:(print('BAD browservenster',d.message),asyncio.ensure_future(d.dismiss())))
        sh=0
        async def shot(n):
            nonlocal sh
            sh+=1
            if OUT: await pg.screenshot(path=f'{OUT}/{W}_{sh:02d}_{n}.png',full_page=True)
            br=await pg.evaluate('document.documentElement.scrollWidth-innerWidth')
            if br>0: print('BREED',n,br)
        await pg.goto(HTML); await pg.evaluate(MOCK)
        verz=['verzER','verzVol','verzNiet',None][seed%4]
        await pg.evaluate("""([seed,verz])=>{const F=n=>({...STORY_DEFAULT[n]});const d={};for(const n of [1,2,3,4,6,7,8,9]) d[n]={done:true,bestStars:2,bestScore:70+n,flags:n<5?{}:F(n)};d[4].flags={kop:'C'};
          if(seed%2)delete d[8].flags.lening;if(verz){delete d[9].flags.verzER;d[9].flags[verz]=true}else{delete d[9];delete d[6];delete d[8]}
          SAVE={...freshState(),avatar:{skin:'#C98E5C',hair:'#4A2C17',style:'krul',shirt:'#1B6FB5',extra:'geen'},hasBank:true,l2:true,days:d,dayStart:{8:{cash:0,bank:2,spaar:seed%3?37.35:0,hasSpaar:true},10:{cash:0,bank:3.5,spaar:0,hasSpaar:true,friteuse:true,partytent:true,opa:12}}}}""",[seed,verz])
        if NR>=3: # level 3 gespeeld; bij seed 3 zijn maand 1 en 3 gemist
            await pg.evaluate('''seed=>{const d=SAVE.days;d[10]={done:true,cp:true};for(const n of [11,12,13,14]) d[n]={done:true,bestStars:2,bestScore:70,flags:{...STORY_DEFAULT[n]}};d[13].flags.uren=seed%2?26:16;d[12].flags.uren=seed%2?19:16;const f=d[14].flags;delete f.contract;f[['boos','contract','daanpraat'][seed%3]]=1;if(seed%4===3){delete d[11];delete d[13]}SAVE.l3=true;SAVE.dayStart[15]={cash:0,bank:300,spaar:0,hasSpaar:true,friteuse:true,partytent:true}}''',seed)
        if NR>=4: # level 4 gespeeld; bij seed 3 (mod 4) zijn maand 1, 2, 3 en 4 gemist
            await pg.evaluate('''seed=>{const d=SAVE.days;d[15]={done:true,cp:true};for(const n of [16,17,18,19]) d[n]={done:true,bestStars:2,bestScore:70,flags:{...STORY_DEFAULT[n],duurzaam:!!(seed%2)}};d[16].flags.prijs=[2.75,2.5,3][seed%3];d[19].flags.prijs=[2.5,3,2.75][seed%3];if(seed%4===3){for(const n of [16,17,18,19]) delete d[n]}SAVE.l4=true;SAVE.dayStart[20]={cash:0,bank:120,spaar:0,hasSpaar:true,friteuse:true,partytent:true,opa:0,schuld:0,kas:600}}''',seed)
        if NR==5: # level 5 gespeeld; bij seed 3 (mod 4) zijn alle maanden gemist
            await pg.evaluate('''seed=>{const d=SAVE.days;d[20]={done:true,cp:true};const pr=[2.75,2.5,3][seed%3],op=[85,75,95][seed%3];for(const n of [21,22,23,24]) d[n]={done:true,bestStars:2,bestScore:70,flags:{...STORY_DEFAULT[n],prijs:pr,opslag:op,duurzaam:!!(seed%2)}};if(seed%4===3){for(const n of [21,22,23,24]) delete d[n]}SAVE.l5=true;SAVE.dayStart[25]={cash:0,bank:240,spaar:0,hasSpaar:true,friteuse:true,partytent:true,opa:0,schuld:0,kas:2141,happy:60}}''',seed)
        await pg.fill('#lCode',KL+'01'); await pg.fill('#lPin','1234'); await pg.click('#lGo'); await pg.wait_for_selector('.day'); await pg.wait_for_timeout(200); await shot('menu')
        await pg.click(f'.day[data-day="{NR*5}"]'); await pg.wait_for_timeout(200); await shot('intro'); await pg.click('#go')
        for k in range(60):
            t=await pg.inner_text('#app')
            for x in ('undefined','NaN','null','[object'):
                if x in t: print('BAD',x,t[:200])
            if 'ingeleverd' in t: break
            if 'Start deel' in t: await pg.click('#go'); continue
            q=await pg.evaluate(f"(()=>{{const c=state.cp[{NR}];return [c.qs.kennis,c.qs.reken,c.open][c.part][c.i]}})()"); part=await pg.evaluate(f'state.cp[{NR}].part')
            goed=GOED or random.random()<.4
            if part==2: await shot('open_'+q['id']); await pg.fill('#oIn','Dit is mijn antwoord met het begrip en de reden.')
            elif q['t'] in('mc','tf'):
                n=len(set(q.get('o') or [])); 
                if q['t']=='mc' and (q['a'] not in q['o'] or n!=len(q['o'])): print('BAD opties',q)
                if part==1 or k<3: await shot(q['id'])
                v=q['a'] if goed else random.choice(q.get('o') or ['Juist','Onjuist']); i=await pg.evaluate("v=>[...document.querySelectorAll('.opt')].findIndex(b=>b.dataset.v===v)",v); await pg.locator('.opt').nth(i).click()
            elif q['t']=='sort':
                await shot(q['id']+'sort')
                for j,it in enumerate(q['items']): await pg.click(f'[data-j="{j}"][data-s="{it[1] if goed else random.choice("lr")}"]')
            else:
                await shot(q['id']); await pg.fill('#nIn',(str(q['a']) if goed else str(q['a']+1)).replace('.',','))
                import re; print('   ',re.sub('<[^>]+>','',q['q']).replace('\xa0',' '),'=>',q['a'])
            await pg.click('#nx'); await pg.wait_for_timeout(60)
            if part==2 and q['id']=='o3':
                await shot('inleveren'); await pg.click('#askNee'); 
                if not await pg.query_selector('#oIn') or 'mijn antwoord' not in await pg.input_value('#oIn'): print('BAD terug na nee')
                await pg.click('#nx'); await pg.click('#askJa'); await pg.wait_for_timeout(100)
            if k==9: # tussendoor opnieuw inloggen: verder waar je was
                voor=await pg.evaluate(f'[state.cp[{NR}].part,state.cp[{NR}].i]'); await pg.evaluate('openMenu()'); await pg.wait_for_selector('.day'); await pg.click(f'.day[data-day="{NR*5}"]'); await pg.wait_for_selector('#go'); await pg.click('#go'); 
                if voor!=await pg.evaluate(f'[state.cp[{NR}].part,state.cp[{NR}].i]'): print('BAD hervatten')
        if NR==5: # eerst de aftiteling (hier overgeslagen: zie test/aftiteling.py)
            await shot('slot'); print('aftiteling aangeboden:',await pg.query_selector('#go') is not None); await pg.click('#sk')
        await pg.wait_for_timeout(300); t=await pg.inner_text('#app'); await shot('ingeleverd'); print('voor vrijgave antwoorden dicht:', 'Jouw antwoorden' not in t and 'CIJFER' not in t.upper().replace('JE CIJFER',''), '|', ' '.join(t.split())[60:190])
        for x in await pg.evaluate(f"state.cp[{NR}].open.map(o=>o.q.replace(/<[^>]+>/g,''))"): print('    open:',x.replace('\xa0',' '))
        await pg.evaluate('openMenu()'); await pg.wait_for_selector('.day'); await pg.wait_for_timeout(200); print('menu:',' '.join((await pg.inner_text(f'.day[data-day="{NR*5}"]')).split()),'geld',await pg.evaluate('totaal()')); await shot('menu_na')
        # begeleider
        await pg.evaluate("logout();showTeacherLogin()"); await pg.fill('#tKey','k'); await pg.click('#tGo'); await pg.wait_for_selector('table'); await shot('paneel'); print('paneel:',' '.join((await pg.inner_text('table tr:nth-child(2)')).split()))
        await pg.click(f'[data-lv="{NR}"]'); await pg.wait_for_timeout(200)
        await pg.click(f'[data-cp="{NR}"]'); await pg.wait_for_selector('[data-sid]')
        sc=[2,1,2]
        for i in range(3):
            await pg.click(f'[data-q="{i}"]'); await pg.wait_for_timeout(150); await pg.click(f'[data-sid][data-v="{sc[i]}"]'); await pg.wait_for_timeout(80); await shot(f'nakijken_{i+1}')
        await pg.click('#rel'); await pg.click('#copy'); await pg.wait_for_timeout(100); print('klembord:',(await pg.evaluate('CLIP')).split('\n')[1]); print('vrijgave:',await pg.evaluate(f"OPEN.has('klas2_cp{NR}_vrij')"),await pg.evaluate("GR.map(g=>g.game+g.question+g.score)"))
        await pg.evaluate("document.querySelectorAll('body > div[style*=fixed]').forEach(x=>x.remove());showLogin()"); await pg.fill('#lCode',KL+'01'); await pg.fill('#lPin','1234'); await pg.click('#lGo'); await pg.wait_for_selector('.day'); await pg.click(f'.day[data-day="{NR*5}"]'); await pg.wait_for_timeout(400); await shot('uitslag'); print('uitslag:',' '.join((await pg.inner_text('.tiles')).split()))
        print(seed,W,KL,'fouten',errs); await b.close()
asyncio.run(main())
