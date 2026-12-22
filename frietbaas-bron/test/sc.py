import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':700})
        errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("state.avatar=null; run={}; run=null; chooseAvatar()"); await pg.wait_for_timeout(300)
        await pg.click('[data-v="krul"]'); await pg.click('[data-v="bril"]'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='av1.png', full_page=True)
        await pg.click('#go'); await pg.wait_for_timeout(800)
        await pg.screenshot(path='av2.png')
        shots=[("startDay(3); run.sceneTime={d:1,h:11,m:0}; run.i=run.steps.findIndex(x=>x.t==='say'&&x.who==='neef'); nextStep();","sc_rain"),
               ("startDay(3); run.sceneTime={d:4,h:12,m:15}; run.i=run.steps.findIndex(x=>x.t==='choice'&&x.who==='cees'); nextStep();","sc_cees"),
               ("startDay(4); run.sceneTime={d:6,h:12,m:0}; run.i=run.steps.findIndex(x=>x.who==='ben'); nextStep();","sc_inspect"),
               ("startDay(1); run.sceneTime={d:2,h:17,m:0}; run.i=run.steps.findIndex(x=>x.t==='choice'&&x.who==='nadja'); nextStep();","sc_nadja"),
               ("startDay(1); run.sceneTime={d:3,h:20,m:0}; run.i=run.steps.findIndex(x=>x.t==='choice'&&x.who==='nadja'); nextStep();","sc_avond")]
        for js,name in shots:
            await pg.evaluate(js); await pg.wait_for_timeout(4500)
            el=await pg.query_selector('#scene'); await el.screenshot(path=name+'.png')
        print(errs); await b.close()
asyncio.run(main())
