import markdown, re, asyncio, glob
from playwright.async_api import async_playwright
D='/tmp/claude-tool-results/48cb7937-58ff-52d4-9fdd-f65e659b5f46/'
files=sorted(glob.glob(D+'*.md'))
names=['Lesbrief 0 - Voor alle lessen','Lesbrief les 1 - Je eerste zakgeld','Lesbrief les 2 - Contant pinnen of ruilen','Lesbrief les 3 - Heb je dit echt nodig','Lesbrief les 4 - Weet wat je koopt','Lesbrief les 5 - Checkpoint 1']
css="""@page{size:A4;margin:16mm 16mm 14mm}
body{font-family:'Nunito','Segoe UI',Arial,sans-serif;font-size:11pt;color:#14301F;line-height:1.4}
.top{display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #22B45E;padding-bottom:4px;margin-bottom:10px;font-size:9pt;color:#367A47;font-weight:700}
h1{font-size:19pt;margin:4px 0 6px;color:#14301F}h2{font-size:13pt;margin:12px 0 4px;color:#367A47;border-bottom:1px solid #D9EFC9;padding-bottom:2px}
p{margin:4px 0}ul,ol{margin:4px 0 4px 20px;padding:0}li{margin:2px 0}
table{border-collapse:collapse;width:100%;margin:6px 0;font-size:10pt}th,td{border:1px solid #A6D93B;padding:4px 6px;text-align:left;vertical-align:top}th{background:#D9EFC9}
em{color:#367A47}a{color:#14301F}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page()
        for f,n in zip(files,names):
            t=open(f,encoding='utf-8').read()
            t=re.sub(r'^Dec 21, 2026 · @Nico\s*$','',t,flags=re.M)
            t=re.sub(r'(?m)^(\s*)(\d+\.|-) ',r'\1\2 ',t)
            html=markdown.markdown(t,extensions=['tables','sane_lists'])
            doc=f"<html><head><meta charset='utf-8'><style>{css}</style></head><body><div class='top'><span>Van Zakgeld tot Frietbaas · lesbrief voor de begeleider</span><span>Level 1 · Klant met zakgeld</span></div>{html}</body></html>"
            await pg.set_content(doc); await pg.pdf(path=n+'.pdf',format='A4',print_background=True,margin={'top':'16mm','bottom':'14mm','left':'16mm','right':'16mm'})
        await b.close()
asyncio.run(main())
