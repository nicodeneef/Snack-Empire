# Lesbrieven level 4: maakt pdf's van de tekst in level4/*.md (uitvoer uit het Claude Doc). Gebruik: python3 level4.py <uitvoermap>
import markdown, re, asyncio, os, sys
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1]
N=[('0-voor-alle-lessen','Lesbrief level 4 - Voor alle lessen'),('les-16','Lesbrief les 16 - De kraam gaat open'),('les-17','Lesbrief les 17 - Schoon of goedkoop'),('les-18','Lesbrief les 18 - Sneller snijden'),('les-19','Lesbrief les 19 - Winst of verlies'),('les-20','Lesbrief les 20 - Checkpoint 4')]
src=open(H+'/mk.py',encoding='utf-8').read(); css=re.search(r'css="""(.*?)"""',src,re.S).group(1)+"h2{break-after:avoid}tr,li{break-inside:avoid}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page()
        for f,n in N:
            t=open(f'{H}/level4/{f}.md',encoding='utf-8').read(); t=re.sub(r'^\d+ \w+ 2026 · @Nico\s*$','',t,flags=re.M); t=t.replace('€ ','€\u00a0')
            html=markdown.markdown(t,extensions=['tables','sane_lists'])
            for k in (1,.98,.96,.94,.92): # zo groot mogelijk, nooit kleiner dan 10 punt; past het dan niet, dan tekst inkorten
                await pg.set_content(f"<html><head><meta charset='utf-8'><style>{css} body{{font-size:{11*k:.2f}pt}}table{{font-size:{max(9.5,10*k):.2f}pt}}</style></head><body><div class='top'><span>Van Zakgeld tot Frietbaas · lesbrief voor de begeleider</span><span>Level 4 · Je eigen kraam</span></div>{html}</body></html>")
                await pg.pdf(path=f'{OUT}/{n}.pdf',format='A4',print_background=True,margin={'top':'14mm','bottom':'12mm','left':'16mm','right':'16mm'})
                if len(re.findall(rb'/Type\s*/Page[^s]',open(f'{OUT}/{n}.pdf','rb').read()))==1: break
            else: print('NIET OP 1 KANTJE:',n)
            print(n,f'{11*k:.1f} punt')
        await b.close()
asyncio.run(main())
