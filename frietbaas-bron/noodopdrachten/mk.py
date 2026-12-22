# Noodopdrachten level 1 (les 1 t/m 5) + antwoordblad. Gebruik: python3 mk.py <uitvoermap>
import asyncio, sys
from uitleg import K, CSS, situaties
OUT=sys.argv[1]
from playwright.async_api import async_playwright
css = """@page{size:A4;margin:14mm 16mm}
body{font-family:'Segoe UI',Arial,sans-serif;font-size:11pt;color:#14301F;line-height:1.4}
.top{display:flex;justify-content:space-between;border-bottom:3px solid #22B45E;padding-bottom:4px;margin-bottom:8px;font-size:9pt;color:#367A47;font-weight:700}
h1{font-size:18pt;margin:2px 0 4px}.sub{font-size:10pt;color:#367A47;margin-bottom:6px}
.naam{border:2px solid #14301F;border-radius:6px;padding:6px 10px;margin:6px 0 10px;font-weight:700}
.op{margin:10px 0 4px;font-weight:800}.op span{display:inline-block;background:#22B45E;color:#fff;border-radius:50%;width:22px;height:22px;text-align:center;line-height:22px;margin-right:6px;font-size:10pt}
table{border-collapse:collapse;width:100%;margin:4px 0;font-size:10.5pt}td,th{border:1px solid #A6D93B;padding:4px 6px;vertical-align:top;text-align:left}th{background:#D9EFC9}
.lijn{border-bottom:1px solid #999;height:22px}.vt td{width:70px;height:26px;text-align:center}.vt .k{width:30px;font-weight:800;border:none}
ol,ul{margin:2px 0 2px 22px;padding:0}li{margin:2px 0}.ans{color:#B5121A;font-weight:700}
.pb{page-break-before:always}table{break-inside:avoid}p{break-after:avoid}.op{break-after:avoid}""" + ".small{font-size:9.5pt;color:#367A47;margin:2px 0}" + CSS
def vt(n=4):
    return "<table class='vt' style='width:auto'><tr><td class='k'>%</td>" + "<td></td>"*n + "</tr><tr><td class='k'>€</td>" + "<td></td>"*n + "</tr></table>"
def lines(n): return "".join("<div class='lijn'></div>" for _ in range(n))
def op(i, t): return f"<div class='op'><span>{i}</span>{t}</div>"
head = lambda t, sub: f"<div class='top'><span>Van Zakgeld tot Frietbaas · noodopdracht</span><span>Level 1 · Klant met zakgeld</span></div><h1>{t}</h1><div class='sub'>{sub}</div><div class='naam'>Naam: ______________________________ &nbsp; Klas: ______</div>"
L = {}
L[1] = head("Noodopdracht les 1 · Je eerste zakgeld", "Paragraaf 1.1 · boek blz. 10–15 · alles wat je nodig hebt, staat op dit blad · rekenmachine mag") + K[1] + \
 op(1,"Welk begrip hoort bij de situatie?") + situaties(['behoeften','economie','consumeren','producent'],['Nadja wil graag een nieuwe telefoon en een winterjas.','Een slager maakt gehaktballen en verkoopt die.','Karin koopt een brood voor het ontbijt.','Het vak dat gaat over wat mensen nodig hebben en hoe ze daaraan komen.']) + \
 op(2,"Is de persoon in het vet een consument of een producent? Omcirkel.") + """<table>
<tr><td><b>Jij</b> koopt een patatje bij Cees.</td><td>consument / producent</td></tr>
<tr><td><b>Cees</b> bakt patat en verkoopt die.</td><td>consument / producent</td></tr>
<tr><td><b>De bakker</b> bakt brood voor de winkel.</td><td>consument / producent</td></tr>
<tr><td><b>Nadja</b> koopt een bioscoopkaartje.</td><td>consument / producent</td></tr>
<tr><td><b>De kapper</b> knipt je haar.</td><td>consument / producent</td></tr></table>""" + \
 op(3,"Cees heeft zijn prijzen slordig opgeschreven. Schrijf ze goed op.") + """<table><tr><th>Cees schreef</th><th>Goed opgeschreven</th></tr><tr><td>2.5 euro</td><td></td></tr><tr><td>€ 1,8</td><td></td></tr><tr><td>3 euro</td><td></td></tr><tr><td>€0,95</td><td></td></tr></table>""" + \
 op(4,"Schrijf het bedrag in woorden, zoals je het uitspreekt.") + "<p>€ 4,75 = ______________________________________ &nbsp; € 12,05 = ______________________________________</p>" + \
 op(5,"Je krijgt € 7,50 zakgeld. Je koopt een patatje van € 2,50 en een schrift van € 1,95. Hoeveel geld heb je over?") + lines(1) + \
 op(6,"Zaterdag help je de buren in de tuin en krijg je € 5,00. Hoeveel geld heb je nu?") + lines(1) + \
 op(7,"Kun je met dat geld ook naar de film (€ 9,50)? Leg uit.") + lines(1) + \
 op(8,"Je hebt € 5,00. Je wilt een patatje van € 2,50 en een stripboek van € 4,00. Leg uit waarom je moet kiezen. Gebruik het woord <i>behoeften</i>.") + lines(2) + \
 op(9,"Wat doet de overheid? Zet kruisjes.") + "<p>☐ belasting heffen &nbsp;&nbsp; ☐ patat verkopen &nbsp;&nbsp; ☐ wetten maken &nbsp;&nbsp; ☐ kinderbijslag betalen &nbsp;&nbsp; ☐ zakgeld geven</p>"
L[2] = head("Noodopdracht les 2 · Contant, pinnen of ruilen?", "Paragraaf 1.2 · boek blz. 16–21 · alles wat je nodig hebt, staat op dit blad · rekenmachine mag") + K[2] + \
 op(1,"Chartaal of giraal geld? Zet een kruisje.") + """<table><tr><th></th><th>Chartaal</th><th>Giraal</th></tr>
<tr><td>Een briefje van € 10</td><td></td><td></td></tr><tr><td>Geld op je bankrekening</td><td></td><td></td></tr><tr><td>Muntjes in je spaarpot</td><td></td><td></td></tr>
<tr><td>Betalen met je telefoon</td><td></td><td></td></tr><tr><td>Betalen met iDEAL</td><td></td><td></td></tr><tr><td>Wisselgeld van Cees</td><td></td><td></td></tr></table>""" + \
 op(2,"Directe of indirecte ruil? Omcirkel.") + """<table><tr><td>Nadja ruilt haar frikandel voor jouw cola.</td><td>direct / indirect</td></tr><tr><td>Je koopt patat bij Cees.</td><td>direct / indirect</td></tr>
<tr><td>Je ruilt een stripboek voor een spelletje.</td><td>direct / indirect</td></tr><tr><td>Je koopt een game in de winkel.</td><td>direct / indirect</td></tr></table>""" + \
 op(3,"Vroeger ruilden mensen soms met verse vis. Leg uit waarom verse vis geen goed ruilmiddel is.") + lines(2) + \
 op(4,"Je betaalt <b>contant</b>. Rond af op 5 cent. Wat betaal je?") + "<p>€ 2,87 → ______ &nbsp;&nbsp; € 3,62 → ______ &nbsp;&nbsp; € 5,98 → ______ &nbsp;&nbsp; € 1,24 → ______ &nbsp;&nbsp; € 4,16 → ______</p><p>En als je <b>pint</b>: € 2,87 → ______</p>" + \
 op(5,"Een klant koopt iets van € 6,35 en betaalt met een briefje van € 10. Hoeveel wisselgeld krijgt hij? Welke munten en briefjes geef je, met zo weinig mogelijk stuks?") + lines(2) + \
 op(6,"Een klant koopt iets van € 13,80 en betaalt met € 20. Hoeveel wisselgeld? Welke munten en briefjes?") + lines(2) + \
 op(7,"Op je rekening staat € 23,40. Je krijgt € 7,50 zakgeld. Je betaalt € 4,99 met iDEAL en € 2,87 met je pas. Wat is je nieuwe saldo?") + "<p class='small'>Nieuw saldo = oud saldo + ontvangsten − uitgaven</p>" + lines(1) + \
 op(8,"Betaalautomaat (B) of geldautomaat (G)?") + "<p>je rekent af in de supermarkt …… &nbsp; je haalt € 20,00 van je rekening …… &nbsp; je maakt van giraal geld chartaal geld ……</p>" + \
 op(9,"Iemand appt: “Ik ben van de bank, stuur je pincode.” Wat doe je, en waarom?") + lines(2)
L[3] = head("Noodopdracht les 3 · Heb je dit echt nodig?", "Paragraaf 1.3 · boek blz. 22–27 · alles wat je nodig hebt, staat op dit blad · rekenmachine mag") + K[3] + \
 op(1,"Basisbehoefte (B) of overige behoefte (O)?") + "<p>brood …… &nbsp; een spelcomputer …… &nbsp; een winterjas …… &nbsp; drinkwater …… &nbsp; een bioscoopkaartje …… &nbsp; een huis ……</p>" + \
 op(2,"Goed (G) of dienst (D)?") + "<p>een schrift …… &nbsp; knippen bij de kapper …… &nbsp; een fiets …… &nbsp; een busrit …… &nbsp; een appel …… &nbsp; bijles wiskunde ……</p>" + \
 op(3,"Gebruiksgoed (GE) of verbruiksgoed (VE)?") + "<p>een airfryer …… &nbsp; aardappelen …… &nbsp; een laptop …… &nbsp; tandpasta …… &nbsp; een fiets …… &nbsp; een plaksetje ……</p>" + \
 op(4,"Welke situaties zijn zelfvoorziening? Zet een kruisje.") + "<p>☐ Je plakt zelf je fietsband. &nbsp; ☐ Je laat je band plakken bij de fietsenmaker. &nbsp; ☐ Je bakt zelf patat. &nbsp; ☐ Je koopt patat bij Cees.</p>" + \
 op(5,"Reken uit met een verhoudingstabel. Ga eerst van 100% naar 1% (÷ 100), dan naar het percentage dat je zoekt.") + \
 "<p>a. Cees geeft 25% korting op patat van € 2,60. Hoeveel korting is dat? En wat betaal je dan?</p>" + vt(3) + lines(1) + \
 "<p>b. Hoeveel is 10% van € 45,00?</p>" + vt(3) + \
 "<p>c. Een broek kost € 35,00. Je krijgt 20% korting. Wat betaal je?</p>" + vt(3) + lines(1) + \
 "<p>d. Je spaart 50% van je zakgeld van € 7,50. Hoeveel is dat?</p>" + vt(3) + \
 op(6,"Behoeften verschillen per persoon. Waardoor komt dat hier?") + situaties(["geld","leeftijd","woonplaats","smaak"],["Een peuter wil een loopfiets. Karin wil een auto.","Milan is dol op patat. Nadja eet liever sushi.","In een bergdorp wil bijna iedereen ski’s.","Daan koopt een dure scooter. Zijn buurjongen kan alleen een fiets betalen."])
L[4] = head("Noodopdracht les 4 · Weet wat je koopt!", "Paragraaf 1.4 · boek blz. 28–33 · alles wat je nodig hebt, staat op dit blad · rekenmachine mag") + K[4] + \
 op(1,"Welk begrip hoort bij de situatie?") + situaties(['Consumentenbond','vergelijkend warenonderzoek','deugdelijk product','garantie'],['Deskundigen testen twaalf laptops van verschillende merken.','Je rugzak gaat bij normaal gebruik al vier jaar mee.','Je tv gaat na een jaar stuk. De winkel moet hem gratis repareren.','Je wordt lid van een organisatie die opkomt voor kopers.']) + \
 op(2,"Is deze informatie betrouwbaar (B) of niet betrouwbaar (N)?") + "<p>reclame op tv …… &nbsp; een test van de Consumentenbond …… &nbsp; één review met een 10 …… &nbsp; een review door de maker zelf …… &nbsp; 230 reviews van echte kopers ……</p>" + \
 op(3,"Bekijk de tabel en beantwoord de vragen.") + """<table><tr><th>Koptelefoon</th><th>Prijs</th><th>Reviews webshop</th><th>Testcijfer Consumentenbond</th></tr>
<tr><td>BeatBoom X</td><td>€ 19,99</td><td>10,0 (1 review)</td><td>5,4</td></tr><tr><td>SoundMax Pro</td><td>€ 44,99</td><td>7,2 (85 reviews)</td><td>7,0</td></tr>
<tr><td>EchoOne</td><td>€ 34,99</td><td>8,4 (230 reviews)</td><td>8,1</td></tr><tr><td>Klankie</td><td>€ 27,99</td><td>7,9 (120 reviews)</td><td>7,6</td></tr></table>
<p>a. Welke koptelefoon is de beste uit de test? ____________ &nbsp; b. Welke heeft de beste prijs-kwaliteitverhouding? ____________</p><p>c. Waarom zegt die 10,0 bij de BeatBoom X weinig?</p>""" + lines(1) + \
 op(4,"Bereken de gemiddelde prijs van de vier koptelefoons.") + "<p class='small'>Gemiddelde = totaal ÷ aantal</p>" + lines(1) + \
 op(5,"Nadja haalde voor economie een 6,5, een 7, een 8 en een 7,5. Wat is haar gemiddelde cijfer?") + lines(1) + \
 op(6,"Moet de winkel je helpen? Schrijf ja of nee, en waarom.") + "<p>a. Je koptelefoon doet het na drie weken niet meer, terwijl je hem normaal gebruikte.</p>" + lines(1) + "<p>b. Je liet je telefoon in het zwembad vallen.</p>" + lines(1) + \
 op(7,"Consumentenbond (C) of NVWA (N)?") + "<p>is van de overheid …… &nbsp; test producten van verschillende merken …… &nbsp; kan een boete geven …… &nbsp; krijgt geld van leden …… &nbsp; controleert de Warenwet ……</p>"
L[5] = head("Noodopdracht les 5 · Herhaling level 1", "Hoofdstuk 1 · boek blz. 10–33 · oefenen voor het checkpoint · je mag je eigen rekenmachine gebruiken") + \
 "<p><b>Het checkpoint kan vandaag niet in het spel.</b> Maak deze herhaling. Het checkpoint doe je later in het spel.</p>" + K[5] + \
 op(1,"Vul het juiste begrip in.") + """<ol type='a'><li>Alles wat je nodig hebt of graag wilt hebben: ____________________</li><li>Geld op je bankrekening waarmee je kunt betalen: ____________________</li>
<li>Een product ruilen voor een ander product, zonder geld: ____________________</li><li>Het bedrag dat op je bankrekening staat: ____________________</li>
<li>Zelf iets maken om in je eigen behoefte te voorzien: ____________________</li><li>Niet-tastbare producten; iemand doet iets voor jou: ____________________</li>
<li>Een organisatie die de consument steunt: ____________________</li><li>Een product dat bij normaal gebruik een redelijke tijd meegaat: ____________________</li></ol>""" + \
 op(2,"Juist of onjuist? Omcirkel.") + """<table><tr><td>Een bank kan je in een appje om je pincode vragen.</td><td>juist / onjuist</td></tr><tr><td>Drinkwater is een basisbehoefte.</td><td>juist / onjuist</td></tr>
<tr><td>Een airfryer is een verbruiksgoed.</td><td>juist / onjuist</td></tr><tr><td>Op elektronica heb je minstens twee jaar garantie.</td><td>juist / onjuist</td></tr>
<tr><td>De NVWA controleert of eten veilig is.</td><td>juist / onjuist</td></tr></table>""" + \
 op(3,"Rekenen") + """<ol type='a'><li>Je betaalt contant € 3,47. Wat betaal je na afronden? ______</li>
<li>Je saldo is € 15,20. Je krijgt € 7,50 en betaalt € 3,99. Nieuw saldo? ______</li>
<li>Hoeveel is 20% van € 34,99? Rond af op hele centen. ______</li>
<li>Bereken het gemiddelde van € 2,50, € 2,00 en € 3,10. ______</li>
<li>Een klant betaalt € 5,00 voor € 3,15. Hoeveel wisselgeld? ______</li></ol><p>Ruimte voor een verhoudingstabel (vraag c):</p>""" + vt(3) + \
 op(4,"Je betaalde bij Cees met je bankpas. Was dat chartaal of giraal geld? Leg uit.") + lines(2) + \
 op(5,"Je koptelefoon ging na drie weken kapot. Leg uit waarom de winkel iets moet doen. Gebruik <i>deugdelijk product</i> of <i>garantie</i>.") + lines(2)
A = """<div class='top'><span>Van Zakgeld tot Frietbaas · antwoorden voor de begeleider</span><span>Level 1 · Klant met zakgeld</span></div><h1>Antwoorden noodopdrachten level 1</h1>
<div class='sub'>Alleen voor begeleiders: geef dit blad niet aan leerlingen.</div><table style='margin:6px 0 10px'><tr><th style='width:110px'>Wanneer?</th><td>Alleen als het spel niet werkt: internet ligt eruit, het spel laadt niet of er zijn geen laptops.</td></tr>
<tr><th>Waar?</th><td><b>De werkbladen liggen geprint op de kamer van Nico</b>, per les een stapel. Haal ze op en deel ze uit. De pdf's staan ook in Teams-map 04.</td></tr>
<tr><th>Tijd</th><td>± 40 minuten. Wie klaar is en een telefoon of laptop heeft die werkt, kan verder met de Rekentrainer (link in Teams, kanaal Algemeen). Bespreek aan het eind een paar opdrachten klassikaal met dit blad.</td></tr>
<tr><th>Boek</th><td><b>Niet nodig.</b> De uitleg staat bovenaan elk werkblad in het kader “Dit moet je weten” (bij de herhaling staan alleen de rekenregels). Lees dat eerst samen door. Een rekenmachine mag.</td></tr>
<tr><th>Daarna</th><td>Het werkblad telt niet mee. De gemiste dag spelen de leerlingen alsnog: zet hem de volgende les samen met de nieuwe dag open.</td></tr>
<tr><th>Les 5</th><td>Maak de herhaling. Het checkpoint maken de leerlingen dan de les erna in het spel.</td></tr></table>
<h3>Les 1</h3><ol><li>behoeften · producent · consumeren · economie</li><li>consument · producent · producent · consument · producent</li><li>€ 2,50 · € 1,80 · € 3,00 (of € 3,-) · € 0,95</li>
<li>vier euro vijfenzeventig · twaalf euro vijf</li><li>€ 7,50 − € 2,50 − € 1,95 = € 3,05</li><li>€ 3,05 + € 5,00 = € 8,05</li><li>Nee, € 8,05 is minder dan € 9,50 (je komt € 1,45 tekort).</li>
<li>Samen kost het € 6,50, en je hebt maar € 5,00. Je behoeften zijn groter dan je geld, dus je moet kiezen.</li><li>Kruisjes bij: belasting heffen, wetten maken, kinderbijslag betalen.</li></ol>
<h3>Les 2</h3><ol><li>Chartaal: briefje van € 10, muntjes in je spaarpot, wisselgeld van Cees. Giraal: geld op je bankrekening, betalen met je telefoon, iDEAL.</li><li>direct · indirect · direct · indirect</li>
<li>Vis bederft snel, dus je kunt het niet goed bewaren. (Ook goed: niet iedereen wil vis hebben.)</li><li>€ 2,85 · € 3,60 · € 6,00 · € 1,25 · € 4,15 · pinnen: € 2,87</li>
<li>€ 3,65: € 2 + € 1 + 50 ct + 10 ct + 5 ct (5 stuks)</li><li>€ 6,20: € 5 (briefje) + € 1 + 20 ct (3 stuks)</li><li>€ 23,40 + € 7,50 − € 4,99 − € 2,87 = € 23,04</li>
<li>B · G · G</li><li>Niet antwoorden, nummer blokkeren, bij twijfel de bank bellen. Een bank vraagt nooit om je pincode.</li></ol>
<h3>Les 3</h3><ol><li>B · O · B · B · O · B</li><li>G · D · G · D · G · D</li><li>GE · VE · GE · VE · GE · VE</li><li>Zelf je fietsband plakken en zelf patat bakken.</li>
<li>a. 100% = € 2,60 → ÷ 100 → 1% = € 0,026 → × 25 → 25% = € 0,65 korting; je betaalt € 1,95<br>b. 1% = € 0,45 → 10% = € 4,50<br>c. 1% = € 0,35 → 20% = € 7,00 korting; je betaalt € 28,00<br>d. 1% = € 0,075 → 50% = € 3,75</li>
<li>leeftijd · smaak · woonplaats · geld</li></ol>
<h3>Les 4</h3><ol><li>vergelijkend warenonderzoek · deugdelijk product · garantie · Consumentenbond</li><li>N · B · N · N · B</li>
<li>a. EchoOne · b. Klankie (goede kwaliteit voor een lage prijs; “Beste koop”) · c. Het is maar één review; misschien schreef de verkoper hem zelf.</li>
<li>€ 19,99 + € 44,99 + € 34,99 + € 27,99 = € 127,96; ÷ 4 = € 31,99</li><li>6,5 + 7 + 8 + 7,5 = 29; ÷ 4 = 7,25</li>
<li>a. Ja: geen deugdelijk product, er is garantie, je hebt hem niet zelf kapotgemaakt. b. Nee: je hebt hem zelf kapotgemaakt, dan geldt de garantie niet.</li><li>N · C · N · C · N</li></ol>
<h3>Les 5</h3><ol><li>a. behoeften · b. giraal geld · c. directe ruil · d. saldo · e. zelfvoorziening · f. diensten · g. Consumentenbond · h. deugdelijk product</li>
<li>onjuist · juist · onjuist · juist · juist</li><li>a. € 3,45 · b. € 18,71 · c. 1% = € 0,3499 → 20% = € 6,998 ≈ € 7,00 · d. € 7,60 ÷ 3 ≈ € 2,53 · e. € 1,85</li>
<li>Giraal geld, want met je pas betaal je met het geld op je bankrekening.</li><li>Een product moet bij normaal gebruik een redelijke tijd meegaan (deugdelijk) / er is minstens 2 jaar garantie, en je hebt het niet zelf kapotgemaakt. Dus repareren, omruilen of geld terug.</li></ol>"""
names = {1:'Noodopdracht les 1 - Je eerste zakgeld',2:'Noodopdracht les 2 - Contant pinnen of ruilen',3:'Noodopdracht les 3 - Heb je dit echt nodig',4:'Noodopdracht les 4 - Weet wat je koopt',5:'Noodopdracht les 5 - Herhaling level 1'}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page()
        for k, h in list(L.items()) + [(0, A)]:
            h = h.replace('€ ', '€\u00a0').replace(' ……', '\u00a0……').replace('☐ ', '☐\u00a0').replace('(÷ 100)', '(÷\u00a0100)')
            if k: d = h.split("<div class='op'>"); h = d[0] + ''.join("<div class='blok'><div class='op'>" + x + '</div>' for x in d[1:])  # vraag en schrijflijn bij elkaar
            await pg.set_content(f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{h}</body></html>")
            n = names.get(k, 'Antwoorden noodopdrachten level 1 - alleen begeleider')
            await pg.pdf(path=f'{OUT}/{n}.pdf', format='A4', print_background=True, margin={'top':'14mm','bottom':'14mm','left':'16mm','right':'16mm'})
        await b.close()
asyncio.run(main())
