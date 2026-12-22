import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':1000})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(1500)
        await pg.evaluate("""(()=>{ state.days[1]={flags:{skin:1}}; state.days[2]={flags:{contant:1}}; state.days[4]={flags:{kop:'D'}};
          const mk=(ans)=>{ const c=cpBuild(); c.done=true; c.qs.kennis.forEach((q,i)=>c.ans[q.id]= i%2? (q.a||null):null); c.open.forEach(o=>c.ans[o.id]=ans); return c; };
          const st1={days:{1:{done:true,bestScore:80,bestStars:2}},cp:{1:mk('Behoeften zijn groter dan je geld, dus moet je kiezen.')}};
          const st2={days:{1:{done:true,bestScore:70,bestStars:1}},cp:{1:mk('omdat het moet')}};
          window.__grades=[{student_id:'a',question:'o1',score:2}]; window.__unl=['klas2_dag1'];
          sb={rpc:async(n,a)=>{ if(n==='klas2_overview') return {data:[{student_id:'a',name:'Anna Test',login_code:'2A01',game:SAVE_KEY,state:st1},{student_id:'b',name:'Bram Test',login_code:'2A02',game:SAVE_KEY,state:st2}]};
            if(n==='klas2_grades_for') return {data:window.__grades}; if(n==='klas2_list_unlocks') return {data:window.__unl};
            if(n==='klas2_set_grade'){ window.__grades.push({student_id:a.p_student_id,question:a.p_question,score:a.p_score}); return {}; }
            if(n==='klas2_set_unlock'){ window.__unl.push(a.p_game); return {}; } return {data:[]}; }};
          teacher={key:'x',label:'Boej',classes:['2A']}; teacherPanel('2A'); })()""")
        await pg.wait_for_timeout(800); await pg.screenshot(path='tg1.png', full_page=True)
        await pg.click('#cpGrade'); await pg.wait_for_timeout(800)
        await pg.click('[data-sid="b"][data-v="1"]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='tg2.png', full_page=True)
        await pg.click('#rel'); await pg.wait_for_timeout(200)
        print(await pg.evaluate("JSON.stringify([window.__grades, window.__unl])"))
        print(errs); await b.close()
asyncio.run(main())
