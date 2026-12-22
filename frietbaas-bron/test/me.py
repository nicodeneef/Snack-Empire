import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':560})
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("state.avatar={skin:'#C98E5C',hair:'#E85AA8',style:'krul',shirt:'#F2C230',extra:'koptelefoon'}; startDay(3); run.flags={}; run.i=run.steps.findIndex(x=>x.who==='me'&&x.t==='choice'); nextStep();"); await pg.wait_for_timeout(5000)
        await pg.screenshot(path='me.png')
        await b.close()
asyncio.run(main())
