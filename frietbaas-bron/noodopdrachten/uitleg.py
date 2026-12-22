# Kader "Dit moet je weten" op de noodopdrachten: zo is het boek niet nodig.
# Voorbeelden zijn bewust andere dan de opdrachten.
CSS = """.weet{border:2px solid #14301F;border-radius:8px;padding:6px 10px;margin:0 0 8px;background:#F6FBF0;font-size:10pt;line-height:1.36}
.weet h2{font-size:12.5pt;margin:0 0 3px}.weet .g{columns:2;column-gap:18px}.weet p{margin:0 0 3.5px;break-inside:avoid;break-after:auto}
.weet .r{border-top:1.5px solid #A6D93B;margin-top:4px;padding-top:4px}.weet .r p{margin:0 0 3px}
.kiesuit{margin:2px 0 4px;font-size:10.5pt}.blok{break-inside:avoid}h3{break-after:avoid}.blok>p:last-child{break-after:auto}.lijn{height:28px}"""
def kader(begr, regels, kop='Dit moet je weten'):
    b = "<div class='g'>" + "".join(f"<p><b>{w}{'' if w[-1]=='?' else ':'}</b> {d}</p>" for w, d in begr) + "</div>" if begr else ""
    r = "<div class='r'>" + "".join(f"<p><b>{w}{'' if w[-1]=='?' else ':'}</b> {d}</p>" for w, d in regels) + "</div>" if regels else ""
    return f"<div class='weet'><h2>{kop}</h2>{b}{r if begr else r.replace(chr(39)+'r'+chr(39), chr(39)+chr(39))}</div>"
def situaties(woorden, zinnen):
    return f"<p class='kiesuit'>Kies uit: <b>{' · '.join(woorden)}</b></p><table>" + "".join(f"<tr><td>{z}</td><td style='width:185px'></td></tr>" for z in zinnen) + "</table>"
PROC = "zet het hele bedrag op 100%. Ga eerst naar 1% (÷ 100) en dan naar het percentage dat je zoekt."
K = {
1: kader([
 ('Behoeften','alles wat je nodig hebt of graag wilt hebben.'),
 ('Economie','gaat over de behoeften die mensen hebben en hoe zij die kunnen vervullen.'),
 ('Consumeren','goederen of diensten kopen voor je eigen behoeften. Wie dat doet, is een consument.'),
 ('Producent','winkel, webshop of bedrijf dat iets maakt of voor je doet.'),
 ('Kiezen','je hebt niet genoeg geld en tijd voor al je behoeften. Daarom moet je kiezen.'),
 ('Overheid','maakt wetten en regels, heft belasting en betaalt bijvoorbeeld kinderbijslag.')],
 [('Geld opschrijven','eerst het euroteken, dan het bedrag, met een komma en altijd twee cijfers erachter. Voorbeeld: € 6,40.'),
  ('Geld uitspreken','€ 6,40 = zes euro veertig.')]),
2: kader([
 ('Chartaal geld','munten en bankbiljetten.'),
 ('Giraal geld','geld op je bankrekening waarmee je kunt betalen, bijvoorbeeld met je pas.'),
 ('Directe ruil','product ruilen voor een ander product, zonder geld.'),
 ('Indirecte ruil','ruilen met geld. Je koopt dus iets.'),
 ('Goed ruilmiddel','1. iedereen wil het graag hebben, 2. je kunt het goed bewaren, 3. je kunt het in stukjes verdelen.'),
 ('Betaalautomaat','hiermee betaal je in de winkel met je pas.'),
 ('Geldautomaat','hier haal je contant geld van je rekening.'),
 ('Saldo','het bedrag dat op je bankrekening staat.'),
 ('Veilig bankieren','geef je pincode nooit aan iemand. Ook de bank vraagt er nooit om.')],
 [('Afronden (alleen contant)','eindigt het bedrag op 1 of 2, dan omlaag naar 0. Op 3, 4, 6 of 7, dan naar 5. Op 8 of 9, dan omhoog naar 0. Voorbeeld: € 1,83 wordt € 1,85.'),
  ('Wisselgeld','betaald − prijs. Voorbeeld: € 5,00 − € 3,20 = € 1,80.'),
  ('Nieuw saldo','oud saldo + ontvangsten − uitgaven. Voorbeeld: € 115,00 + € 20,00 − € 40,00 = € 95,00.')]),
3: kader([
 ('Basisbehoeften','wat je echt nodig hebt om te leven: eten, drinken, kleding en woonruimte.'),
 ('Overige behoeften','wat je niet echt nodig hebt, maar wel graag wilt.'),
 ('Goederen','producten die je kunt aanraken, zoals een tafel.'),
 ('Diensten','iemand doet iets voor jou, zoals de tandarts.'),
 ('Gebruiksgoed','gebruik je lang en vaak, zoals een schooltas.'),
 ('Verbruiksgoed','is snel op, zoals een broodje.'),
 ('Zelfvoorziening','zelf iets maken of doen voor je eigen behoeften.'),
 ('Behoeften verschillen','door geld, leeftijd, gender, woonplaats en smaak.')],
 [('Procenten', PROC + ' Voorbeeld: 20% van € 15,00. 100% = € 15,00 → 1% = € 0,15 → 20% = 20 × € 0,15 = € 3,00.'),
  ('Korting','prijs − korting = wat je betaalt. € 15,00 − € 3,00 = € 12,00.')]),
4: kader([
 ('Consumentenbond','organisatie die de consument steunt. Test producten en krijgt geld van leden, niet van bedrijven.'),
 ('Vergelijkend warenonderzoek','test waarin producten van verschillende merken met elkaar worden vergeleken.'),
 ('NVWA','hoort bij de overheid. Controleert of producten veilig zijn (Warenwet) en kan een boete geven.'),
 ('Deugdelijk product','gaat bij normaal gebruik een redelijke tijd mee. Is dat niet zo, dan moet de winkel helpen.'),
 ('Garantie','de zekerheid dat een product in orde is. Op elektronica minstens twee jaar. Maak je het zelf kapot, dan geldt de garantie niet.'),
 ('Betrouwbare informatie','reclame wil iets verkopen. Eén review zegt weinig. Veel reviews van echte kopers helpen wel. Een onafhankelijke test is het best.'),
 ('Prijs-kwaliteit','hoeveel kwaliteit je krijgt voor je geld. Duur is niet altijd beter.')],
 [('Gemiddelde','totaal ÷ aantal. Voorbeeld: vier paar sokken kosten samen € 9,76. € 9,76 ÷ 4 = € 2,44 per paar.')]),
5: kader([], [
 ('Afronden (contant)','op 1 of 2 omlaag naar 0. Op 3, 4, 6 of 7 naar 5. Op 8 of 9 omhoog naar 0.'),
 ('Nieuw saldo','oud saldo + ontvangsten − uitgaven.'),
 ('Procenten', PROC),
 ('Gemiddelde','totaal ÷ aantal.'),
 ('Wisselgeld','betaald − prijs.')], 'Rekenregels van level 1'),
6: kader([
 ('Loon','geld dat je krijgt voor werk bij een baas.'),
 ('Winst','wat een ondernemer overhoudt.'),
 ('Uitkering','geld van de overheid, bijvoorbeeld als je werkloos bent. Kinderbijslag hoort er ook bij.'),
 ('Budget','het bedrag dat je kunt uitgeven.'),
 ('Begroting','overzicht van je verwachte inkomsten en uitgaven.'),
 ('Vaste lasten','betaal je met een vaste regelmaat, zoals een abonnement. Je hebt er een contract of afspraak voor.'),
 ('Huishoudelijke uitgaven','dagelijkse uitgaven, zoals boodschappen en verzorging.'),
 ('Incidentele uitgaven','meestal grote uitgaven die je af en toe doet, zoals een nieuwe fiets.'),
 ('Overschot','je houdt geld over.'),
 ('Tekort','je geeft meer uit dan er binnenkomt.')],
 [('Van week naar maand','ga altijd eerst naar een jaar. Een jaar heeft 52 weken en 12 maanden. Voorbeeld: € 3,00 per week. € 3,00 × 52 = € 156,00 per jaar. € 156,00 ÷ 12 = € 13,00 per maand.')]),
7: kader([
 ('Ruilmiddel','je gebruikt geld om iets te kopen.'),
 ('Rekenmiddel','je gebruikt geld om prijzen te vergelijken.'),
 ('Spaarmiddel','je bewaart geld voor later.'),
 ('Sparen','een deel van je geld nu niet uitgeven, maar bewaren.'),
 ('Redenen om te sparen','voor een doel (je wilt iets kopen), voor de rente, of uit voorzorg (voor onverwachte kosten).'),
 ('Rente bij sparen','vergoeding van de bank voor jouw spaargeld, in procenten per jaar. De bank mag jouw geld gebruiken, bijvoorbeeld om het uit te lenen.')],
 [('Rente uitrekenen','je spaargeld is 100%. Ga eerst naar 1% (÷ 100) en dan naar het rentepercentage. Voorbeeld: € 40,00 spaargeld, 5% rente. 100% = € 40,00 → 1% = € 0,40 → 5% = 5 × € 0,40 = € 2,00 rente na een jaar.')]),
8: kader([
 ('Lenen','geld gebruiken dat van een ander is. Je moet het terugbetalen.'),
 ('Waarom lenen mensen?','ze willen niet wachten tot ze genoeg gespaard hebben, of ze hebben onverwacht en dringend geld nodig.'),
 ('Aflossing','terugbetaling van geld dat je geleend hebt.'),
 ('Rente bij lenen','vergoeding die je aan de bank betaalt, zolang je haar geld gebruikt.'),
 ('Maandtermijn','vast bedrag per maand: aflossing + rente.'),
 ('Schuld','wat je nog moet terugbetalen.'),
 ('Kopen op afbetaling','je krijgt iets meteen en betaalt later. Het is een soort lening. Betaal je te laat, dan komen er kosten bij. Het mag pas vanaf 18 jaar.')],
 [('Kosten van een lening','alles wat je terugbetaalt − wat je geleend hebt. Voorbeeld: je leent € 60,00 en betaalt 7 termijnen van € 10,00. 7 × € 10,00 = € 70,00 terug. € 70,00 − € 60,00 = € 10,00 kosten.')]),
9: kader([
 ('Risico','de kans dat je schade hebt.'),
 ('Verzekeraar','bedrijf waar je een verzekering afsluit. Het betaalt als jij schade hebt.'),
 ('Verzekerde','degene die een verzekering afsluit. De klant dus.'),
 ('Premie','bedrag dat je betaalt voor een verzekering.'),
 ('Polis','bewijs dat je een verzekering hebt.'),
 ('Polisvoorwaarden','hierin staat waar je wel of geen recht op hebt.'),
 ('Eigen risico','deel van de schade dat je zelf betaalt. Met eigen risico is je premie lager.'),
 ('Verplichte verzekering','de zorgverzekering, en de WA-verzekering voor een brommer, scooter of auto. WA betaalt schade die jij bij een ander maakt.'),
 ('Vrijwillige verzekering','alle andere. Die mag je zelf kiezen.'),
 ('Wanneer verzekeren?','vooral als je de schade zelf niet kunt betalen.')],
 [('Wat betaalt de verzekeraar?','schade − eigen risico. Voorbeeld: € 80,00 schade en € 10,00 eigen risico. De verzekeraar betaalt € 70,00. Is de schade lager dan het eigen risico, dan betaal je alles zelf.')]),
10: kader([], [
 ('Van week naar maand','× 52 en dan ÷ 12. Je gaat dus eerst naar een jaar.'),
 ('Over of tekort','inkomsten − uitgaven.'),
 ('Rente','je spaargeld is 100%. Ga eerst naar 1% (÷ 100) en dan naar het rentepercentage.'),
 ('Kosten van een lening','alles wat je terugbetaalt − wat je geleend hebt.'),
 ('Verzekeraar betaalt','schade − eigen risico.')], 'Rekenregels van level 2'),
}
