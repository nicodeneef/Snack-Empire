import asyncio,sys
from playwright.async_api import async_playwright
out=sys.argv[1]; W=int(sys.argv[2]); H=int(sys.argv[3]); mob=W<600
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2 if mob else 1,is_mobile=mob,has_touch=mob)
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script("(()=>{let s=12345;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648}})()")
    await pg.clock.install(time=1767600000000)
    await pg.goto('file://'+__import__('os').environ.get('F','/home/claude/frietbaas/build/frietbaas.html')); await pg.wait_for_timeout(600)
    await pg.evaluate("()=>{try{localStorage.clear()}catch(e){}}")
    if len(sys.argv)>4: await pg.add_style_tag(content='#scene{visibility:hidden!important}.pop{display:none!important}*{animation:none!important;transition:none!important}')
    await pg.screenshot(path=f'{out}_0login.png')
    await pg.evaluate("()=>{document.getElementById('lCode').value='"+__import__('os').environ['PROEFCODE']+"';document.getElementById('lPin').value='"+__import__('os').environ['PROEFPIN']+"';doLogin()}")
    await pg.wait_for_timeout(1200)
    # avatar chooser may appear
    await pg.screenshot(path=f'{out}_1.png')
    for i in range(2,12):
      await pg.clock.run_for(6000)
      btn=await pg.query_selector("#app button.btn:not(.small):not([disabled]), #app .opt:not([disabled])")
      if not btn: break
      await btn.click(); await pg.wait_for_timeout(700)
      await pg.screenshot(path=f'{out}_{i}.png')
    print('errs',errs)
    await b.close()
asyncio.run(main())
