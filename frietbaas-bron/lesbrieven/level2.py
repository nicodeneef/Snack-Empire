# Lesbrieven level 2: maakt pdf's van de tekst in level2/*.md (uitvoer uit het Claude Doc). Gebruik: python3 level2.py <uitvoermap>
import markdown, re, asyncio, os, sys
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1]
N=[('0-voor-alle-lessen','Lesbrief level 2 - Voor alle lessen'),('les-6','Lesbrief les 6 - Waar blijft je geld'),('les-7','Lesbrief les 7 - Sparen of kopen'),('les-8','Lesbrief les 8 - Nu kopen later betalen'),('les-9','Lesbrief les 9 - Pech gehad'),('les-10','Lesbrief les 10 - Checkpoint 2')]
src=open(H+'/mk.py',encoding='utf-8').read(); css=re.search(r'css="""(.*?)"""',src,re.S).group(1)+"h2{break-after:avoid}tr,li{break-inside:avoid}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page()
        for f,n in N:
            t=open(f'{H}/level2/{f}.md',encoding='utf-8').read(); t=re.sub(r'^\w{3} \d+, 2026 · @Nico\s*$','',t,flags=re.M); t=t.replace('€ ','€\u00a0')
            html=markdown.markdown(t,extensions=['tables','sane_lists'])
            k=.94 if f in('les-8','les-9') else .915 if f=='les-10' else 1
            await pg.set_content(f"<html><head><meta charset='utf-8'><style>{css} body{{font-size:{11*k:.2f}pt}}table{{font-size:{max(9.5,10*k):.2f}pt}}</style></head><body><div class='top'><span>Van Zakgeld tot Frietbaas · lesbrief voor de begeleider</span><span>Level 2 · Sparen voor je kraam</span></div>{html}</body></html>")
            await pg.pdf(path=f'{OUT}/{n}.pdf',format='A4',print_background=True,margin={'top':'14mm','bottom':'12mm','left':'16mm','right':'16mm'})
        await b.close()
asyncio.run(main())
