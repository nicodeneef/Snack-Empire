# Controleert menu (level 2 dicht/open) en begeleiderspaneel met een nagemaakte database
import asyncio,os,sys
from playwright.async_api import async_playwright
OUT=sys.argv[1]
HTML='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','frietbaas.html'))
MOCK="""window.OPEN=new Set(%s);window.SAVE=null;window.CALLS=[];sb={rpc:async(n,a)=>{CALLS.push([n,a.p_game||'',a.p_on]);
 if(n==='klas2_login')return{data:[{id:'x',name:'Anna van den Test',class:'2A'}]};if(n==='game_load')return{data:SAVE};if(n==='game_save'){SAVE=JSON.parse(JSON.stringify(a.p_state));return{};}
 if(n==='game_is_unlocked')return{data:OPEN.has(a.p_game)};if(n==='klas2_verify_key')return{data:[{label:'Test',classes:['2A','2B']}]};
 if(n==='klas2_list_unlocks')return{data:[...OPEN]};if(n==='klas2_overview')return{data:[{student_id:'x',name:'Anna van den Test',login_code:'2A01',game:'klas2_h1',state:SAVE||{days:{}}}]};return{data:null};}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':1300,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(HTML)
        await pg.evaluate(MOCK%"['klas2_dag1','klas2_dag2']")
        await pg.evaluate("SAVE={...freshState(),avatar:{skin:'#C98E5C',hair:'#4A2C17',style:'krul',shirt:'#1B6FB5',extra:'geen'},dayStart:{5:{cash:2,bank:20}},days:{1:{done:true,bestStars:2,bestScore:75}}}")
        await pg.fill('#lCode','2A01'); await pg.fill('#lPin','1234'); await pg.click('#lGo'); await pg.wait_for_selector('.day')
        t=await pg.inner_text('#app'); print('level 2 verborgen als dag 6 dicht is:', 'Level 2' not in t, '| spaarbalk verborgen:', await pg.evaluate("$('goal').classList.contains('hidden')")); await pg.screenshot(path=OUT+'/menu_l1.png',full_page=True)
        await pg.evaluate("OPEN.add('klas2_dag6'); openMenu()"); await pg.wait_for_function("document.body.innerText.includes('Level 2')"); await pg.wait_for_timeout(300)
        print('dag 6 open, 7 dicht:', await pg.evaluate("[6,7,10].map(n=>document.querySelector(`.day[data-day=\"${n}\"]`).disabled)")); await pg.screenshot(path=OUT+'/menu_l2.png',full_page=True)
        await pg.click('.day[data-day="6"]'); await pg.wait_for_timeout(300); print('begin dag 6:', await pg.evaluate("[state.dayStart[6],state.cash,state.bank]"))
        await pg.evaluate("run.i=2;nextStep()"); await pg.wait_for_timeout(2500); print('naam:', 'Anna! Moet' in await pg.inner_text('#app')); await pg.screenshot(path=OUT+'/rij.png')
        await pg.evaluate("state.l2=true;state.days[6]={done:true,bestStars:3,bestScore:88};state.dayStart[7]={cash:2,bank:41};state.days[2]={done:true,bestStars:1,bestScore:60};state.cash=1;state.bank=1;state.study2={proefBest:8};saveNow()")
        await pg.evaluate("openMenu()"); await pg.wait_for_selector('#studyBtn2'); print('menu na herspelen level 1 toont level 2-geld:', await pg.evaluate("[state.cash,state.bank]"))
        await pg.click('#studyBtn'); await pg.wait_for_selector('.leerlijst'); print('leerlijst level 1:', 'Leerlijst level 1' in await pg.inner_text('#app'))
        await pg.evaluate("document.body.classList.remove('study-on');logout();showTeacherLogin()"); await pg.fill('#tKey','k'); await pg.click('#tGo'); await pg.wait_for_selector('table'); await pg.screenshot(path=OUT+'/paneel.png',full_page=True)
        await pg.click('[data-g="klas2_dag6"]'); await pg.wait_for_timeout(200); print('paneel:', await pg.evaluate("CALLS.filter(c=>c[0]==='klas2_set_unlock')"), 'dag 7 niet in paneel:', await pg.query_selector('[data-g="klas2_dag7"]') is None)
        print('fouten',errs); await b.close()
asyncio.run(main())
