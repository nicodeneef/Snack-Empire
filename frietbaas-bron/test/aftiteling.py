# Test de aftiteling in de testversie.  Gebruik: python3 test/aftiteling.py <map spel> <breedte> <hoogte> <uitvoer> [snel]
import asyncio,sys,os
from playwright.async_api import async_playwright
m,b,h,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];snel='snel' in sys.argv;os.makedirs(o,exist_ok=True)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await br.new_page(viewport={'width':b,'height':h});err=[]
        pg.on('pageerror',lambda e:err.append(str(e)));await pg.goto('file://'+os.path.abspath(m)+'/index.html');await pg.wait_for_timeout(1200)
        await pg.get_by_text('Bekijk de aftiteling').click();await pg.wait_for_selector('#af')
        n=0
        async def foto(x):
            nonlocal n;n+=1;await pg.screenshot(path=f'{o}/{n:02d}_{x}.png')
        async def over():  # past alles in beeld en geen overlap tussen tekst en hoofd
            return await pg.evaluate('''()=>{const t=document.querySelector('#af .af-quote'),i=document.querySelector('#af .af-pop .hf');if(!t||!i)return null;const a=t.getBoundingClientRect(),b=i.getBoundingClientRect(),o=document.querySelector('.af-over').getBoundingClientRect(),n=document.querySelector('.af-naam').getBoundingClientRect();return {naam:document.querySelector('.af-naam').textContent,onder:a.bottom<=innerHeight&&a.right<=innerWidth,overlap:!(a.left>b.right||b.left>a.right||a.top>b.bottom||b.top>a.bottom),knop:!(n.left>o.right||o.left>n.right||n.top>o.bottom||o.top>n.bottom),kop:b.top>=0}}''')
        await pg.wait_for_timeout(1700);await foto('begin')
        if snel: await pg.click('.af-over')
        else:
            for i in range(16):
                await pg.wait_for_function('(i)=>{const t=document.querySelector("#af .af-txt");return t&&t.style.visibility=="visible"&&window._l!==document.querySelector(".af-naam").textContent}',arg=i,timeout=9000)
                await pg.evaluate('window._l=document.querySelector(".af-naam").textContent');await pg.wait_for_timeout(700);r=await over();print(r) if (not r or r['overlap'] or r['knop'] or not r['onder'] or not r['kop']) else None;await foto(r['naam'])
                await pg.wait_for_timeout(50);await pg.mouse.click(b//2,h-30)
            await pg.wait_for_selector('.af-rol',timeout=12000);await pg.wait_for_timeout(6500);await foto('rol');await pg.wait_for_timeout(6000);await foto('rol');await pg.mouse.click(b//2,h//2);await pg.wait_for_timeout(1500);await foto('opkomst')
        await pg.wait_for_selector('.af-foto.klik',timeout=9000);await pg.wait_for_timeout(1000);await foto('foto');await pg.wait_for_timeout(5000);await foto('duif')
        await pg.get_by_role('button',name='Klaar',exact=True).click();print('dicht:',await pg.locator('#af').count()==0,'fouten:',err);await br.close()
asyncio.run(main())
