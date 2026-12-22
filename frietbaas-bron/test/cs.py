import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page()
        await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(500)
        await pg.evaluate('startTrial()'); await pg.wait_for_timeout(500)
        await pg.evaluate("run=null; chooseAvatar()"); await pg.click('[data-v="krul"]')
        print(await pg.evaluate("(()=>{const b=document.querySelector('[data-v=\"krul\"]'); const c=getComputedStyle(b); return [b.className, c.color, c.opacity, c.backgroundColor, b.disabled]})()"))
        await b.close()
asyncio.run(main())
