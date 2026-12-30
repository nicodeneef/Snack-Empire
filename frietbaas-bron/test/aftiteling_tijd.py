# Meet of beeld en muziek gelijk lopen.  Gebruik: python3 test/aftiteling_tijd.py <map spel> <breedte> <hoogte> [tik]
import asyncio,sys,os
from playwright.async_api import async_playwright
m,b,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);tik='tik' in sys.argv
JS='''async()=>{window._log=[];const S=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(w,o){const c=this.context;window._m=()=>c.currentTime-c0+o;const c0=c.currentTime;_log.push(['muziek start',+(o||0).toFixed(2)]);return S.apply(this,arguments)};aftiteling();while(!document.querySelector('#af'))await new Promise(r=>setTimeout(r,5));const t0=performance.now();const zie={};new MutationObserver(()=>{const a=(n,v)=>{if(v&&!zie[n]){zie[n]=1;_log.push([n,+((performance.now()-t0)/1000).toFixed(2),window._m?+_m().toFixed(2):null])}};const x=document.querySelector('.af-naam');if(x)a(x.textContent,1);a('rol',document.querySelector('.af-rol'));a('foto',document.querySelector('.af-foto'));a('flits',document.querySelector('.klik'))}).observe(document.querySelector('#af'),{subtree:true,childList:true,attributes:true})}'''
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);g=await br.new_page(viewport={'width':b,'height':h});e=[];g.on('pageerror',lambda x:e.append(str(x)))
        await g.goto('file://'+os.path.abspath(m)+'/index.html');await g.wait_for_timeout(1000);await g.evaluate(JS);await g.wait_for_timeout(1500);await g.click('.af-muz');await g.wait_for_timeout(1500);print('knop:',await g.inner_text('.af-muz'))
        await g.screenshot(path=f'/tmp/knop_{b}.png')
        if tik:
            for i in range(200):
                if await g.locator('.af-foto').count(): break
                await g.mouse.click(b//2,h-40);await g.wait_for_timeout(300)
        await g.wait_for_selector('.klik',timeout=200000);await g.wait_for_timeout(300);[print(x) for x in await g.evaluate('_log')];await g.wait_for_timeout(1500);await g.get_by_role('button',name='Klaar',exact=True).click();print('fouten',e);await br.close()
asyncio.run(main())
