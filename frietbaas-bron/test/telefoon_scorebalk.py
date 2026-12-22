import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for W in (320,360,390):
      ctx=await b.new_context(viewport={'width':W,'height':740},device_scale_factor=2,is_mobile=True,has_touch=True)
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('file:///home/claude/frietbaas/build/frietbaas.html'); await pg.wait_for_timeout(600)
      await pg.evaluate("()=>{document.getElementById('lCode').value='"+__import__('os').environ['PROEFCODE']+"';document.getElementById('lPin').value='"+__import__('os').environ['PROEFPIN']+"';doLogin()}")
      await pg.wait_for_timeout(1200)
      await pg.evaluate("()=>{state.bank=123.45;state.cash=14.5;state.hasBank=true;updateMeters()}")
      await pg.wait_for_timeout(2500)
      await pg.screenshot(path=f'/tmp/ph/bank{W}.png',clip={'x':0,'y':0,'width':W,'height':200})
      sw=await pg.evaluate("()=>[document.getElementById('top').scrollWidth,document.getElementById('top').clientWidth,document.getElementById('top').offsetHeight]")
      await pg.tap('#meters'); await pg.wait_for_timeout(300)
      await pg.screenshot(path=f'/tmp/ph/open{W}.png',clip={'x':0,'y':0,'width':W,'height':260})
      await pg.tap('#meters'); await pg.wait_for_timeout(300)
      h2=await pg.evaluate("()=>document.getElementById('top').offsetHeight")
      print(W,sw,h2,errs)
    await b.close()
asyncio.run(main())
