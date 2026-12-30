# Test de knop Terugkijken (proeflogin): springt naar elk onderdeel van elke les. Gebruik: python3 terugkijken.py <breedte> <leeg|gespeeld> [map voor schermafdrukken of -] [lessen, bijv. 13,14]
import asyncio, sys, re, os
from playwright.async_api import async_playwright
W=int(sys.argv[1]); GESPEELD=sys.argv[2]=='gespeeld'; OUT=sys.argv[3] if len(sys.argv)>3 and sys.argv[3]!='-' else None
LES=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else [1,2,3,4,6,7,8,9,11,12,13,14,16,17,18,19,21,22,23,24]
BAD=re.compile(r'undefined|NaN|\[object|\bnull\b|Infinity'); fouten=[]
HTML='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','frietbaas.html'))
def fout(*a): fouten.append(a); print('FOUT',*a)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await br.new_page(viewport={'width':W,'height':900 if W>600 else 844}); waar=['start']; pg.on('pageerror',lambda e: fout('JS',waar[0],str(e)[:200]))
        await pg.clock.install(); await pg.goto(HTML); await pg.clock.run_for(500)
        await pg.evaluate("""g=>{const s={...freshState(),avatar:{skin:'#C98E5C',hair:'#4A2C17',style:'krul',shirt:'#1B6FB5',extra:'geen'},cash:3.5,bank:19.9,hasBank:true};
          if(g) [1,2,3,4,6,7,8,9,11,12,13,14].forEach(n=>s.days[n]={done:true,bestStars:2,bestScore:70+n,flags:STORY_DEFAULT[n]});
          localStorage.setItem(LOCAL_KEY+SAVE_KEY,JSON.stringify(s));}""",GESPEELD)
        await pg.evaluate('startTrial()'); await pg.clock.run_for(1000)
        voor=await pg.evaluate('localStorage.getItem(LOCAL_KEY+SAVE_KEY)'); menu=await pg.inner_text('#meters')
        if OUT: await pg.screenshot(path=f'{OUT}/{W}_menu.png')
        await pg.click('#tkOpen'); await pg.clock.run_for(300); totaal=0
        for les in LES:
            await pg.click(f'[data-les="{les}"]'); await pg.clock.run_for(300)
            if OUT and les in(1,7,13): await pg.screenshot(path=f'{OUT}/{W}_lijst{les}.png',full_page=True)
            t=await pg.inner_text('#app'); m=BAD.search(t)
            if m: fout('lijst',les,m.group(0),t[max(0,m.start()-60):m.end()+30])
            stappen=await pg.evaluate("[...document.querySelectorAll('[data-stap]')].map(b=>[b.dataset.stap,b.innerText.replace(/\\n/g,' ')])")
            totaal+=len(stappen); print('les',les,len(stappen),'onderdelen')
            for s,naam in stappen:
                waar[0]=f'les {les} stap {s} {naam}'
                await pg.click(f'[data-stap="{s}"]'); await pg.clock.run_for(8000); t=await pg.inner_text('#app'); m=BAD.search(t)
                if m: fout('TEKST',waar[0],t[max(0,m.start()-60):m.end()+30].replace('\n',' '))
                if len(t)<15: fout('LEEG',waar[0])
                if await pg.evaluate("!document.querySelector('#app button:not([disabled]),#app input:not([disabled]),#app [tabindex],#app [data-i]')"): fout('VAST',waar[0],t[:80])
                if await pg.evaluate("[...document.querySelectorAll('#app .opt')].length && ![...document.querySelectorAll('#app .opt')].some(b=>!b.disabled)"): fout('TE WEINIG GELD',waar[0])
                if min(await pg.evaluate('[state.cash,state.bank,state.spaar||0]'))<-.001: fout('NEG',waar[0])
                if await pg.evaluate('document.documentElement.scrollWidth-innerWidth')>0: fout('BREED',waar[0])
                if OUT and 'De vetvlek' in naam: await pg.screenshot(path=f'{OUT}/{W}_spel.png')
                if await pg.query_selector('#start'):                      # spel starten en er midden in weglopen
                    await pg.click('#start'); await pg.clock.run_for(1500)
                    await pg.click('#tkLijst'); await pg.clock.run_for(90000)
                    if not await pg.query_selector('.tklijst'): fout('KLOK LOOPT DOOR',waar[0],(await pg.inner_text('#app'))[:80])
                else: await pg.click('#tkLijst'); await pg.clock.run_for(200)
                if await pg.evaluate("document.querySelectorAll('#tkBalk').length"): fout('BALK BLIJFT',waar[0])
        if voor!=await pg.evaluate('localStorage.getItem(LOCAL_KEY+SAVE_KEY)'): fout('OPSLAG VERANDERD')
        await pg.click('#tkMenu'); await pg.clock.run_for(1500)
        if menu!=await pg.inner_text('#meters'): fout('SCOREBALK',menu,await pg.inner_text('#meters'))
        await pg.evaluate("startDay(1)"); await pg.evaluate("saveNow()")
        if await pg.evaluate("terug!==null"): fout('terug blijft aan')
        await pg.evaluate("isOpen=async()=>true; loadState=async()=>JSON.parse(localStorage.getItem(LOCAL_KEY+SAVE_KEY)); saveNow=async()=>{}; session={student:{id:'x',name:'Test Leerling',class:'2E'},pin:'0',trial:false}; openMenu()"); await pg.clock.run_for(1000)
        if await pg.query_selector('#tkOpen'): fout('LEERLING ZIET KNOP')
        if not await pg.query_selector('.day'): fout('leerlingmenu leeg')
        print('KLAAR',W,sys.argv[2],totaal,'onderdelen,',len(fouten),'fouten'); await br.close()
asyncio.run(main())
