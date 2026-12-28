import os, sys, json, datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _sec import SEC,NLC,cslug
OUT='/home/claude/site/arenafacility'
os.makedirs(OUT+'/diensten',exist_ok=True)
DOMAIN='https://arenafacility.nl'
EMAIL='info@arenafacility.nl'
FORM_EMAIL='arena.afspraken@gmail.com'
S=[
("kantoorschoonmaak","Kantoorschoonmaak","Dagelijkse of wekelijkse schoonmaak van kantoren in de provincie Antwerpen. Een vaste partner die wij vooraf controleren, volgens een vast takenpakket, vaste prijs per mail.",
 ["Bureaus, vloeren en vergaderzalen","Sanitair en keukens","Voor of na de kantooruren","Vaste partner en één aanspreekpunt"],"kantoren, KMO's en coworkings"),
("praktijken","Schoonmaak van praktijken","Hygiënische schoonmaak voor tandartsen, huisartsen en kinesisten, buiten de consultatie-uren.",
 ["Wachtzalen en behandelruimtes","Sanitair met extra aandacht voor hygiëne","Buiten de consultatie-uren","Vaste planning"],"tandartsen, huisartsen, kinesisten"),
("winkels-horeca","Schoonmaak van winkels en horeca","Een verzorgde zaak voor uw klanten: schoonmaak vroeg in de ochtend of na sluitingstijd.",
 ["Vloeren, vitrines en toonbanken","Keukens en sanitair","Vroeg of na sluitingstijd","Eenmalig of op vaste dagen"],"winkels, showrooms, restaurants"),
("glazenwassen","Glazenwassen en gevelreiniging","Ramen binnen en buiten, gevels en luifels, eenmalig of op een vast schema.",
 ["Ramen binnen en buiten","Gevels en luifels","Vaste rondes of eenmalig","Ook op hoogte"],"kantoren, winkels, VME's"),
("opleveringsschoonmaak","Bouw- en opleveringsschoonmaak","Na een verbouwing, nieuwbouw of verhuis: stof, verf- en cementresten weg, klaar om in te trekken.",
 ["Stof en bouwresten verwijderen","Ramen, kozijnen en vloeren","Sanitair en keukens","Klaar voor oplevering"],"aannemers, projectontwikkelaars, eigenaars"),
("zonnepanelen-reinigen","Zonnepanelen reinigen","Schone panelen leveren meer op. We reinigen zonnepanelen op bedrijfsdaken veilig en zonder agressieve middelen.",
 ["Reiniging met zacht water","Geschikt voor grote bedrijfsdaken","Jaarlijks of eenmalig","Visuele controle van de panelen"],"bedrijfsdaken, loodsen, VME's"),
("groenonderhoud","Groenonderhoud voor bedrijven","Gras, hagen, onkruid en bladeren rond uw gebouw, op een vast jaarschema.",
 ["Gras maaien en kanten","Hagen snoeien","Onkruid en bladeren","Jaarcontract mogelijk"],"bedrijfsterreinen, VME's, kantoren"),
("klein-onderhoud","Klein onderhoud","Lampen vervangen, kleine herstellingen en montage door een gecontroleerd vakbedrijf.",
 ["Kleine herstellingen","Kleine technische taken","Montage van meubilair","Op afroep of vast"],"kantoren, winkels, praktijken"),
("verhuis-ontruiming","Verhuis- en ontruimingshulp","Uw kantoor verhuizen of een ruimte leegmaken, inclusief afvoer en eindschoonmaak.",
 ["Kantoorverhuis","Ontruiming en afvoer","Eindschoonmaak","Eén planning, één prijs"],"bedrijven, vastgoedbeheerders"),
]
S=[x for x in S if x[0]!='verhuis-ontruiming']
ICON={
"kantoorschoonmaak":'<path d="M6 30V12l12-6 12 6v18M12 30v-8h12v8" />',
"praktijken":'<path d="M18 8v20M8 18h20" /><circle cx="18" cy="18" r="13"/>',
"winkels-horeca":'<path d="M6 14h24l-2-7H8zM8 14v16h20V14M14 30v-8h8v8"/>',
"glazenwassen":'<rect x="7" y="6" width="22" height="24" rx="2"/><path d="M18 6v24M7 18h22M11 10l5 5"/>',
"opleveringsschoonmaak":'<path d="M8 28h20M12 28V16l6-6 6 6v12M15 22h6"/><path d="M26 8l3-3M28 11h3"/>',
"zonnepanelen-reinigen":'<circle cx="26" cy="9" r="3"/><path d="M5 28l5-12h20l-5 12zM12 16l-3 12M17 16l-2 12M23 16l-2 12M7.5 22h20"/>',
"groenonderhoud":'<path d="M18 30V16M18 16c0-6 5-9 10-9 0 6-4 9-10 9zM18 20c0-5-4-8-9-8 0 5 4 8 9 8z"/>',
"klein-onderhoud":'<path d="M22 6a6 6 0 0 0-6 8L7 23l4 4 9-9a6 6 0 0 0 8-6l-4 3-3-1-1-3z"/>',
"verhuis-ontruiming":'<rect x="5" y="12" width="17" height="13"/><path d="M22 16h6l3 4v5h-9M9 28a2 2 0 1 0 0-.1M25 28a2 2 0 1 0 0-.1"/>',
}
def ico(s): return f'<svg aria-hidden="true" width="40" height="40" viewBox="0 0 36 36" fill="none" stroke="#0a5fa8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="background:#d9ecfb;border-radius:10px;padding:5px">{ICON[s]}</svg>'
CSS='''*{box-sizing:border-box}body{margin:0;font-family:'Hanken Grotesk',system-ui,sans-serif;background:#0a2540;color:#fff;line-height:1.6}
a{color:#8fd3ff}a:hover{color:#fff}.w{max-width:1200px;margin:0 auto;padding:0 24px}
header .w{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between;padding-top:20px;padding-bottom:20px}
.logo{display:flex;gap:10px;align-items:center;color:#fff;text-decoration:none;font-weight:800;font-size:22px}
nav{display:flex;flex-wrap:wrap;gap:22px;align-items:center}nav a{color:#fff;text-decoration:none;padding:10px 0}
.btn{display:inline-block;background:#ff5c8a;color:#fff!important;text-decoration:none;padding:14px 26px;border-radius:999px;font-weight:600;border:0;font:inherit;font-weight:600;cursor:pointer}
.btn2{display:inline-block;border:2px solid #8fd3ff;color:#fff;text-decoration:none;padding:12px 24px;border-radius:999px;font-weight:600}
.hero{padding:72px 0 88px}.hero h1{font-size:clamp(36px,6vw,60px);font-weight:300;line-height:1.08;margin:0 0 20px;max-width:820px}
.kick{color:#8fd3ff;font-weight:600;margin:0 0 14px}.lead{font-size:19px;color:#d6e6f5;max-width:640px}
.light{background:#fff;color:#0a2540}.light p{color:#33506b}section{padding:80px 0}h2{font-size:clamp(30px,4vw,44px);font-weight:300;line-height:1.1;margin:0 0 16px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:22px;margin-top:36px}
.card{background:#eef6fd;border-radius:16px;padding:26px;color:#0a2540;text-decoration:none;display:flex;flex-direction:column;gap:8px}
.card h3{margin:0;font-size:21px;overflow-wrap:anywhere;hyphens:auto}.card p{margin:0;font-size:16px}.card span{margin-top:auto;font-weight:600;color:#0a5fa8}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:22px;margin-top:32px}
.steps div{border-top:3px solid #8fd3ff;padding-top:18px}.steps b{font-size:38px;color:#8fd3ff;display:block}
ul.chk{padding-left:20px;font-size:17px}
form{background:#fff;color:#0a2540;border-radius:20px;padding:30px;display:flex;flex-direction:column;gap:14px}
label{display:flex;flex-direction:column;gap:6px;font-weight:600;font-size:15px}.frow{display:grid;grid-template-columns:1fr 1fr;gap:14px}.frow select{width:100%;min-width:0}@media (max-width:420px){.frow{grid-template-columns:1fr}}
input,select,textarea{font:inherit;font-weight:400;font-size:16px;padding:12px;border:1px solid #9fb4c8;border-radius:10px;min-height:44px;background:#fff;color:#0a2540}
.two{display:flex;flex-wrap:wrap;gap:44px}.two>*{flex:1 1 380px;min-width:0}
footer{border-top:1px solid #1d4672;padding:30px 0;color:#a9c3dd;font-size:15px}footer .w{display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between}
.crumb{font-size:15px;color:#a9c3dd}
.card{transition:transform .15s,box-shadow .15s}a.card:hover{transform:translateY(-3px);box-shadow:0 10px 24px rgba(10,37,64,.12)}
.lang{margin-left:auto}.lang select{background:#0f3258;color:#fff;border:1px solid #8fd3ff;border-radius:8px;padding:8px 10px;font:inherit;font-size:14px;cursor:pointer}.sr{position:absolute;left:-9999px}.g4{grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}@media (min-width:1100px){.g4{grid-template-columns:repeat(4,1fr)}}.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:18px;padding-top:26px;padding-bottom:26px}.stats b{display:block;font-size:24px;color:#fff;font-weight:700}.stats span{color:#b9d3ea;font-size:15px}.sec .secic{width:64px;height:64px;border-radius:16px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 14px rgba(10,37,64,.08)}.big{background:linear-gradient(135deg,#0a2540 0%,#123d6b 100%)}.big h2{color:#fff}.big-l li{font-size:18px;color:#e6f1fb;margin:10px 0}.stick{display:none}@media (max-width:700px){nav{display:none}.stick{display:block;position:fixed;left:12px;right:12px;bottom:12px;z-index:9;text-align:center;box-shadow:0 8px 20px rgba(0,0,0,.25)}body{padding-bottom:76px}}
.fgrid{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:32px}.fgrid h4{color:#fff;margin:0 0 10px;font-size:16px}.fgrid ul{list-style:none;padding:0;margin:0 0 18px}.fgrid li{margin:6px 0}.fgrid a{color:#a9c3dd;text-decoration:none}.fgrid a:hover{color:#fff}.fgrid .logo{color:#fff;margin-bottom:10px}.fbot{display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;border-top:1px solid #1d4672;margin-top:20px;padding-top:18px;font-size:14px}footer .w.fgrid{display:grid}@media (max-width:900px){.fgrid{grid-template-columns:1fr 1fr}}@media (max-width:560px){.fgrid{grid-template-columns:1fr}}
.pills{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}.pills a{background:#0f3258;border:1px solid #2a5a8a;color:#fff;text-decoration:none;padding:8px 14px;border-radius:999px;font-size:15px}.pills a:hover{border-color:#8fd3ff}.light .pills a{background:#eef6fd;border-color:#cfe3f5;color:#0a2540}
.ex{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:24px}.ex div{background:#0f3157;border:1px solid #1d4672;border-radius:14px;padding:20px;color:#e6f1fb}.ex b{display:block;color:#8fd3ff;font-size:14px;margin-bottom:6px}
.g3{grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}@media (min-width:1000px){.g3{grid-template-columns:repeat(3,1fr)}}
.trust{display:flex;flex-wrap:wrap;gap:10px 22px;margin:22px 0 0;padding:0;list-style:none;color:#d6e6f5;font-size:15px}.trust li::before{content:"✓ ";color:#8fd3ff;font-weight:800}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid #8fd3ff;outline-offset:3px}form :focus-visible{outline-color:#0a5fa8}
.after{margin-top:28px;padding:22px 24px;border:1px solid #1d4672;border-radius:16px;background:#0f3157;max-width:520px}.after h3{margin:0 0 6px;font-size:20px}
.after ol{list-style:none;padding:0;margin:0;counter-reset:a}.after li{counter-increment:a;position:relative;padding-left:44px;margin:14px 0 0;color:#d6e6f5;font-size:16px}
.after li::before{content:counter(a);position:absolute;left:0;top:0;width:30px;height:30px;border-radius:50%;background:#8fd3ff;color:#0a2540;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:15px}.after b{color:#fff}'''
open(OUT+'/style.css','w').write(CSS)
LOGO='<svg aria-hidden="true" width="34" height="34" viewBox="0 0 36 36"><rect x="2" y="2" width="32" height="32" rx="8" fill="none" stroke="#8fd3ff" stroke-width="3"/><path d="M10 25 L18 10 L26 25 M13 20 H23" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def foot(root):
    sec=''.join(f'<li><a href="{root}sectoren/{s}.html">{t}</a></li>' for s,t,*_ in SEC)
    dien=''.join(f'<li><a href="{root}diensten/{s}.html">{t}</a></li>' for s,t,*_ in S[:6])
    reg=''.join(f'<li><a href="{root}regio/{cslug(c)}.html">{c}</a></li>' for c in ["Antwerpen","Mechelen","Lier","Breda","Rotterdam","Tilburg"])
    return f'''<footer><div class="w fgrid"><div><a class="logo" translate="no" href="{root}index.html">{LOGO}Arena Facility</a><p>Projecten in alle sectoren voor bedrijven en overheden in België en Nederland. Eén aanspreekpunt, vaste prijs, één factuur.</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div><div><h4>Sectoren</h4><ul>{sec}</ul></div><div><h4>Diensten</h4><ul>{dien}</ul></div><div><h4>Regio</h4><ul>{reg}</ul><h4>Info</h4><ul><li><a href="{root}branches/index.html">Branches</a></li><li><a href="{root}kwaliteit.html">Kwaliteit &amp; MVO</a></li><li><a href="{root}partner-worden.html">Partner worden</a></li><li><a href="{root}meldpunt.html">Meldpunt klanten</a></li><li><a href="{root}kennisbank/index.html">Kennisbank</a></li><li><a href="{root}tools/index.html">Gratis hulpmiddelen</a></li><li><a href="{root}index.html#offerte">Stuur uw project</a></li><li><a href="{root}privacy.html">Privacy</a></li></ul></div></div><div class="w fbot"><span>Arena Facility (in oprichting)</span><span>© {datetime.date.today().year} Arena Facility</span></div></footer>'''
def page(path,title,desc,body,root=''):
    canon=DOMAIN+'/'+path.replace('index.html','')
    ld=json.dumps({"@context":"https://schema.org","@type":"ProfessionalService","name":"Arena Facility","description":"Arena Facility neemt projecten aan voor bedrijven en overheden in België en Nederland: industrie, energie en zonnepanelen, techniek, schoonmaak, groen, events en IT. Vaste prijs, één aanspreekpunt, één factuur.","email":EMAIL,"url":DOMAIN,"logo":DOMAIN+"/favicon.svg","image":DOMAIN+"/og.png","areaServed":[{"@type":"Country","name":"België"},{"@type":"Country","name":"Nederland"}],"knowsAbout":["Industriële reiniging","Zonnepanelen reinigen","Laadpalen","Technisch onderhoud","Kantoorschoonmaak","Glazenwassen","Groenonderhoud","Events","Websites en digitalisering"],"address":{"@type":"PostalAddress","addressLocality":"Antwerpen","addressCountry":"BE"}},ensure_ascii=False)
    h=f'''<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="nl_BE"><meta property="og:site_name" content="Arena Facility"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0a2540">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@300;400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}style.css"><link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<script type="application/ld+json">{ld}</script></head><body>
<header><div class="w"><a class="logo" translate="no" href="{root}index.html">{LOGO}Arena Facility</a>
<div class="lang"><label for="lang" class="sr">Taal</label><select id="lang" aria-label="Taal / Language" onchange="setLang(this.value)"><option value="nl">🇳🇱 Nederlands</option><option value="fr">🇫🇷 Français</option><option value="en">🇬🇧 English</option><option value="de">🇩🇪 Deutsch</option><option value="it">🇮🇹 Italiano</option><option value="es">🇪🇸 Español</option><option value="pt">🇵🇹 Português</option><option value="pl">🇵🇱 Polski</option><option value="ro">🇷🇴 Română</option><option value="tr">🇹🇷 Türkçe</option><option value="ar">🇸🇦 العربية</option><option value="uk">🇺🇦 Українська</option></select></div>
<script src="{root}lang.js" defer></script>
<nav><a href="{root}sectoren/index.html">Sectoren</a><a href="{root}branches/index.html">Branches</a><a href="{root}index.html#diensten">Diensten</a><a href="{root}partner-worden.html">Partner worden</a><a class="btn" href="{root}index.html#offerte">Stuur uw project</a></nav></div></header>
<main>{body}</main>
<a class="btn stick" href="{root}index.html#offerte">Stuur uw project</a>{foot(root)}
</body></html>'''
    open(os.path.join(OUT,path),'w').write(h)
def form(root, pre=''):
    opts=''.join(f'<option{" selected" if x==pre else ""}>{x}</option>' for x in [t for _,t,*_ in SEC])+''.join(f'<option{" selected" if t==pre else ""}>{t}</option>' for _,t,*_ in S)+'<option>Iets anders</option>'
    return f'''<form action="https://formsubmit.co/{FORM_EMAIL}" method="POST">
<input type="hidden" name="_subject" value="Nieuwe offerte-aanvraag via arenafacility.nl"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="{DOMAIN}/bedankt.html"><input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<label>Bedrijfsnaam<input name="bedrijf" required autocomplete="organization"></label>
<label>Uw naam<input name="naam" required autocomplete="name"></label>
<label>E-mailadres<input type="email" name="email" required autocomplete="email"></label>
<label>Gemeente<input name="gemeente" required autocomplete="address-level2"></label>
<label>Sector / dienst<select name="dienst">{opts}</select></label>
<div class="frow"><label>Soort opdracht<select name="soort"><option>Eenmalig project</option><option>Terugkerend / vast contract</option><option>Dringende opdracht</option><option>Aanbesteding / prijsvraag</option></select></label>
<label>Gewenste start<select name="start"><option>Zo snel mogelijk</option><option>Binnen 1 maand</option><option>Binnen 1 à 3 maanden</option><option>Later dan 3 maanden</option><option>Nog niet bepaald</option></select></label></div>
<label>Geschatte omvang<select name="omvang"><option>Nog niet bekend</option><option>Tot €5.000</option><option>€5.000 – €25.000</option><option>€25.000 – €100.000</option><option>Meer dan €100.000</option><option>Vast maandcontract</option></select></label>
<label>Beschrijf uw project<textarea name="bericht" rows="5" placeholder="Wat moet er gebeuren, hoeveel (m², stuks, locaties) en waar? Eventuele deadline of voorwaarden (VCA, werken buiten de openingsuren)?"></textarea></label>
<button class="btn" type="submit">Verstuur aanvraag</button>
<p style="margin:0;font-size:14px;color:#33506b">We antwoorden binnen één werkdag per mail. Uw gegevens gebruiken we alleen om uw aanvraag te beantwoorden.</p></form>'''
cards=''.join(f'<a class="card" href="diensten/{s}.html">{ico(s)}<h3>{t}</h3><p>{d}</p><span>Meer over {t.lower()} →</span></a>' for s,t,d,*_ in S)
steps='''<div class="steps"><div><b>1</b><h3>Aanvraag online</h3><p>U beschrijft wat u nodig hebt: ruimtes, m², frequentie, eventueel enkele foto's. Alles per mail, zonder afspraak ter plaatse.</p></div><div><b>2</b><h3>Vaste prijs per mail</h3><p>Binnen één werkdag antwoord per mail, met de vragen die wij nog hebben. De vaste prijs volgt zodra het vakbedrijf die bevestigt. Zonder verborgen kosten en zonder lang contract.</p></div><div><b>3</b><h3>Uitvoering</h3><p>Na uw akkoord voert een zelfstandig vakbedrijf dat wij vooraf controleren uw opdracht uit volgens een vast takenpakket. Valt die uit, dan zoeken wij een andere goedgekeurde partner en laten wij u binnen één werkdag weten hoe het verder gaat. Het werk wordt uitgevoerd door zelfstandige, verzekerde vakbedrijven in onderaanneming, onder hun eigen leiding.</p></div><div><b>4</b><h3>Eén factuur</h3><p>U ontvangt één factuur van Arena Facility en hebt één aanspreekpunt per mail.</p></div></div>'''
def secico(path): return f'<div class="secic"><svg viewBox="0 0 48 48" width="40" height="40" fill="none" stroke="#0a5fa8" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg></div>'
secgrid=''.join(f'<a class="card sec" href="sectoren/{s}.html">{secico(ic)}<h3>{t}</h3><p>{d}</p><span>Meer info →</span></a>' for s,t,d,*_,ic in SEC)
secpills=''.join(f'<a href="../sectoren/{s2}.html">{t2}</a>' for s2,t2,*_ in SEC)
regio='''<section id="regio" style="background:#0f3157"><div class="w"><h2>Actief in België en Nederland</h2><p class="lead">Vanuit Antwerpen: de provincie Antwerpen, Mechelen en de rest van Vlaanderen en Brussel, en in Nederland West-Brabant, Zeeland en de regio Rotterdam.</p><p style="margin:26px 0 0;font-weight:600">België</p><div class="pills">'''+''.join(f'<a href="regio/{cslug(c)}.html">{c}</a>' for c in ['Antwerpen','Mechelen','Lier','Mortsel','Kontich','Edegem','Wilrijk','Berchem','Deurne','Hoboken','Merksem','Ekeren','Brasschaat','Schoten','Kapellen','Duffel','Boom','Willebroek'])+'''</div><p style="margin:22px 0 0;font-weight:600">Nederland</p><div class="pills">'''+''.join(f'<a href="regio/{cslug(c)}.html">{c}</a>' for c in NLC)+'''</div></div></section>'''
idx=f'''<section class="hero"><div class="w two" style="align-items:center"><div><p class="kick">Projecten voor bedrijven en overheden &middot; België en Nederland</p>
<h1>Uw project, volledig geregeld.</h1>
<p class="lead">Van technisch onderhoud en keuringen tot schoonmaak, energie en winterdienst: Arena Facility neemt uw opdracht volledig uit handen. Een vooraf gecontroleerd en verzekerd vakbedrijf voert het werk uit; wij bewaken planning en kwaliteit en blijven verantwoordelijk voor het resultaat. Eén aanspreekpunt, een vaste prijs, één factuur.</p>
<p style="display:flex;flex-wrap:wrap;gap:14px;margin-top:30px"><a class="btn" href="#offerte">Stuur uw project</a><a class="btn2" href="sectoren/index.html">Bekijk de sectoren</a></p><ul class="trust"><li>Antwoord binnen één werkdag</li><li>Vaste prijs vooraf</li><li>Partners die wij vooraf controleren op ondernemingsnummer, verzekering en attesten</li></ul></div><div><svg role="img" aria-label="Arena Facility verbindt uw project met de juiste specialisten" viewBox="0 0 480 400" style="width:100%;max-width:470px;height:auto;display:block">
<defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#8fd3ff" stop-opacity=".35"/><stop offset="1" stop-color="#8fd3ff" stop-opacity="0"/></radialGradient></defs>
<circle cx="240" cy="200" r="190" fill="url(#g)"/>
<g stroke="#8fd3ff" stroke-width="2" stroke-dasharray="6 6" opacity=".7"><line x1="240" y1="200" x2="90" y2="80"/><line x1="240" y1="200" x2="390" y2="80"/><line x1="240" y1="200" x2="70" y2="230"/><line x1="240" y1="200" x2="410" y2="230"/><line x1="240" y1="200" x2="150" y2="350"/><line x1="240" y1="200" x2="330" y2="350"/></g>
<g font-family="Inter,system-ui,sans-serif" font-size="13" font-weight="600" fill="#0a2540" text-anchor="middle">
<g><rect x="40" y="56" width="100" height="44" rx="22" fill="#fff"/><text x="90" y="83">Industrie</text></g>
<g><rect x="340" y="56" width="100" height="44" rx="22" fill="#fff"/><text x="390" y="83">Energie</text></g>
<g><rect x="16" y="208" width="108" height="44" rx="22" fill="#fff"/><text x="70" y="235">Techniek</text></g>
<g><rect x="356" y="208" width="108" height="44" rx="22" fill="#fff"/><text x="410" y="235">Schoonmaak</text></g>
<g><rect x="100" y="328" width="100" height="44" rx="22" fill="#fff"/><text x="150" y="355">Groen</text></g>
<g><rect x="280" y="328" width="100" height="44" rx="22" fill="#fff"/><text x="330" y="355">IT &amp; digitaal</text></g></g>
<circle cx="240" cy="200" r="62" fill="#ff5c8a"/><text x="240" y="194" font-family="Inter,system-ui,sans-serif" font-size="17" font-weight="700" fill="#fff" text-anchor="middle" translate="no">Arena</text><text x="240" y="216" font-family="Inter,system-ui,sans-serif" font-size="17" font-weight="700" fill="#fff" text-anchor="middle" translate="no">Facility</text></svg></div></div></section>
<div id="winterband" hidden style="background:linear-gradient(90deg,#123d6b,#0f3157);border-top:1px solid #1d4672"><div class="w" style="display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;padding-top:16px;padding-bottom:16px"><p style="margin:0;color:#e6f1fb;font-size:17px"><b style="color:#fff">❄ Winter:</b> strooidienst en sneeuwruiming voor parkings en bedrijfsterreinen, vast contract of op afroep.</p><a class="btn2" href="sectoren/winterdienst.html">Winterdienst regelen</a></div></div><script>(function(){{var m=new Date().getMonth();if(m>=10||m<=2)document.getElementById("winterband").hidden=false}})()</script><div style="background:#0f3157"><div class="w stats"><div><b>Alle sectoren</b><span>één partner voor elk project</span></div><div><b>1 werkdag</b><span>antwoord op uw aanvraag</span></div><div><b>1 factuur</b><span>van Arena Facility</span></div><div><b>BE + NL</b><span>België en Nederland</span></div></div></div>
<section id="sectoren" class="light"><div class="w"><h2>Eén partner, elke sector</h2><p>U geeft ons de opdracht. Wij kiezen de juiste specialisten, plannen het werk en blijven verantwoordelijk voor het resultaat.</p><div class="grid g4">{secgrid}</div><p style="margin-top:26px"><a class="btn" href="sectoren/index.html">Alle sectoren bekijken</a></p></div></section>
<section style="background:#0f3157"><div class="w two" style="align-items:center"><div><p class="kick">Voor wie werken we</p><h2>Uw branche, uw regels</h2><p class="lead">Industrie, logistiek, haven, overheid, retail of kantoren: elke omgeving heeft eigen veiligheidsregels en werkuren. We kiezen specialisten die uw branche kennen.</p><p style="margin-top:22px"><a class="btn2" href="branches/index.html">Bekijk de branches</a> &nbsp; <a href="kwaliteit.html">Onze 8 engagementen →</a></p></div><div class="pills"><a href="branches/index.html#industrie-chemie">Industrie &amp; chemie</a><a href="branches/index.html#logistiek-distributie">Logistiek &amp; distributie</a><a href="branches/index.html#haven-maritiem">Haven &amp; maritiem</a><a href="branches/index.html#overheid-onderwijs">Overheid &amp; onderwijs</a><a href="branches/index.html#retail-horeca">Retail &amp; horeca</a><a href="branches/index.html#kantoren-vastgoed">Kantoren &amp; vastgoed</a></div></div></section>
<section id="werkwijze"><div class="w"><h2>Zo werkt het</h2>{steps}</div></section>
<section class="big"><div class="w two" style="align-items:center"><div><p class="kick">Grote of complexe opdracht?</p><h2>Meerdere locaties, raamcontracten of een project van zes cijfers.</h2><p class="lead">Per project kiezen wij de gespecialiseerde vakbedrijven die het werk uitvoeren, met één projectverantwoordelijke. U houdt overzicht via één aanspreekpunt en één factuur.</p><p style="margin-top:26px"><a class="btn" href="#offerte">Bespreek uw project per mail</a></p></div><ul class="chk big-l"><li>Vaste prijs per project of per maand</li><li>Partners die wij vooraf controleren: KBO/KvK, verzekering, attesten</li><li>Valt een partner uit, dan zoeken wij een andere goedgekeurde partner</li><li>Planning buiten uw werkuren mogelijk</li><li>Werkfiche met checklist per opdracht</li></ul></div></section>
<section class="light"><div class="w"><h2>Waarom kiezen voor Arena Facility?</h2><div class="grid">
<div class="card"><h3>Eén aanspreekpunt</h3><p>Geen tien leveranciers meer. Eén contact voor al uw projecten, snel antwoord per mail.</p></div>
<div class="card"><h3>Vaste prijs vooraf</h3><p>Op basis van uw gegevens, foto's of plannen krijgt u een duidelijke vaste prijs. Geen verrassingen.</p></div>
<div class="card"><h3>Gecontroleerde specialisten</h3><p>Elke partner wordt vooraf gecontroleerd: actief ondernemingsnummer, verzekering en de nodige attesten.</p></div>
<div class="card"><h3>Geen bezoek nodig</h3><p>Alles verloopt per mail: u stuurt uw gegevens, wij sturen een prijs. Snel en zonder afspraken.</p></div>
<div class="card"><h3>Verantwoordelijk voor het resultaat</h3><p>Wij nemen het volledige werk aan en volgen het op tot het af is.</p></div>
<div class="card"><h3>Schaalbaar</h3><p>Eén opdracht of meerdere locaties: per project kiezen wij de vakbedrijven die het werk uitvoeren.</p></div>
</div></div></section>
<section id="diensten"><div class="w"><h2>Facilitaire diensten</h2><p class="lead">Onze meest gevraagde diensten voor gebouwen en bedrijven.</p><div class="grid">{cards}</div></div></section>
<section class="light"><div class="w two" style="align-items:center"><div><h2>Zelfstandig specialist of vakbedrijf?</h2><p>Werk mee aan onze projecten. Wij zoeken betrouwbare zelfstandigen en kleine bedrijven met ondernemingsnummer, verzekering en vakkennis, in alle sectoren, in België en Nederland.</p></div><p><a class="btn" href="partner-worden.html">Word partner</a></p></div></section>{regio}
<section id="offerte"><div class="w two"><div><h2>Stuur uw project</h2><p class="lead">Beschrijf kort uw project: sector, wat er moet gebeuren, hoeveel (m², stuks, locaties), vanaf wanneer en waar. We antwoorden binnen één werkdag per mail. De vaste prijs volgt zodra het vakbedrijf die bevestigt. Foto's of plannen kunt u meesturen naar ons e-mailadres.</p><p>Liever direct mailen? <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>{form('')}</div></section>'''
page('index.html','Arena Facility – projecten in alle sectoren voor bedrijven in België en Nederland','Arena Facility neemt projecten aan in industrie, energie, techniek, schoonmaak, groen, events en IT, uitgevoerd door gecontroleerde specialisten. Eén aanspreekpunt, vaste prijs, één factuur.',idx)
for s,t,d,items,voor in S:
    li=''.join(f'<li>{i}</li>' for i in items)
    others=''.join(f'<a class="card" href="{s2}.html"><h3>{t2}</h3><span>Bekijk →</span></a>' for s2,t2,*_ in S if s2!=s)
    b=f'''<section class="hero"><div class="w"><p class="crumb"><a href="../index.html">Home</a> › <a href="../index.html#diensten">Diensten</a> › {t}</p>
<h1>{t} voor bedrijven</h1><p class="lead">{d}</p><p style="margin-top:28px"><a class="btn" href="#offerte">Vaste prijs aanvragen</a></p></div></section>
<section class="light"><div class="w two"><div><h2>Wat we doen</h2><ul class="chk">{li}</ul></div><div><h2>Voor wie</h2><p style="font-size:18px">Voor {voor} in de provincie Antwerpen, de rest van Vlaanderen en in Nederland (West-Brabant en de regio Rotterdam). U krijgt per mail een vaste prijs, zonder bezoek ter plaatse.</p></div></div></section>
<section><div class="w"><h2>Zo werken we</h2>{steps}</div></section>
<section id="offerte"><div class="w two"><div><h2>Offerte voor {t.lower()}</h2><p class="lead">Beschrijf kort wat u nodig hebt. We antwoorden binnen één werkdag.</p></div>{form('../',t)}</div></section>
<section class="light"><div class="w"><h2>Andere diensten</h2><div class="grid">{others}</div></div></section>'''
    page('diensten/'+s+'.html',f'{t} Antwerpen – Arena Facility',d+' Antwoord per mail binnen één werkdag.',b,'../')
page('bedankt.html','Bedankt – Arena Facility','Uw aanvraag is goed ontvangen.','<section class="hero"><div class="w"><h1>Bedankt, uw aanvraag is ontvangen.</h1><p class="lead">We antwoorden binnen één werkdag per mail.</p><p><a class="btn2" href="index.html">Terug naar de homepagina</a></p></div></section>')
PRIV=f'''<section class="hero"><div class="w"><h1 style="font-size:clamp(28px,7.5vw,64px);overflow-wrap:break-word">Privacyverklaring</h1>
<p class="lead">Hier leest u welke persoonsgegevens <span translate="no">Arena Facility</span> verwerkt, waarom, hoe lang en welke rechten u hebt. Laatst bijgewerkt: 25 december 2026.</p></div></section>
<section class="light"><div class="w prose" style="max-width:860px">
<h2>1. Wie is verantwoordelijk?</h2>
<p>Verwerkingsverantwoordelijke is Christian Arena, handelend onder de naam <span translate="no">Arena Facility</span> (in oprichting). Voor alle vragen over privacy: <a href="mailto:{EMAIL}">{EMAIL}</a>. Zodra de onderneming is ingeschreven, vermelden we hier het ondernemingsnummer en het adres.</p>
<h2>2. Welke gegevens, waarom en op welke grondslag?</h2>
<div class="ptw"><table class="ptab"><thead><tr><th scope="col">Wanneer</th><th scope="col">Welke gegevens</th><th scope="col">Doel</th><th scope="col">Grondslag (AVG)</th></tr></thead><tbody>
<tr><td>U vult het projectformulier of het meldpunt in</td><td>bedrijfsnaam, naam, e-mailadres, gemeente of locatie, soort opdracht of melding, gewenste start en omvang, uw bericht</td><td>uw aanvraag beantwoorden, een vaste prijs opmaken, een melding opvolgen</td><td>maatregelen vóór een overeenkomst of uitvoering ervan (art. 6.1.b)</td></tr>
<tr><td>U meldt zich aan als partner</td><td>bedrijfsnaam, naam, e-mailadres, ondernemingsnummer, land en regio, vakgebied, teamgrootte, informatie over verzekering en attesten, bericht</td><td>uw bedrijf beoordelen en opdrachten aanbieden</td><td>maatregelen vóór een overeenkomst (art. 6.1.b)</td></tr>
<tr><td>Wij voeren een opdracht uit</td><td>contactgegevens, adres van de werkplek, facturatiegegevens</td><td>de opdracht laten uitvoeren en factureren</td><td>uitvoering van de overeenkomst (6.1.b) en wettelijke plicht (6.1.c)</td></tr>
<tr><td>U accepteert statistieken</td><td>gegevens over uw bezoek via cookies van Google Analytics</td><td>zien welke pagina’s nuttig zijn</td><td>uw toestemming (art. 6.1.a)</td></tr>
<tr><td>Wij mailen uw bedrijf zelf (zie punt 3)</td><td>bedrijfsnaam, algemeen zakelijk e-mailadres, openbare bedrijfsinformatie</td><td>onze diensten aan bedrijven voorstellen</td><td>gerechtvaardigd belang (art. 6.1.f)</td></tr>
</tbody></table></div>
<p>We verkopen uw gegevens niet en gebruiken ze niet voor advertenties.</p>
<h2>3. Gegevens die we niet van u zelf krijgen</h2>
<p>Om bedrijven en overheden een voorstel te doen, gebruiken we openbare zakelijke gegevens: de bedrijfsnaam, een algemeen zakelijk e-mailadres (zoals info@) en openbare informatie over de activiteiten van het bedrijf. Bronnen: de eigen website van het bedrijf, openbare ondernemingsregisters (KBO, KvK) en openbare aanbestedingsberichten. We mailen alleen over zakelijke diensten, elke mail bevat een eenvoudige manier om af te melden, en wie bezwaar maakt, mailen we niet meer.</p>
<h2>4. Hoe lang bewaren we gegevens?</h2>
<ul><li>Aanvragen en berichten zonder opdracht: 12 maanden na het laatste contact.</li><li>Gegevens van bedrijven die we zelf mailden en die niet reageren: 12 maanden; na een afmelding houden we alleen het adres bij om u niet opnieuw te mailen.</li><li>Gegevens van uitgevoerde opdrachten en facturen: zolang de boekhoud- en belastingwetgeving dat vereist.</li><li>Statistieken in Google Analytics: maximaal 14 maanden.</li></ul>
<h2>5. Wie ontvangt uw gegevens?</h2>
<ul><li><b>Het vakbedrijf dat uw opdracht uitvoert</b>: alleen de gegevens die nodig zijn voor de uitvoering (contactpersoon, adres van de werkplek, opdracht).</li><li><b>FormSubmit</b> (formsubmit.co): verwerkt de formulieren en stuurt ze door naar onze mailbox.</li><li><b>Google</b>: Gmail (ontvangst van formulieren), Google Analytics (alleen na toestemming), Google Fonts (lettertypes; uw IP-adres wordt daarbij doorgegeven) en Google Translate (alleen als u zelf een andere taal kiest).</li><li><b>Zoho</b>: e-mailbox van {EMAIL}.</li><li><b>Cloudflare</b>: hosting van deze website.</li><li><b>Unsplash</b>: levert de foto’s op de website; uw browser haalt ze rechtstreeks bij Unsplash op.</li><li>Onze boekhouder en overheidsdiensten, als de wet dat vereist.</li></ul>
<h2>6. Doorgifte buiten de Europese Unie</h2>
<p>Google, Cloudflare, FormSubmit en Unsplash kunnen gegevens in de Verenigde Staten verwerken. Voor bedrijven die zijn aangesloten bij het EU-VS Data Privacy Framework (zoals Google en Cloudflare) geldt een adequaatheidsbesluit van de Europese Commissie. Voor FormSubmit en Unsplash controleren we nog welke waarborgen gelden. Wilt u het formulier liever niet gebruiken, mail dan rechtstreeks naar <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2 id="cookies">7. Cookies</h2>
<p>Deze website plaatst alleen analytische cookies van Google Analytics, en uitsluitend als u op <b>Accepteren</b> klikt. Advertentiecookies gebruiken we niet. Uw keuze wordt in uw browser bewaard (localStorage, sleutel af_consent) en geldt maximaal zes maanden; daarna vragen we het opnieuw. U kunt uw keuze op elk moment wijzigen of intrekken, even makkelijk als u ze gaf:</p>
<p><button type="button" class="btn2" onclick="afCookies()">Cookie-instellingen wijzigen</button></p>
<p>Kiest u daarna <b>Weigeren</b>, dan laden we Google Analytics niet meer en verwijderen we de Analytics-cookies van dit domein.</p>
<div class="ptw"><table class="ptab"><caption style="text-align:left;font-weight:600;padding-bottom:6px">Welke cookies en gegevens in uw browser</caption><thead><tr><th scope="col">Naam</th><th scope="col">Van wie</th><th scope="col">Doel</th><th scope="col">Bewaarduur</th><th scope="col">Wanneer</th></tr></thead><tbody><tr><td>af_consent (localStorage, geen cookie)</td><td>Arena Facility</td><td>onthouden of u Analytics accepteert of weigert</td><td>maximaal 6 maanden</td><td>na uw keuze</td></tr><tr><td>_ga</td><td>Google (Google Analytics)</td><td>statistieken: bezoekers van elkaar onderscheiden</td><td>tot 2 jaar (standaardinstelling van Google)</td><td>alleen na Accepteren</td></tr><tr><td>_ga_&lt;ID&gt;</td><td>Google (Google Analytics)</td><td>statistieken: de sessie bijhouden</td><td>tot 2 jaar (standaardinstelling van Google)</td><td>alleen na Accepteren</td></tr></tbody></table></div>
<p>Google Analytics slaat bij bezoekers uit de EU geen IP-adressen op. Advertentiefuncties en het delen van gegevens voor advertenties staan uit (ad_storage en ad_user_data: geweigerd).</p>
<h2>8. Uw rechten</h2>
<p>U hebt het recht op inzage, verbetering, verwijdering, beperking van de verwerking en overdraagbaarheid van uw gegevens. U kunt altijd bezwaar maken tegen verwerking op basis van gerechtvaardigd belang, en tegen direct marketing zonder opgave van reden. Toestemming kunt u op elk moment intrekken. Mail daarvoor naar <a href="mailto:{EMAIL}">{EMAIL}</a>; we antwoorden binnen één maand.</p>
<p>Bent u niet tevreden over hoe we met uw gegevens omgaan, dan kunt u klacht indienen bij de <a href="https://www.gegevensbeschermingsautoriteit.be" rel="noopener">Gegevensbeschermingsautoriteit</a> (België) of de <a href="https://www.autoriteitpersoonsgegevens.nl" rel="noopener">Autoriteit Persoonsgegevens</a> (Nederland).</p>
<h2>9. Beveiliging en wijzigingen</h2>
<p>De website werkt alleen via een beveiligde verbinding (https). We geven gegevens alleen door aan wie ze nodig heeft voor het doel hierboven. Wijzigen we deze verklaring, dan passen we de datum bovenaan aan.</p>
</div></section>'''
page('privacy.html','Privacyverklaring – Arena Facility','Welke gegevens Arena Facility verwerkt, waarom, hoe lang, wie ze ontvangt en welke rechten u hebt (AVG/GDPR).',PRIV)
page('404.html','Pagina niet gevonden – Arena Facility','Deze pagina bestaat niet.','<section class="hero"><div class="w"><h1>Deze pagina bestaat niet.</h1><p><a class="btn2" href="/index.html">Naar de homepagina</a></p></div></section>','/')
open(OUT+'/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36"><rect width="36" height="36" rx="8" fill="#0a2540"/><rect x="2" y="2" width="32" height="32" rx="8" fill="none" stroke="#8fd3ff" stroke-width="3"/><path d="M10 25 L18 10 L26 25 M13 20 H23" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
today=datetime.date(2026,12,23).isoformat()
urls=['']+[f'diensten/{s}.html' for s,*_ in S]+['privacy.html']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOMAIN}/{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')

# ---------- SEO/GEO additions ----------
FAQ={
"kantoorschoonmaak":[("Hoe vaak moet een kantoor schoongemaakt worden?","Dat hangt af van het aantal medewerkers en bezoekers. Veel kantoren kiezen voor 2 tot 5 keer per week; kleine kantoren soms 1 keer per week. Op basis van uw gegevens stellen we een schema op maat voor."),("Wanneer wordt er schoongemaakt?","Voor of na de kantooruren, zodat uw medewerkers niet gestoord worden.")],
"praktijken":[("Wordt er schoongemaakt tijdens de consultaties?","Nee, we werken buiten de consultatie-uren, zodat patiënten en behandelingen niet gestoord worden.")],
"winkels-horeca":[("Kan de schoonmaak vroeg in de ochtend?","Ja, we plannen de schoonmaak vroeg in de ochtend of na sluitingstijd.")],
"glazenwassen":[("Hoe vaak moeten ramen gewassen worden?","Voor kantoren en winkels is elke 4 tot 8 weken gebruikelijk; voor een etalage vaker. We stellen een vaste ronde voor."),],
"opleveringsschoonmaak":[("Wat is een opleveringsschoonmaak?","Een grondige schoonmaak na een verbouwing of nieuwbouw: stof, verf- en cementresten worden verwijderd zodat het gebouw klaar is om in gebruik te nemen.")],
"zonnepanelen-reinigen":[("Waarom zonnepanelen laten reinigen?","Vuil, stof en bladeren op de panelen houden zonlicht tegen, waardoor ze minder stroom opwekken. Vooral platte bedrijfsdaken en daken bij wegen of landbouw vervuilen snel."),("Hoe vaak reinigen?","Meestal één keer per jaar; bij veel vervuiling vaker.")],
"groenonderhoud":[("Bieden jullie een jaarcontract voor groenonderhoud?","Ja, met een vast schema voor maaien, snoeien en onkruid, zodat uw terrein het hele jaar verzorgd blijft.")],
"klein-onderhoud":[("Wat valt onder klein onderhoud?","Bijvoorbeeld lampen vervangen, kleine herstellingen en montage van meubilair. Schilderwerk, verbouwingen en bouwwerken doen we niet.")],
"verhuis-ontruiming":[("Doen jullie ook de eindschoonmaak na een verhuis?","Ja, verhuis of ontruiming, afvoer en eindschoonmaak kunnen in één planning en één prijs.")],
}
GEN=[("Werkt Arena Facility enkel voor bedrijven?","Ja, we werken voor bedrijven, overheden, praktijken, winkels, VME's en vastgoedbeheerders, niet voor particulieren."),
("In welke regio werkt Arena Facility?","In België (vooral de provincie Antwerpen, Vlaanderen en Brussel) en in Nederland (West-Brabant, Zeeland en de regio Rotterdam)."),
("Hoe krijg ik een prijs?","Vul het formulier in of mail ons. We antwoorden binnen één werkdag per mail. De vaste prijs volgt zodra het vakbedrijf die bevestigt.")]
CITIES=["Antwerpen","Mechelen","Mortsel","Kontich","Edegem","Wilrijk","Brasschaat","Schoten","Duffel","Lier"]
os.makedirs(OUT+'/regio',exist_ok=True)
def faqhtml(qs):
    return '<section class="light"><div class="w"><h2>Veelgestelde vragen</h2>'+''.join(f'<h3 style="margin:24px 0 6px">{q}</h3><p style="margin:0;font-size:17px">{a}</p>' for q,a in qs)+'</div></section>'
def faqld(qs):
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qs]},ensure_ascii=False)+'</script>'
import re
def inject(path, qs, extra_ld=''):
    p=os.path.join(OUT,path); h=open(p).read()
    h=h.replace('</main>',faqhtml(qs)+'</main>').replace('</head>',faqld(qs)+extra_ld+'</head>')
    open(p,'w').write(h)
for s,t,*_ in S: inject('diensten/'+s+'.html', FAQ[s]+GEN[:1])
inject('index.html', GEN+[("Welke projecten neemt Arena Facility aan?","Projecten in alle sectoren waar gecontroleerde specialisten het werk kunnen uitvoeren: industrie en logistiek, energie en zonnepanelen, techniek en elektro, keuringen en inspecties, schoonmaak, groen, events en IT. Voor gerichte interventies, terugkerende onderhoudscontracten en grote meerjarige projecten."),("Voert Arena Facility het werk zelf uit?","Arena Facility neemt de opdracht aan tegen een vaste prijs, plant de uitvoering met zelfstandige vakbedrijven die wij vooraf controleren en blijft uw aanspreekpunt tot het werk af is. U krijgt één factuur.")])
# local, city-specific content (no invented facts)
LOCAL={
"Antwerpen":("Wat we in Antwerpen anders aanpakken",
 "<p style=\"font-size:18px\">Veel bedrijven in Antwerpen zitten in gedeelde kantoorgebouwen: rond Antwerpen-Centraal en de Kievitwijk, op het Eilandje, op Nieuw Zuid of langs de Leien. Daar gelden vaak vaste regels voor toegang, badges en alarm. Die spreken we vooraf met u en de gebouwbeheerder af, zodat de schoonmaak voor of na de kantooruren vlot verloopt.</p>"
 "<p style=\"font-size:18px\">Voor winkels en horeca in de binnenstad plannen we de schoonmaak vroeg in de ochtend of na sluitingstijd, zodat uw zaak verzorgd is wanneer de eerste klant binnenkomt. Bij panden met veel glas, zoals herenhuizen die tot kantoor zijn omgebouwd of winkels met grote etalages, combineren we de schoonmaak met een vaste glazenwasronde.</p>"
 "<p style=\"font-size:18px\">De binnenstad heeft een lage-emissiezone en weinig parkeerruimte. Daar houden wij bij de planning rekening mee, zodat het voor u geen zorg is. We werken ook in de Antwerpse districten, zoals <a href=\"berchem.html\" style=\"color:#0a5fa8\">Berchem</a>, <a href=\"deurne.html\" style=\"color:#0a5fa8\">Deurne</a>, <a href=\"wilrijk.html\" style=\"color:#0a5fa8\">Wilrijk</a>, <a href=\"hoboken.html\" style=\"color:#0a5fa8\">Hoboken</a>, <a href=\"merksem.html\" style=\"color:#0a5fa8\">Merksem</a> en <a href=\"ekeren.html\" style=\"color:#0a5fa8\">Ekeren</a>.</p>",
 [("Kunnen jullie schoonmaken in een gedeeld kantoorgebouw met toegangscontrole?","Ja. We spreken vooraf met u en de gebouwbeheerder af hoe badges, sleutels en alarm geregeld zijn, en werken voor of na de kantooruren."),
  ("Werken jullie ook in de Antwerpse districten?","Ja, onder meer in Berchem, Deurne, Wilrijk, Hoboken, Merksem, Ekeren en Borgerhout.")]),
"Mechelen":("Schoonmaak en onderhoud in Mechelen",
 "<p style=\"font-size:18px\">Mechelen combineert een historische binnenstad met winkels, horeca en praktijken, kantoren rond het station en de nieuwe wijk Ragheno, en bedrijventerreinen zoals de industriezones Mechelen-Noord en Mechelen-Zuid. Elk type gebouw vraagt een andere aanpak, en dat nemen we mee in de offerte.</p>"
 "<p style=\"font-size:18px\">In de binnenstad werken we vroeg in de ochtend of na sluitingstijd, zodat winkels en praktijken klaar zijn voor de eerste klant of patiënt. Voor kantoren plannen we de schoonmaak voor of na de kantooruren. Op bedrijventerreinen gaat het vaak om meer dan schoonmaak alleen: ramen en gevels, zonnepanelen op loodsdaken en groenonderhoud rond het gebouw. Dat kan bij ons in één planning en met één aanspreekpunt.</p>"
 "<p style=\"font-size:18px\">We werken ook in de gemeenten rond Mechelen, zoals <a href=\"duffel.html\" style=\"color:#0a5fa8\">Duffel</a>, <a href=\"willebroek.html\" style=\"color:#0a5fa8\">Willebroek</a> en <a href=\"lier.html\" style=\"color:#0a5fa8\">Lier</a>.</p>",
 [("Werken jullie ook op bedrijventerreinen in Mechelen?","Ja. Naast de schoonmaak van kantoren en sanitair kunnen we ook ramen en gevels, zonnepanelen op het dak en het groen rond uw gebouw verzorgen, in één planning."),
  ("Kan de schoonmaak van een winkel of praktijk in de Mechelse binnenstad buiten de openingsuren?","Ja, we plannen vroeg in de ochtend of na sluitingstijd, zodat klanten en patiënten niet gestoord worden.")]),
"Lier":("Schoonmaak en onderhoud in Lier",
 "<p style=\"font-size:18px\">In Lier werken bedrijven in heel verschillende gebouwen: winkels, horeca en praktijken in de historische binnenstad rond de Grote Markt, kantoren en dienstverleners langs de Ring en rond het station, en bedrijven met loodsen en ateliers op de bedrijventerreinen aan de rand van de stad, zoals Duwijck. Elk type pand vraagt een andere aanpak, en dat nemen we mee in de offerte.</p>"
 "<p style=\"font-size:18px\">Veel panden in de Lierse binnenstad zijn oude huizen die tot winkel, kantoor of praktijk zijn omgebouwd: smalle trappen, verschillende verdiepingen en vaak veel glas aan de straatkant. Daar plannen we de schoonmaak vroeg in de ochtend of na sluitingstijd, en combineren we ze gerust met een vaste glazenwasronde voor etalage en ramen. Op bedrijventerreinen gaat het vaak om meer dan schoonmaak alleen: sanitair en refter, ramen en gevels, zonnepanelen op het loodsdak en het groen rond het gebouw. Dat kan bij ons in één planning, met één aanspreekpunt.</p>"
 "<p style=\"font-size:18px\">We werken ook in de gemeenten rond Lier, zoals <a href=\"duffel.html\" style=\"color:#0a5fa8\">Duffel</a>, <a href=\"kontich.html\" style=\"color:#0a5fa8\">Kontich</a> en <a href=\"mechelen.html\" style=\"color:#0a5fa8\">Mechelen</a>.</p>",
 [("Kunnen jullie een winkel of praktijk in de Lierse binnenstad schoonmaken buiten de openingsuren?","Ja. We plannen vroeg in de ochtend of na sluitingstijd, zodat klanten en patiënten niet gestoord worden. Ramen en etalage kunnen in dezelfde planning."),
  ("Werken jullie ook op bedrijventerreinen in Lier?","Ja. Naast kantoor- en sanitairschoonmaak kunnen we ook ramen en gevels, zonnepanelen op het dak en het groen rond uw gebouw verzorgen, met één aanspreekpunt.")]),
}
def localsec(c):
    if c not in LOCAL: return ''
    h,txt,_=LOCAL[c]
    return f'<section><div class="w" style="max-width:860px"><h2>{h}</h2>{txt.replace("color:#0a5fa8","color:#8fd3ff")}</div></section>'
for c in CITIES:
    slug=c.lower()
    li=''.join(f'<a class="card" href="../diensten/{s}.html"><h3>{t} in {c}</h3><p>{d}</p><span>Meer info →</span></a>' for s,t,d,*_ in S)
    b=f'''<section class="hero"><div class="w"><p class="crumb"><a href="../index.html">Home</a> › Regio › {c}</p><h1>Projecten en facility voor bedrijven in {c}</h1>
<p class="lead">Arena Facility neemt projecten aan voor bedrijven en overheden in {c} en omgeving: industrie, energie en zonnepanelen, techniek, schoonmaak, groen, events en IT. Uitgevoerd door gecontroleerde specialisten, met een vaste prijs per mail en één factuur.</p>
<p style="margin-top:28px"><a class="btn" href="#offerte">Stuur uw project in {c}</a></p><div class="pills">{secpills}</div></div></section>
<section class="light"><div class="w"><h2>Onze diensten in {c}</h2><div class="grid">{li}</div></div></section>{localsec(c)}
<section id="offerte"><div class="w two"><div><h2>Offerte in {c}</h2><p class="lead">Beschrijf kort wat u nodig hebt. We antwoorden binnen één werkdag.</p></div>{form('../')}</div></section>'''
    page(f'regio/{slug}.html',f'Schoonmaak, techniek en projecten voor bedrijven in {c} – Arena Facility',f'Projecten voor bedrijven in {c}: industrie, zonnepanelen, techniek, schoonmaak, glazenwassen, groen en IT. Vaste prijs per mail, één factuur.',b,'../')
    inject(f'regio/{slug}.html',[(f"Werkt Arena Facility in {c}?",f"Ja, we werken voor bedrijven in {c} en de omliggende gemeenten.")]+(LOCAL[c][2] if c in LOCAL else [])+[GEN[2]])
# city links on homepage region block
h=open(OUT+'/index.html').read()
links=' · '.join(f'<a href="regio/{c.lower()}.html">{c}</a>' for c in CITIES)
h=h.replace('Binnenkort ook in Nederland.</p></div></section>','Binnenkort ook in Nederland.</p><p style="font-size:17px">'+links+'</p></div></section>',1)
open(OUT+'/index.html','w').write(h)
# sitemap rebuild
urls=['']+[f'diensten/{s}.html' for s,*_ in S]+[f'regio/{c.lower()}.html' for c in CITIES]+['privacy.html']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOMAIN}/{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls)+'</urlset>\n')
# llms.txt for AI search engines (GEO)
open(OUT+'/llms.txt','w').write("# Arena Facility\n\n> Arena Facility (in oprichting) verzorgt schoonmaak en facilitaire diensten voor bedrijven in de provincie Antwerpen (België): kantoorschoonmaak, praktijken, winkels en horeca, glazenwassen, bouw- en opleveringsschoonmaak, zonnepanelen reinigen, groenonderhoud, en klein onderhoud. Alleen voor bedrijven. Vaste prijs per mail, zonder bezoek ter plaatse. Arena Facility neemt projecten van elke omvang aan, plant de uitvoering met zelfstandige vakmensen en stuurt één factuur. Contact: "+EMAIL+"\n\n## Diensten\n"+''.join(f"- [{t}]({DOMAIN}/diensten/{s}.html): {d}\n" for s,t,d,*_ in S)+"\n## Regio\n"+''.join(f"- [{c}]({DOMAIN}/regio/{c.lower()}.html)\n" for c in CITIES))

# ---------- Kennisbank (GEO content) + extra cities ----------
EXTRA=["Berchem","Deurne","Hoboken","Merksem","Ekeren","Kapellen","Boom","Willebroek"]
for c in EXTRA:
    slug=c.lower()
    li=''.join(f'<a class="card" href="../diensten/{s}.html"><h3>{t} in {c}</h3><p>{d}</p><span>Meer info →</span></a>' for s,t,d,*_ in S)
    b=f'''<section class="hero"><div class="w"><p class="crumb"><a href="../index.html">Home</a> › Regio › {c}</p><h1>Projecten en facility voor bedrijven in {c}</h1>
<p class="lead">Arena Facility neemt projecten aan voor bedrijven en overheden in {c} en omgeving: industrie, energie en zonnepanelen, techniek, schoonmaak, groen, events en IT. Uitgevoerd door gecontroleerde specialisten, met een vaste prijs per mail en één factuur.</p>
<p style="margin-top:28px"><a class="btn" href="#offerte">Stuur uw project in {c}</a></p><div class="pills">{secpills}</div></div></section>
<section class="light"><div class="w"><h2>Onze diensten in {c}</h2><div class="grid">{li}</div></div></section>
<section id="offerte"><div class="w two"><div><h2>Offerte in {c}</h2><p class="lead">Beschrijf kort wat u nodig hebt. We antwoorden binnen één werkdag.</p></div>{form('../')}</div></section>'''
    page(f'regio/{slug}.html',f'Schoonmaak, techniek en projecten voor bedrijven in {c} – Arena Facility',f'Projecten voor bedrijven in {c}: industrie, zonnepanelen, techniek, schoonmaak, glazenwassen, groen en IT. Vaste prijs per mail, één factuur.',b,'../')
    inject(f'regio/{slug}.html',[(f"Werkt Arena Facility in {c}?",f"Ja, we werken voor bedrijven in {c} en de omliggende gemeenten."),GEN[2]])
CITIES2=CITIES+EXTRA
os.makedirs(OUT+'/kennisbank',exist_ok=True)
ART=[
("schoonmaakfirma-kiezen","Een schoonmaakfirma kiezen: 10 vragen die u vooraf stelt","Waar let u op als u een schoonmaakfirma kiest voor uw kantoor of praktijk? Tien concrete vragen om offertes te vergelijken.",
 [("Wie is mijn vaste aanspreekpunt?","Vraag wie u contacteert bij een probleem en hoe snel die antwoordt. Eén vast aanspreekpunt voorkomt dat meldingen verloren gaan."),
  ("Komt er altijd dezelfde ploeg?","Een vaste partner kent uw gebouw en werkt sneller en beter. Vraag ook hoe de firma de continuïteit regelt als er iemand uitvalt."),
  ("Wat staat er precies in de offerte?","Een goede offerte vermeldt welke ruimtes, welke taken, hoe vaak en op welke momenten. Vergelijk offertes op die punten, niet alleen op de prijs."),
  ("Hoe wordt de kwaliteit gecontroleerd?","Vraag of er controles zijn en hoe u opmerkingen doorgeeft."),
  ("Is er een lang contract?","Vraag naar de opzegtermijn. Een korte opzegtermijn geeft u zekerheid dat de firma haar best blijft doen."),
  ("Is de firma verzekerd?","Vraag naar een verzekering burgerlijke aansprakelijkheid voor schade tijdens het werk."),
  ("Wie levert het materiaal en de producten?","Spreek af wie schoonmaakproducten, papier en zeep levert en of dat in de prijs zit."),
  ("Werken ze buiten de kantooruren?","Schoonmaak voor of na de werkuren stoort uw medewerkers niet."),
  ("Kunnen extra taken erbij?","Glazenwassen, opleveringsschoonmaak of groenonderhoud bij dezelfde partner bespaart u tijd."),
  ("Komt er iemand langs voor de offerte?","Nee. U stuurt ons per mail de belangrijkste gegevens (ruimtes, m², frequentie) en eventueel enkele foto's. Daarmee maken we een vaste prijs op.")]),
('zonnepanelen-reinigen-hoe-vaak', 'Hoe vaak moet u zonnepanelen laten reinigen?', 'Op een schuin dak is zonnepanelen reinigen meestal niet nodig: regen doet het werk. Op een plat dak met veel stof of industrie kan het tot 2 keer per jaar nodig zijn.', [('Hoe vaak reinigen? Het antwoord per situatie', 'Er is geen vaste termijn. De hoek van de panelen en de omgeving beslissen. Gebruik deze tabel als vertrekpunt en kijk daarna naar uw eigen opbrengst.</p><div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:16px;min-width:560px"><thead><tr><th scope="col" style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Situatie</th><th scope="col" style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Hoe vaak?</th><th scope="col" style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Waarom</th></tr></thead><tbody><tr><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Schuin dak, geen bijzondere vervuiling</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Meestal niet nodig</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Regen spoelt het meeste vuil weg (Consumentenbond, ANWB).</td></tr><tr><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Plat dak, panelen onder minder dan 20 graden</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Elk jaar controleren, reinigen als er vuil blijft liggen</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Regen reinigt deze panelen minder goed (Consumentenbond).</td></tr><tr><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Plat liggende panelen bij industrie, veel stof of onder bomen</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Tot 2 keer per jaar</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">De ANWB noemt dit als mogelijk nodig.</td></tr><tr><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Extreem vervuilde plek</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Tot 4 keer per jaar</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Bovengrens die de ANWB noemt.</td></tr><tr><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Vogelpoep of een vuile rand onderaan</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Zodra u het ziet</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Dit vuil spoelt vaak niet vanzelf weg.</td></tr></tbody></table></div><p style="font-size:18px">'), ('Hoeveel opbrengst verliest u door vuile zonnepanelen?', 'In Nederland en België gaat het meestal om enkele procenten. De <a href="https://www.consumentenbond.nl/zonnepanelen/zonnepanelen-schoonmaken" style="color:#0a5fa8" rel="noopener">Consumentenbond</a> schat het verlies op 2 tot 4 procent per jaar als u niet reinigt (bijgewerkt op 18 maart 2026). Het Duitse onderzoekscentrum <a href="https://www.dlr.de/en/ff/research-and-transfer/topics/condition-monitoring/energy-meteorology/soiling-losses" style="color:#0a5fa8" rel="noopener">DLR</a> rekent voor Duitsland met gemiddeld ongeveer 2 procent. Een <a href="https://iris.uniroma1.it/bitstream/11573/1729273/1/Fern%c3%a1ndez%20Solas_Photovoltaic_2025.pdf" style="color:#0a5fa8" rel="noopener">Europese studie uit 2025</a> komt voor heel Europa op gemiddeld 0,9 procent, als regen de panelen volledig schoonspoelt. Op een plek met veel stof of vogels kan het verlies hoger zijn.'), ('Loont reinigen? Een rekenvoorbeeld', 'Reinigen loont als de gemiste stroom meer waard is dan de reiniging. Voorbeeld: een bedrijfsdak van 100 kWp levert bij 900 kWh per kWp ongeveer 90.000 kWh per jaar. Bij 3 procent verlies mist u 2.700 kWh. Bij 10 cent per kWh is dat 270 euro per jaar. Deze cijfers zijn aannames. Vul uw eigen vermogen, verlies en stroomprijs in bij <a href="../tools/verlies-vuile-zonnepanelen-berekenen.html" style="color:#0a5fa8">verlies door vuile zonnepanelen berekenen</a>. Kost een reiniging meer dan de stroom die u terugwint, stel ze dan uit.'), ('Hoe ziet u dat reinigen nodig is?', '<ul class="chk" style="font-size:18px"><li>De opbrengst ligt lager dan in dezelfde maand vorig jaar, bij vergelijkbaar weer.</li><li>Eén rij levert minder dan een andere rij met dezelfde richting en hoek.</li><li>U ziet vogelpoep, algen, een grijze laag of een vuile rand onderaan het paneel.</li><li>Na een stevige regenbui is het vuil er nog.</li><li>Er kwam een nieuwe bron van stof bij, zoals een bouwwerf of een drukkere weg.</li></ul><p style="font-size:18px">Een lagere opbrengst komt niet altijd door vuil. Schaduw, een defecte omvormer of een los contact geven hetzelfde beeld. Laat dat eerst nakijken.</p>'), ('Wat is het beste moment?', 'Het voorjaar is het meest logisch. Tussen april en oktober wekken de panelen de meeste stroom op, zegt <a href="https://radar.avrotros.nl/hulp-tips/hulpartikelen/item/zonnepanelen-schoonmaken-levert-het-iets-op/" style="color:#0a5fa8" rel="noopener">AVROTROS Radar</a>. Een beurt vóór april werkt dus het hele zonnige seizoen door. Staan er veel bomen of akkers in de buurt, kijk dan na de bloei of de oogst nog eens.'), ('Hoe worden zonnepanelen veilig gereinigd?', '<ol style="font-size:18px;padding-left:22px"><li>Controleer eerst de toegang tot het dak en de valbeveiliging.</li><li>Kijk in de handleiding van het paneel welke reiniging de fabrikant toestaat.</li><li>Spoel los vuil weg en laat vastzittend vuil weken.</li><li>Reinig met zuiver water (osmosewater) en een zachte spons of een zachte borstel.</li><li>Gebruik geen schoonmaakmiddel, schurende borstel of hogedrukreiniger. Die kunnen de vuilwerende laag beschadigen.</li><li>Leun of loop nooit op de panelen. Dat kan kleine, onzichtbare barsten geven.</li><li>Maak foto’s voor en na, en vergelijk daarna de opbrengst.</li></ol><p style="font-size:18px">De punten over water, middelen en belasting van het paneel komen van de <a href="https://www.consumentenbond.nl/zonnepanelen/zonnepanelen-schoonmaken" style="color:#0a5fa8" rel="noopener">Consumentenbond</a>.</p>'), ('Mag uw eigen personeel het dak op?', 'Alleen met de juiste maatregelen. In Nederland is valbeveiliging verplicht als werknemers op 2,5 meter of hoger werken, en ook lager als er risico is om te vallen, zegt <a href="https://ondernemersplein.overheid.nl/wetten-en-regels/werken-op-hoogte/" style="color:#0a5fa8" rel="noopener">Ondernemersplein</a>. In België gelden de regels van de codex over het welzijn op het werk voor tijdelijke werkzaamheden op hoogte; de <a href="https://werk.belgie.be/nl/themas/welzijn-op-het-werk/arbeidsmiddelen/tijdelijke-werkzaamheden-op-hoogten" style="color:#0a5fa8" rel="noopener">FOD Werkgelegenheid</a> legt ze uit. Voor een bedrijfsdak is een vakbedrijf met eigen valbeveiliging en verzekering meestal de veiligste keuze. Lees ook meer over <a href="../sectoren/werken-op-hoogte.html" style="color:#0a5fa8">werken op hoogte</a>.'), ('Checklist voor uw offerteaanvraag', '<ul class="chk" style="font-size:18px"><li>Aantal panelen en het vermogen in kWp</li><li>Hoek van de panelen en type dak</li><li>Hoogte van het dak en hoe men erop komt</li><li>Of er ankerpunten of een dakrandbeveiliging zijn</li><li>Of er een waterpunt in de buurt is</li><li>Soort vuil, met twee of drie foto’s</li><li>Wanneer er het laatst gereinigd is</li></ul><p style="font-size:18px">Zoekt u meer dan alleen reiniging? Bekijk <a href="../sectoren/energie-zonnepanelen.html" style="color:#0a5fa8">onderhoud van zonnepanelen voor bedrijven</a>.</p><p style="font-size:15px;color:#5a6f84"><b>Bronnen</b> (geraadpleegd 27-12-2026): <a href="https://www.consumentenbond.nl/zonnepanelen/zonnepanelen-schoonmaken" style="color:#0a5fa8" rel="noopener">Consumentenbond</a> – zonnepanelen schoonmaken · <a href="https://www.anwb.nl/energie/zonnepanelen/zonnepanelen-schoonmaken" style="color:#0a5fa8" rel="noopener">ANWB</a> – zonnepanelen schoonmaken · <a href="https://www.dlr.de/en/ff/research-and-transfer/topics/condition-monitoring/energy-meteorology/soiling-losses" style="color:#0a5fa8" rel="noopener">DLR</a> – soiling losses · <a href="https://iris.uniroma1.it/bitstream/11573/1729273/1/Fern%c3%a1ndez%20Solas_Photovoltaic_2025.pdf" style="color:#0a5fa8" rel="noopener">Europese studie uit 2025</a> – Photovoltaic soiling loss in Europe · <a href="https://ondernemersplein.overheid.nl/wetten-en-regels/werken-op-hoogte/" style="color:#0a5fa8" rel="noopener">Ondernemersplein</a> – werken op hoogte · <a href="https://werk.belgie.be/nl/themas/welzijn-op-het-werk/arbeidsmiddelen/tijdelijke-werkzaamheden-op-hoogten" style="color:#0a5fa8" rel="noopener">FOD Werkgelegenheid</a> – tijdelijke werkzaamheden op hoogte</p>')]),
("opleveringsschoonmaak-checklist","Checklist opleveringsschoonmaak na een verbouwing","Wat hoort bij een opleveringsschoonmaak na verbouwing of nieuwbouw? Een praktische checklist per ruimte.",
 [("Stof en bouwresten","Alle stof van muren, plafonds, kozijnen, plinten en stopcontacten; cement-, verf- en kitresten van vloeren en ramen."),
  ("Ramen en kozijnen","Ramen binnen en buiten, stickers en beschermfolie verwijderen, kozijnen en dorpels reinigen."),
  ("Sanitair en keuken","Toiletten, lavabo's, douches, kranen en keukenkasten binnen en buiten reinigen."),
  ("Vloeren","Stofzuigen en dweilen, eventueel met een aangepast product voor bouwstof op tegels of parket."),
  ("Laatste controle","Samen rondlopen voor de oplevering zodat niets vergeten is.")]),
("kantoorschoonmaak-hoe-vaak","Hoe vaak moet een kantoor schoongemaakt worden?","Dagelijks, wekelijks of iets ertussen? Zo bepaalt u het juiste schoonmaakschema voor uw kantoor.",
 [("Het hangt af van het gebruik","Hoe meer medewerkers en bezoekers, hoe vaker sanitair, keuken en vloeren schoongemaakt moeten worden."),
  ("Een veelgebruikt schema","Sanitair en keuken vaak dagelijks of om de dag; bureaus en vloeren 2 tot 3 keer per week; ramen elke 4 tot 8 weken."),
  ("Klein kantoor","Een klein kantoor met weinig bezoekers heeft vaak genoeg aan één of twee beurten per week."),
  ("Vraag een voorstel","Op basis van uw gegevens per mail stellen we een schema op maat voor, zonder lang contract.")]),
("kantoorverhuis-plannen","Kantoorverhuis plannen: stappenplan voor bedrijven","Uw kantoor verhuizen zonder dagen stilstand? Een praktisch stappenplan: van planning en inventaris tot ontruiming, afvoer en eindschoonmaak van het oude pand.",
 [("Begin op tijd","Start de voorbereiding enkele maanden vooraf, zeker als uw huurcontract een opzegtermijn of opleveringsvoorwaarden heeft. Lees in uw huurcontract in welke staat u het oude pand moet achterlaten: leeg, geschilderd, schoongemaakt? Dat bepaalt mee welke taken u moet inplannen."),
  ("Stel één verantwoordelijke aan","Duid intern één persoon aan die de verhuis coördineert: de planning bijhoudt, de medewerkers informeert en het aanspreekpunt is voor de verhuizer, de IT-partner en de verhuurder. Zo raakt er niets tussen de plooien."),
  ("Maak een inventaris en ruim eerst op","Loop alle ruimtes door: wat verhuist mee, wat wordt verkocht of geschonken, wat wordt afgevoerd? Oude archiefkasten, kapotte stoelen en verouderde apparatuur meeverhuizen kost tijd en ruimte. Denk ook aan papieren archief met persoonsgegevens: laat dat vernietigen volgens de GDPR in plaats van het gewoon weg te gooien."),
  ("Plan IT en telefonie apart","Netwerk, internetaansluiting, printers en telefonie zijn vaak het kritieke pad. Vraag tijdig bij uw provider en IT-partner na hoelang de overzetting duurt, zodat uw team op de eerste werkdag in het nieuwe kantoor meteen kan werken."),
  ("Kies het juiste moment","Veel bedrijven verhuizen op een vrijdag en in het weekend, zodat er weinig werktijd verloren gaat. Spreek met de beheerder van het oude en het nieuwe gebouw af wanneer lift, laadkade en parking gebruikt mogen worden, en vraag zo nodig bij de gemeente een parkeerverbod aan voor de verhuiswagen."),
  ("Label alles per ruimte","Geef elke medewerker en elke ruimte een nummer of kleur en label dozen en meubels daarmee. Hang in het nieuwe kantoor een plattegrond met dezelfde nummers op. Zo zet de verhuisploeg alles meteen op de juiste plek en hoeft niemand op maandag te zoeken."),
  ("Maak het nieuwe kantoor vooraf schoon","Laat het nieuwe pand schoonmaken voordat de meubels binnenkomen, zeker na een verbouwing of inrichting: dan zijn vloeren, ramen en sanitair veel makkelijker bereikbaar. Lees ook onze <a href=\"opleveringsschoonmaak-checklist.html\" style=\"color:#0a5fa8\">checklist opleveringsschoonmaak</a>."),
  ("Lever het oude pand netjes op","Na de verhuis volgen de ontruiming van wat achterblijft, de afvoer en een grondige eindschoonmaak. Plan samen met de verhuurder een rondgang voor de plaatsbeschrijving bij vertrek. Een leeg en proper pand voorkomt discussies over de huurwaarborg."),
  ("Combineer verhuis, ontruiming en schoonmaak","Door verhuis, ontruiming, afvoer en eindschoonmaak bij één partner onder te brengen, hebt u één planning en één aanspreekpunt in plaats van drie partijen die op elkaar moeten wachten. Bekijk onze <a href=\"../diensten/verhuis-ontruiming.html\" style=\"color:#0a5fa8\">verhuis- en ontruimingshulp</a>.")]),
("ramen-wassen-bedrijf-hoe-vaak","Hoe vaak laat u de ramen van uw bedrijf wassen?","Elke week, elke maand of een paar keer per jaar? Zo bepaalt u hoe vaak de ramen van uw kantoor, winkel, praktijk of loods gewassen moeten worden, en waar u op let.",
 [("Een richtlijn per type gebouw","Voor de meeste kantoren is een buitenbeurt elke 4 tot 8 weken gebruikelijk, met de binnenkant om de twee of drie beurten. Winkels en horeca laten de etalage en de inkomdeur vaak elke week of om de twee weken doen, omdat klanten vuile ramen meteen zien. Praktijken met een wachtzaal aan de straatkant kiezen vaak voor elke 4 weken. Loodsen en ateliers met hoog glas of lichtstraten hebben meestal genoeg aan enkele beurten per jaar."),
  ("Wat de vervuiling versnelt","Hoe vaak u de ramen laat wassen, hangt sterk af van de omgeving. Langs een drukke weg of tramlijn, naast een bouwwerf of in de buurt van de haven en industriezones zetten fijn stof en roet zich sneller af. Bomen zorgen voor stuifmeel, plakkerig sap en bladeren, en vogels kiezen graag dezelfde gevels. Ramen zonder overstek of aan de kant van wind en regen worden ook sneller vuil."),
  ("Houd rekening met de seizoenen","In de lente zorgen stuifmeel en bloesems voor een gele waas: plan dan bij voorkeur een beurt na de piek. In de herfst volgen bladeren en stormen. In de winter kan water bij strenge vorst op het glas bevriezen; bij een vaste ronde wordt een beurt dan gewoon enkele dagen opgeschoven, zonder dat u er zelf aan moet denken."),
  ("Plan binnen en buiten apart","De binnenkant van ramen wordt trager vuil dan de buitenkant. Vingerafdrukken op glazen deuren, scheidingswanden en de inkom horen bij de gewone schoonmaak en worden best meerdere keren per week meegenomen. Daarom combineren veel bedrijven een vaste glazenwasronde voor buiten met <a href=\"../diensten/kantoorschoonmaak.html\" style=\"color:#0a5fa8\">kantoorschoonmaak</a> voor binnen."),
  ("Vergeet kozijnen, dorpels en luifels niet","Vuil op kozijnen en dorpels loopt bij de eerste regenbui weer over het pas gewassen glas. Vraag daarom of kozijnen en dorpels in de prijs zitten. Denk ook aan luifels, glazen balustrades, lichtkoepels en de zonwering: die worden vaak vergeten, maar bepalen mee hoe verzorgd uw gevel eruitziet."),
  ("Op hoogte: veilig en zonder hinder","Laat medewerkers nooit zelf met een ladder ramen op hoogte wassen. Met een telescoopsteel en gedemineraliseerd water kunnen ramen tot enkele verdiepingen hoog vanaf de grond gewassen worden; zuiver water droogt zonder kalkstrepen op. Voor hogere gevels is soms een hoogwerker nodig, en dan moet ook de plaats op de stoep of parking vooraf geregeld zijn."),
  ("Een vaste ronde werkt het best","Met een vaste ronde hoeft u er niet meer aan te denken, blijft het resultaat gelijk en wordt elke beurt sneller omdat het vuil zich niet opstapelt. De eerste beurt na een lange periode duurt meestal langer. Op basis van uw gegevens per mail stellen we een ritme voor dat bij uw gebouw past. Bekijk ook onze dienst <a href=\"../diensten/glazenwassen.html\" style=\"color:#0a5fa8\">glazenwassen en gevelreiniging</a>.")]),
('keuringen-bedrijf-scope-8-10-12-stellingen', 'NEN 3140, Scope 8, 10 en 12: welke keuringen zijn verplicht?', 'Elektrische apparaten en magazijnstellingen keuren is verplicht. De norm NEN 3140 zelf is geen wet. Scope 10 en 12 eist vaak uw verzekeraar.', [('Welke keuring is wanneer verplicht?', 'Dit overzicht geldt voor bedrijfspanden in Nederland.</p><div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:16px;min-width:560px"><thead><tr><th scope="col" style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Keuring</th><th scope="col" style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Verplicht?</th><th scope="col" style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Hoe vaak?</th></tr></thead><tbody><tr><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Elektrische apparaten en gereedschap (NEN 3140)</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Ja, keuren moet van het Arbobesluit. De norm zelf is een hulpmiddel.</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Zo vaak als nodig. Eén keer per jaar geldt volgens Ondernemersplein als veilig.</td></tr><tr><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Vaste elektrische installatie (NEN 3140 of Scope 8)</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">De werkgever moet zorgen dat de installatie veilig is. Een vaste termijn staat niet in de wet.</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">U legt de termijn vast. Het Rijksvastgoedbedrijf hanteert 3, 4, 5 of 6 jaar.</td></tr><tr><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Brandrisico van elektrisch materieel (Scope 10)</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Niet door de wet, wel vaak door de verzekeraar</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Kijk in uw polis</td></tr><tr><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Zonnepanelen (Scope 12)</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Niet door de wet, wel vaak door de verzekeraar</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Het Verbond van Verzekeraars adviseert controle om de drie tot vijf jaar</td></tr><tr><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Magazijnstellingen (NEN-EN 15635)</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Ja, het zijn arbeidsmiddelen</td><td style="text-align:left;padding:10px 12px;border-bottom:1px solid #d6e2ee;vertical-align:top">Vóór het eerste gebruik en daarna elk jaar</td></tr></tbody></table></div><p style="font-size:18px">Combineer keuringen die in hetzelfde jaar vallen. Dan hoeft het pand maar één keer vrijgemaakt te worden.'), ('Is een NEN 3140-keuring wettelijk verplicht?', 'Het keuren is verplicht, de norm zelf niet. Artikel 7.4a van het Arbobesluit zegt dat arbeidsmiddelen die door slijtage of veroudering gevaarlijk kunnen worden, zo vaak gekeurd moeten worden als nodig is om ze in goede staat te houden. Een deskundige moet dat doen, en u moet het schriftelijke bewijs op verzoek aan de toezichthouder kunnen tonen.</p><p style="font-size:18px">NEN 3140 beschrijft hoe u dat voor elektrische installaties en apparaten aanpakt. De Arbeidsinspectie noemt de norm de stand van de wetenschap. Afwijken mag, maar dan moet u een vergelijkbaar veiligheidsniveau halen. In de praktijk is NEN 3140 volgen daarom de eenvoudigste manier om aan te tonen dat het in orde is.'), ('Hoe vaak is een NEN 3140-keuring nodig?', 'Er is geen vaste wettelijke termijn. U bepaalt de termijn op basis van het gebruik, de omgeving en de staat van het materieel, en u legt vast waarom u die termijn kiest.</p><p style="font-size:18px">Voor losse apparaten en gereedschap is één keer per jaar een veilig uitgangspunt. Een boormachine op een werf slijt sneller dan een printer op kantoor, dus de termijn hoeft niet voor alles gelijk te zijn. De norm bevat een rekenmethode om de termijn te bepalen.</p><p style="font-size:18px">Voor de vaste installatie is de periode meestal langer. Het Rijksvastgoedbedrijf gebruikt voor zijn eigen gebouwen 3, 4, 5 of 6 jaar. Keur ook opnieuw na een ongeval, een grote wijziging of een lange stilstand.'), ('Wat is het verschil tussen NEN 3140, Scope 8 en Scope 10?', '</p><ul class="chk" style="font-size:18px"><li><b>NEN 3140</b> gaat over veilig werken met en aan de elektrische installatie en apparaten. Een gewone NEN 3140-inspectie mag ook door uw eigen deskundige medewerker gedaan worden.</li><li><b>Scope 8</b> heeft NEN 3140 als basis, maar stelt extra eisen. Een gecertificeerd inspectiebedrijf voert ze uit, onder toezicht van een certificerende instelling. Voor elektrische apparaten en gereedschap bestaat Scope 9.</li><li><b>Scope 10</b> kijkt naar brandrisico, volgens NTA 8220. Volgens SCIOS is een inspectie op basis van NEN 3140 daarvoor niet genoeg.</li></ul><p style="font-size:18px">Vraagt uw verzekeraar om Scope 10, dan vervangt een NEN 3140-rapport die inspectie dus niet. Vraag altijd schriftelijk welke scope in de polis bedoeld is.'), ('Scope 12: zonnepanelen op het bedrijfsdak', 'Scope 12 is de inspectie van zonnestroominstallaties. Ze kijkt naar elektrische veiligheid, bouwkundige veiligheid en brandrisico. Verzekeraars nemen ze op in hun polissen. Het Verbond van Verzekeraars adviseert om zonnepanelen iedere drie tot vijf jaar te laten controleren. Combineer die controle gerust met de <a href="../diensten/zonnepanelen-reinigen.html" style="color:#0a5fa8">reiniging van de panelen</a>. Lees ook <a href="zonnepanelen-reinigen-hoe-vaak.html" style="color:#0a5fa8">hoe vaak u zonnepanelen laat reinigen</a>.'), ('Magazijnstellingen: elk jaar (NEN-EN 15635)', 'Palletstellingen en andere magazijnstellingen zijn arbeidsmiddelen. Na installatie en na elke verplaatsing is een keuring verplicht (Arbobesluit art. 7.4a), vóór het eerste gebruik. De norm NEN-EN 15635 vraagt daarnaast minstens jaarlijks een inspectie door een deskundige. In de agrarische arbocatalogus, die door de Arbeidsinspectie is getoetst, staat die jaarlijkse keuring ook zo beschreven. Ook na een verbouwing van de stellingen volgt een nieuwe keuring. Meld schade door een heftruck meteen en wacht niet op de volgende keuring.'), ('Wat moet u kunnen laten zien?', '</p><ul class="chk" style="font-size:18px"><li>Een lijst van alle installaties, apparaten en stellingen, met een nummer</li><li>De gekozen keuringstermijn, met de reden</li><li>Het laatste keuringsrapport en de datum van de volgende keuring</li><li>Een sticker of label op elk gekeurd apparaat</li><li>Bewijs dat de gevonden gebreken hersteld zijn</li><li>De voorwaarden uit uw brandpolis over inspecties</li></ul><p style="font-size:18px">Huurt u het pand? Kijk dan in het huurcontract wie de vaste installatie laat keuren.'), ('En in België?', 'NEN 3140 en de SCIOS-scopes zijn Nederlands. In België geldt onder meer het AREI. Een laagspanningsinstallatie op een arbeidsplaats wordt daar om de vijf jaar gekeurd door een erkend controleorganisme. Meer daarover, met de officiële bronnen, staat op onze pagina <a href="../sectoren/keuringen-inspecties.html" style="color:#0a5fa8">keuringen en inspecties</a>.'), ('Keuringen laten regelen', 'Arena Facility plant de keuringen bij een keuringsbedrijf: in Nederland een SCIOS-gecertificeerd inspectiebedrijf, in België een erkend controleorganisme. U krijgt het verslag rechtstreeks van dat bedrijf. Gebreken laten we pas herstellen na uw schriftelijk akkoord, door vakbedrijven met de vereiste erkenning. Zie ook <a href="../sectoren/techniek-elektro.html" style="color:#0a5fa8">techniek en elektro</a>. Stuur ons het adres, het type pand en de datum van het laatste rapport. U krijgt binnen één werkdag antwoord per mail en één factuur.</p><p style="font-size:16px;color:#5a6f84"><i>Dit artikel geeft algemene informatie en is geen juridisch advies. Uw polis en de actuele wettekst zijn bepalend.</i></p><p style="font-size:15px;color:#5a6f84"><b>Bronnen</b> (geraadpleegd 26-12-2026): <a href="https://ondernemersplein.overheid.nl/wetten-en-regels/arbeidsmiddelen-keuren-en-machineveiligheid/" style="color:#0a5fa8" rel="noopener">Ondernemersplein (RVO) – arbeidsmiddelen keuren</a> · <a href="https://inview.nl/openCitation/id793e781e389ec4043bd7b3807d56edce/arbeidsomstandighedenbesluit-artikel-7-4a" style="color:#0a5fa8" rel="noopener">Arbobesluit, artikel 7.4a</a> · <a href="https://www.arboportaal.nl/externe-bronnen/wetgeving/arbobesluit-artikel-3.4" style="color:#0a5fa8" rel="noopener">Arboportaal – Arbobesluit artikel 3.4, elektrische installaties</a> · <a href="https://www.nlarbeidsinspectie.nl/binaries/nlarbeidsinspectie/documenten/richtlijnen/2014/06/15/bim-elektrische-installaties-en-werkzaamheden/Basisinspectiemodule-Elektrische-installaties-en-werkzaamheden.pdf" style="color:#0a5fa8" rel="noopener">Nederlandse Arbeidsinspectie – basisinspectiemodule elektrische installaties (2014)</a> · <a href="https://www.rijksvastgoedbedrijf.nl/binaries/rijksvastgoedbedrijf/documenten/richtlijn/2021/01/25/handboek-samenvatting-keuringseisen/A4_Handboek_Samenvatting_keuringseisen_TG_PDFA.pdf" style="color:#0a5fa8" rel="noopener">Rijksvastgoedbedrijf – samenvatting keuringseisen</a> · <a href="https://scios.nl/Eigenaren-Installaties" style="color:#0a5fa8" rel="noopener">SCIOS – informatie voor eigenaren van installaties</a> · <a href="https://www.scios.nl/welcome/Risico-inspecties" style="color:#0a5fa8" rel="noopener">SCIOS – inspecties op brandrisico</a> · <a href="https://www.verzekeraars.nl/media/8199/preventiebrochure-pv-installaties.pdf" style="color:#0a5fa8" rel="noopener">Verbond van Verzekeraars – preventiebrochure PV-installaties</a> · <a href="https://www.stigas.nl/agroarbo/pdf/article/2808" style="color:#0a5fa8" rel="noopener">Stigas – arbocatalogus, magazijnstellingen</a>')]),
("sneeuw-ijzel-bedrijfspand-wie-moet-ruimen","Sneeuw en ijzel aan uw bedrijfspand: wie moet ruimen en wie is aansprakelijk?","Sneeuw of ijzel aan uw bedrijfspand of appartementsgebouw? Wie in Antwerpen en in Nederland moet ruimen, wie aansprakelijk is en wat u vastlegt.",
 [("Wie moet het voetpad voor een gebouw in Antwerpen ruimen?","In België regelt elke gemeente dit in haar politiereglement. In de stad Antwerpen staat het in de Code van politiereglementen (artikel 6). De plicht ligt bij de bewoner of gebruiker van het gebouw, voor het voetpad en de berm voor het pand. In een appartementsgebouw is dat de bewoner of gebruiker van het gelijkvloers; gebeurt het niet, dan heeft de vereniging van mede-eigenaars (VME) de plicht. Bij een leegstaand gebouw is het de eigenaar, bij een onbebouwd perceel de gebruiker of de eigenaar."),
  ("Wat moet u in Antwerpen precies doen?",'<ul class="chk" style="font-size:18px"><li>Bij ijzel maatregelen nemen over de volle breedte van het voetpad, zodat het verkeer veilig blijft, zonder de bestrating te beschadigen (art. 82).</li><li>Bij sneeuwval de sneeuw ruimen (art. 83 §1).</li><li>De sneeuw op de rand van het voetpad hopen, zodat goot en grachten vrij blijven, en de rand vrijhouden ter hoogte van onder meer opritten en oversteekplaatsen voor voetgangers (art. 83 §2).</li><li>In verkeersvrije straten, straten zonder voetpad en open winkelgalerijen gelden die regels over minstens 1,5 meter vanaf de gevel (art. 84).</li><li>Bij vriesweer is het verboden water op de openbare weg te gieten of te laten lopen (art. 81).</li></ul><p style="font-size:18px">Staat uw gebouw in een andere Vlaamse gemeente, kijk dan in het politiereglement van die gemeente: de regels lijken vaak op elkaar, maar kunnen verschillen.</p>'),
  ("En voor een bedrijfspand in Nederland?","In Nederland is er geen landelijke plicht om de stoep voor een winkel of bedrijfspand sneeuw- en ijsvrij te houden. Vroeger stond zo'n plicht in bijna elke gemeentelijke verordening (APV), maar veel gemeenten hebben die regel geschrapt. Sommige gemeenten verbieden wel om gladheid te veroorzaken. Controleer daarom de actuele APV van uw gemeente, bijvoorbeeld in Breda, Roosendaal of Bergen op Zoom."),
  ("Uw eigen terrein en de gemeenschappelijke delen","Voor uw eigen parking, toegangsweg, laadkade of ingang gaat het niet om het politiereglement, maar om aansprakelijkheid. Wie een terrein beheert en geen redelijke maatregelen neemt tegen een bekend gevaar zoals gladheid, kan aansprakelijk worden gesteld als iemand valt.</p><p style=\"font-size:18px\">Voor Nederlandse VvE's is dat duidelijk uitgewerkt. Een VvE beheert en onderhoudt de gemeenschappelijke gedeelten (art. 5:126 BW); centrale ingangen, galerijen en parkeergarages zijn dat meestal, maar de splitsingsakte is bepalend. In een zaak bij de Rechtbank Oost-Brabant viel een bewoner met de fiets op een gladde hellingbaan in de gemeenschappelijke parkeergarage. Fietsers moeten voorzichtig zijn, oordeelde de rechtbank, maar de VvE mocht er niet van uitgaan dat er niets zou gebeuren: zij had voorzorgen moeten nemen en werd aansprakelijk gehouden (ECLI:NL:RBOBR:2021:5993, op grond van art. 6:162 BW). Ook kan de bezitter van een gebouw of terrein aansprakelijk zijn als de opstal gevaarlijk glad is (art. 6:174 BW)."),
  ("Strooien en sneeuwruimen uitbesteden: wat legt u vast?",'Veel bedrijven, syndici en VvE\'s besteden strooien en sneeuwruimen uit. Dat haalt het werk van uw schouders, maar een goede regeling blijft uw verantwoordelijkheid. Leg daarom vooraf schriftelijk vast:</p><ul class="chk" style="font-size:18px"><li><b>Welke zones:</b> ingangen, voetpaden, parking, hellingen en laadkades, aangeduid op een plan.</li><li><b>Wanneer er wordt gestrooid:</b> bij welke weersverwachting of situatie, en wie beslist.</li><li><b>Tegen wanneer het klaar is:</b> bijvoorbeeld voor de opening van het gebouw of de start van de werkdag.</li><li><b>Hoe elke beurt wordt vastgelegd:</b> datum, tijdstip en zones. Zo kunt u later aantonen dat u maatregelen nam.</li><li><b>De prijs:</b> een vaste prijs per strooibeurt, eventueel met een seizoensprijs.</li><li><b>De periode:</b> veel aanbieders werken met een winterseizoen, bijvoorbeeld van 1 november tot 31 maart.</li></ul><p style="font-size:18px">In België geldt sinds 1 januari 2025 het nieuwe Boek 6 van het Burgerlijk Wetboek. Daardoor kan wie schade lijdt door een fout bij de uitvoering ook de onderaannemer die het werk deed rechtstreeks aanspreken (art. 6.3, §2), al kan die zich op contractuele bedingen beroepen. Duidelijke schriftelijke afspraken worden daardoor nog belangrijker.'),
  ("Checklist voor deze winter",'<ul class="chk" style="font-size:18px"><li>Weet u wie in uw gemeente het voetpad voor uw gebouw moet ruimen?</li><li>Zijn de gemeenschappelijke delen en uw eigen terrein in kaart gebracht?</li><li>Is er een besluit (algemene vergadering, ALV of directie) over wie strooit?</li><li>Liggen er afspraken op papier, met zones, tijden en registratie?</li><li>Is er strooizout of een strooiregeling klaar voor de eerste vorst?</li></ul>'),
  ("Winterdienst via Arena Facility",'Arena Facility regelt <a href="../sectoren/winterdienst.html" style="color:#0a5fa8">winterdienst en strooien</a> voor bedrijven, VME\'s en VvE\'s in de provincie Antwerpen en West-Brabant. Het werk wordt uitgevoerd door zelfstandige vakbedrijven die wij vooraf controleren op ondernemingsnummer, verzekering en attesten. U krijgt binnen één werkdag antwoord per mail, een vaste prijs zodra het vakbedrijf die bevestigt, en één factuur.</p><p style="font-size:16px;color:#5a6f84"><i>Dit artikel geeft algemene informatie en is geen juridisch advies. Regels kunnen per gemeente verschillen en veranderen; controleer de actuele tekst bij uw gemeente.</i></p><p style="font-size:15px;color:#5a6f84"><b>Bronnen</b> (geraadpleegd 25-12-2026): <a href="https://www.antwerpen.be/assets-proxy/f41dea01-ebfa-4f16-a9b9-28b7b3af3360" style="color:#0a5fa8" rel="noopener">Stad Antwerpen – Code van politiereglementen (gecoördineerde versie, gemeenteraad 29-06-2026), art. 6 en 81–84</a> · <a href="https://www.mkbservicedesk.nl/juridisch/aansprakelijkheid/moet-als-ondernemer-stoep-voor-winkel" style="color:#0a5fa8" rel="noopener">MKB Servicedesk – stoep sneeuwvrij houden</a> · <a href="https://www.brugrecht.nl/kennisbank/vve-recht/de-vve-bevindt-zich-op-glad-ijs/" style="color:#0a5fa8" rel="noopener">Brugrecht – De VvE bevindt zich op glad ijs</a> · <a href="https://cms.law/nl/bel/legal-updates/boek-6-van-het-burgerlijk-wetboek-over-buitencontractuele-aansprakelijkheid-impact-van-de-afschaffing-van-de-quasi-immuniteit-van-onderaannemers-v" style="color:#0a5fa8" rel="noopener">CMS – Boek 6 BW en onderaannemers</a>')]),
]
ART=[x for x in ART if x[0]!='kantoorverhuis-plannen']
REL={"schoonmaakfirma-kiezen":"kantoorschoonmaak","zonnepanelen-reinigen-hoe-vaak":"zonnepanelen-reinigen","opleveringsschoonmaak-checklist":"opleveringsschoonmaak","kantoorschoonmaak-hoe-vaak":"kantoorschoonmaak","kantoorverhuis-plannen":"verhuis-ontruiming","ramen-wassen-bedrijf-hoe-vaak":"glazenwassen"}
SD={x[0]:x for x in S}
SREL={"sneeuw-ijzel-bedrijfspand-wie-moet-ruimen":"winterdienst","keuringen-bedrijf-scope-8-10-12-stellingen":"keuringen-inspecties"}
def relbox(slug):
    s2,t2,d2,*_=SD[REL[slug]]
    return f'<aside style="margin-top:40px;padding:22px 24px;background:#eef6fd;border-radius:16px;display:flex;gap:16px;align-items:flex-start">{ico(s2)}<div><p style="margin:0 0 4px;font-weight:600;color:#0a2540">Gerelateerde dienst: {t2}</p><p style="margin:0 0 8px">{d2}</p><a href="../diensten/{s2}.html" style="color:#0a5fa8;font-weight:600">Meer over {t2.lower()} →</a></div></aside>'
# own short FAQ per article (else the first three sections are used)
KFAQ={'zonnepanelen-reinigen-hoe-vaak':[('Moet je zonnepanelen elk jaar schoonmaken?', 'Meestal niet. Op een schuin dak spoelt regen het meeste vuil weg. Op een plat dak is het goed om de panelen elk jaar te controleren en te reinigen als er vuil blijft liggen.'), ('Hoeveel verlies geven vuile zonnepanelen?', 'De Consumentenbond schat het verlies in Nederland op 2 tot 4 procent per jaar als u niet reinigt. Bij veel stof, industrie of vogels kan het meer zijn.'), ('Mag je zonnepanelen met een hogedrukreiniger schoonmaken?', 'Nee. De Consumentenbond raadt hogedruk, schurende borstels en schoonmaakmiddelen af, omdat ze de vuilwerende laag kunnen beschadigen.'), ('Wanneer kunt u zonnepanelen het best laten reinigen?', 'In het voorjaar, liefst vóór april. Tussen april en oktober wekken de panelen de meeste stroom op.')],
'keuringen-bedrijf-scope-8-10-12-stellingen':[('Is een NEN 3140-keuring verplicht of niet?', 'Keuren is verplicht volgens artikel 7.4a van het Arbobesluit. De norm NEN 3140 zelf is geen wet, maar de gebruikelijke manier om te laten zien dat elektrisch materieel veilig is.'), ('Om de hoeveel jaar is een NEN 3140-keuring nodig?', 'De wet noemt geen vaste termijn. Voor apparaten en gereedschap geldt één keer per jaar als veilig. Voor de vaste installatie gebruikt het Rijksvastgoedbedrijf 3, 4, 5 of 6 jaar voor zijn eigen gebouwen.'), ('Is Scope 10 verplicht?', 'Niet door de wet. Veel verzekeraars eisen een Scope 10-inspectie wel in de brandpolis. Kijk in uw polis welke scope en welke termijn er staan.'), ('Wie mag een NEN 3140-keuring uitvoeren?', 'Een deskundig persoon of bedrijf. Dat kan een onafhankelijk keuringsbedrijf zijn, de onderhoudsdienst van de leverancier of uw eigen technische dienst. Een Scope 8-inspectie wordt gedaan door een gecertificeerd inspectiebedrijf.'), ('Hoe vaak moeten magazijnstellingen gekeurd worden?', 'Na installatie (vóór het eerste gebruik) en na elke verplaatsing is een keuring verplicht (Arbobesluit art. 7.4a). De norm NEN-EN 15635 vraagt daarnaast minstens jaarlijks een inspectie door een deskundige. Ook na een verbouwing is een nieuwe keuring nodig.')]}
MOD={'zonnepanelen-reinigen-hoe-vaak':'2026-12-27','keuringen-bedrijf-scope-8-10-12-stellingen':'2026-12-26'}
for slug,t,d,parts in ART:
    body=''.join(f'<h2 style="font-size:28px;margin-top:36px">{h}</h2>'+(p if p.startswith(('<ul','<ol')) else f'<p style="font-size:18px">{p}</p>') for h,p in parts)
    b=f'''<section class="hero"><div class="w"><p class="crumb"><a href="../index.html">Home</a> › <a href="index.html">Kennisbank</a> › {t}</p><h1>{t}</h1><p class="lead">{d}</p></div></section>
<section class="light"><div class="w" style="max-width:820px">{body}{relbox(slug) if slug in REL else ''}<p style="margin-top:32px"><a class="btn" href="../index.html#offerte">Vaste prijs aanvragen</a></p></div></section>'''
    b=b.replace('<p style="font-size:18px"></p>','')
    page(f'kennisbank/{slug}.html',f'{t} – Arena Facility',d,b,'../')
    art_ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Article","headline":t,"description":d,"author":{"@type":"Organization","name":"Arena Facility"},"datePublished":{"kantoorverhuis-plannen":"2026-12-24","ramen-wassen-bedrijf-hoe-vaak":"2026-12-24","keuringen-bedrijf-scope-8-10-12-stellingen":"2026-12-24","sneeuw-ijzel-bedrijfspand-wie-moet-ruimen":"2026-12-25"}.get(slug,"2026-12-23"),**({"dateModified":MOD[slug]} if slug in MOD else {})},ensure_ascii=False)+'</script>'
    inject(f'kennisbank/{slug}.html',KFAQ.get(slug) or [(h,re.sub(r'<[^>]+>','',p.replace('</li>',' ').replace('</p>',' ')).strip()) for h,p in parts[:3]],art_ld)
cards='\n'.join(f'<a class="card" href="{s}.html"><h3>{t}</h3><p>{d}</p><span>Lees meer →</span></a>' for s,t,d,_ in ART)
page('kennisbank/index.html','Kennisbank schoonmaak en facility – Arena Facility','Praktische gidsen over kantoorschoonmaak, glazenwassen, opleveringsschoonmaak, zonnepanelen reinigen, keuringen en een schoonmaakfirma kiezen.',f'<section class="hero"><div class="w"><h1>Kennisbank</h1><p class="lead">Praktische antwoorden op vragen over schoonmaak en onderhoud van bedrijfsgebouwen.</p></div></section><section class="light"><div class="w"><div class="grid">{cards}</div></div></section>','../')
# ---------- Sector pages + Dutch cities ----------
os.makedirs(OUT+'/sectoren',exist_ok=True)
# Sector-specific deep blocks (25 Dec 2026: winterdienst from Marketing landing text, brief 1)
STITLE={'winterdienst':'Strooidienst en sneeuwruimen voor bedrijven en VME’s – Antwerpen en West-Brabant | Arena Facility'}
SDESC={'winterdienst':'Strooien en sneeuwruimen van uw parking, toegangen, voetpad en laadkade. Vaste prijs per beurt. Antwoord per e-mail binnen één werkdag. Eén factuur.'}
SLD={'winterdienst':'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Service","name":"Winterdienst: strooien en sneeuwruimen voor bedrijven en VME’s","serviceType":"Strooidienst en sneeuwruimen","provider":{"@type":"Organization","name":"Arena Facility","url":DOMAIN,"email":EMAIL},"areaServed":[{"@type":"AdministrativeArea","name":"Provincie Antwerpen"},{"@type":"AdministrativeArea","name":"West-Brabant"}],"url":DOMAIN+"/sectoren/winterdienst.html"},ensure_ascii=False)+'</script>'}
SX={'winterdienst':'''<section><div class="w two"><div><h2 style="font-size:clamp(24px,2.6vw,34px)">Voor wie</h2><ul class="chk"><li>Syndici en VME’s: inkom, voetpad langs het gebouw, in- en uitrit van de parkeergarage</li><li>Kantoren en bedrijven, ook op een bedrijventerrein</li><li>Winkels en handelszaken met een eigen parking</li><li>Magazijnen en bedrijven met laadkades</li></ul><h2 style="margin-top:36px;font-size:clamp(24px,2.6vw,34px)">Zo werkt de prijs</h2><p style="font-size:17px">U kiest zelf: een vaste prijs per strooibeurt of ruimbeurt, of een vaste prijs voor het seizoen, voor de periode die u kiest. Werk dat niet in de opdracht staat, voeren we alleen uit na uw schriftelijk akkoord, ook tegen een vaste prijs.</p></div><div><h2 style="font-size:clamp(24px,2.6vw,34px)">Wat we vooraf schriftelijk vastleggen</h2><ul class="chk"><li>De zones, aangeduid op een plan of foto</li><li>Wanneer er uitgevoerd wordt, bijvoorbeeld bij een gladheidswaarschuwing of vanaf een sneeuwlaag die u bepaalt</li><li>Tegen wanneer de zones klaar moeten zijn</li><li>Hoe u na elke beurt een bevestiging krijgt (datum, uur en zones)</li></ul><p style="font-size:17px">Alleen wat de uitvoerende partner vooraf schriftelijk bevestigt, komt in uw opdracht. Wie moet ruimen en wie aansprakelijk is, leest u in ons artikel <a href="../kennisbank/sneeuw-ijzel-bedrijfspand-wie-moet-ruimen.html" style="color:#f5a524">sneeuw en ijzel aan uw bedrijfspand</a>.</p><h2 style="margin-top:36px;font-size:clamp(24px,2.6vw,34px)">Wie het werk uitvoert</h2><p style="font-size:17px">Het werk wordt uitgevoerd door zelfstandige vakbedrijven in onderaanneming, onder hun eigen leiding. Wij controleren hen vooraf op ondernemingsnummer, verzekering en attesten. Arena Facility plant, volgt op en blijft uw enige aanspreekpunt.</p></div></div></section>'''}
# 25 Dec 2026: keuringen-inspecties, Belgian block (Marketing brief 3)
STITLE['keuringen-inspecties']='Keuringen voor bedrijven: AREI, noodverlichting, NEN 3140 en scope 10 – België en Nederland | Arena Facility'
SDESC['keuringen-inspecties']='Periodieke AREI-keuring, noodverlichting, brandblussers, NEN 3140, scope 8/10/12 en magazijnstellingen, door een erkend of gecertificeerd keuringsbedrijf. Vaste prijs per e-mail, één factuur.'
SLD['keuringen-inspecties']='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Service","name":"Keuringen en inspecties voor bedrijven","serviceType":"Periodieke keuring van elektrische installaties, noodverlichting, brandblussers en magazijnstellingen","provider":{"@type":"Organization","name":"Arena Facility","url":DOMAIN,"email":EMAIL},"areaServed":[{"@type":"Country","name":"België"},{"@type":"Country","name":"Nederland"}],"url":DOMAIN+"/sectoren/keuringen-inspecties.html"},ensure_ascii=False)+'</script>'
SX['keuringen-inspecties']='''<section><div class="w two"><div><h2 style="font-size:clamp(24px,2.6vw,34px)">Keuringen in België: wat moet en hoe vaak</h2><ul class="chk"><li><b>Elektrische installatie (AREI):</b> een laagspanningsinstallatie op een arbeidsplaats om de vijf jaar, een hoogspanningsinstallatie elk jaar, en opnieuw na een ingrijpende wijziging of uitbreiding. Altijd door een erkend controleorganisme.</li><li><b>Gemeenschappelijke delen</b> van een appartementsgebouw (inkom, trappenhuis, kelder) gelden als niet-huishoudelijk: ook om de vijf jaar. Een terugkerende taak voor syndici en VME’s.</li><li><b>Noodverlichting:</b> regelmatig nazien volgens de instructies van de fabrikant, door een bevoegd persoon; werking en autonomie worden in de praktijk jaarlijks gecontroleerd.</li><li><b>Brandblussers:</b> minstens jaarlijks nazicht door een bevoegd persoon, met de datum in het brandpreventiedossier.</li></ul><p style="font-size:15px;opacity:.85">Algemene informatie, geen juridisch advies. Bronnen: <a href="https://werk.belgie.be/nl/themas/welzijn-op-het-werk/arbeidsplaatsen/elektrische-installaties-en-arei" style="color:#f5a524" rel="noopener">FOD WASO – elektrische installaties en AREI</a>, <a href="https://economie.fgov.be/en/themes/energy/sources-and-carriers-energy/electricity/safety-and-control-electrical/recognised-control-bodies" style="color:#f5a524" rel="noopener">FOD Economie – erkende controleorganismen</a>, <a href="https://werk.belgie.be/nl/themas/welzijn-op-het-werk/arbeidsplaatsen/brandpreventie-op-de-arbeidsplaatsen/toelichting-bij" style="color:#f5a524" rel="noopener">FOD WASO – brandpreventie op de arbeidsplaatsen</a>, <a href="https://www.kiwa.com/be/nl-be/diensten/inspectie/controle-van-noodverlichting/" style="color:#f5a524" rel="noopener">Kiwa België – controle van noodverlichting</a> (geraadpleegd december 2026).</p></div><div><h2 style="font-size:clamp(24px,2.6vw,34px)">Wat u klaarlegt voor de AREI-keuring</h2><ul class="chk"><li>Het eendraadschema en het situatieschema van de installatie</li><li>Het vorige keuringsverslag, met de vervaldatum</li><li>Vrije toegang tot alle verdeelborden en lokalen op de dag van de keuring</li></ul><h2 style="margin-top:36px;font-size:clamp(24px,2.6vw,34px)">Wat u ons per e-mail stuurt</h2><p style="font-size:17px">Het adres, het type pand (kantoor, winkel, magazijn, gemeenschappelijke delen), welke keuringen u nodig hebt en de datum van het laatste verslag. U krijgt binnen één werkdag antwoord per mail. De vaste prijs volgt zodra het vakbedrijf die bevestigt. Het verslag komt rechtstreeks van het erkende of gecertificeerde keuringsbedrijf; vastgestelde gebreken laten we alleen herstellen na uw schriftelijk akkoord, ook tegen een vaste prijs.</p><h2 style="margin-top:36px;font-size:clamp(24px,2.6vw,34px)">In Nederland</h2><p style="font-size:17px">Daar gelden NEN 3140 en de SCIOS-scopes 8, 10 en 12, vaak op vraag van de verzekeraar. Lees het verschil in ons artikel <a href="../kennisbank/keuringen-bedrijf-scope-8-10-12-stellingen.html" style="color:#f5a524">keuringen scope 8, 10, 12 en magazijnstellingen</a>.</p></div></div></section>'''
for s,t,d,intro,doen,ex,req,fq,ic in SEC:
    tt=t.replace('&amp;','&')
    li=''.join(f'<li>{x}</li>' for x in doen)
    exh=''.join(f'<div><b>Voorbeeld van een opdracht</b>{x}</div>' for x in ex)
    rq=''.join(f'<li>{x}</li>' for x in req)
    others=''.join(f'<a class="card sec" href="{s2}.html">{secico(ic2)}<h3>{t2}</h3><span>Bekijk →</span></a>' for s2,t2,*_,ic2 in SEC if s2!=s)
    rel=''
    if s=='schoonmaak-facility':
        rel='<section class="light" style="padding-top:0"><div class="w"><h2>Onze facilitaire diensten</h2><div class="grid">'+''.join(f'<a class="card" href="../diensten/{s2}.html">{ico(s2)}<h3>{t2}</h3><p>{d2}</p><span>Meer →</span></a>' for s2,t2,d2,*_ in S)+'</div></div></section>'
    b=f'''<section class="hero"><div class="w two" style="align-items:center"><div><p class="crumb"><a href="../index.html">Home</a> › <a href="index.html">Sectoren</a> › {t}</p>
<p class="kick">Sector · Projecten voor bedrijven in België en Nederland</p><h1>{t}</h1><p class="lead">{intro}</p>
<p style="display:flex;flex-wrap:wrap;gap:14px;margin-top:28px"><a class="btn" href="#offerte">Stuur uw project</a><a class="btn2" href="#werkwijze">Zo werkt het</a></p><ul class="trust"><li>Vaste prijs per mail</li><li>Partners die wij vooraf controleren</li><li>Eén factuur</li></ul></div>
<div style="display:flex;justify-content:center"><div class="secic" style="width:200px;height:200px;border-radius:44px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 14px rgba(143,211,255,.12),0 0 0 30px rgba(143,211,255,.06)"><svg viewBox="0 0 48 48" width="110" height="110" fill="none" stroke="#0a5fa8" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ic}</svg></div></div></div></section>
<section class="light"><div class="w two"><div><h2>Wat we uitvoeren</h2><ul class="chk">{li}</ul></div><div><h2>Hoe we partners selecteren</h2><p style="font-size:17px">Elk vakbedrijf of elke zelfstandige wordt vooraf gecontroleerd. Voor deze sector vragen we minstens:</p><ul class="chk">{rq}</ul></div></div></section>{rel}{SX.get(s,'')}
<section><div class="w"><h2>Typische opdrachten</h2><p class="lead">Enkele voorbeelden van het soort opdrachten dat we in deze sector aannemen, als eenmalig project of vast contract.</p><div class="ex">{exh}</div></div></section>
<section id="werkwijze" style="background:#0f3157"><div class="w"><h2>Zo werkt het</h2>{steps}</div></section>
<section id="offerte"><div class="w two"><div><h2>Stuur uw project: {t}</h2><p class="lead">Beschrijf kort wat er moet gebeuren, hoeveel, waar en vanaf wanneer. We antwoorden binnen één werkdag per mail. De vaste prijs volgt zodra het vakbedrijf die bevestigt.</p></div>{form('../',t)}</div></section>
<section class="light"><div class="w"><h2>Andere sectoren</h2><div class="grid g4">{others}</div></div></section>'''
    page(f'sectoren/{s}.html',STITLE.get(s,f'{tt} – projecten voor bedrijven in België en Nederland | Arena Facility'),SDESC.get(s,f'{d} Vaste prijs per mail, partners die wij vooraf controleren, één factuur. België en Nederland.'),b,'../')
    inject(f'sectoren/{s}.html',fq+[GEN[2]],SLD.get(s,''))
b=f'''<section class="hero"><div class="w"><p class="crumb"><a href="../index.html">Home</a> › Sectoren</p><h1>Eén partner voor projecten in elke sector</h1><p class="lead">Arena Facility neemt uw project aan, kiest het juiste vakbedrijf, controleert het vooraf en blijft verantwoordelijk voor het resultaat. Voor een gerichte interventie, een terugkerend onderhoudscontract of een meerjarig raamcontract.</p><p style="margin-top:28px"><a class="btn" href="../index.html#offerte">Stuur uw project</a></p></div></section>
<section class="light"><div class="w"><div class="grid g3">{secgrid.replace('href="sectoren/','href="')}</div></div></section>
<section><div class="w"><h2>Zo werkt het</h2>{steps}</div></section>'''
page('sectoren/index.html','Sectoren – industrie, energie, techniek, keuringen, schoonmaak, groen, events en IT | Arena Facility','Arena Facility neemt projecten aan in industrie en logistiek, energie en zonnepanelen, techniek en elektro, keuringen en inspecties, schoonmaak, groen, events, IT en overheidsopdrachten in België en Nederland.',b,'../')
# local blocks for NL cities (sourced facts only; no office, team or clients claimed)
NLLOCAL={
"Breda":("Bedrijventerreinen in Breda",
 "<p style=\"font-size:18px\">Het bekendste werkgebied in Breda is Hazeldonk, ten zuiden van de stad langs de A16, direct aan de Belgische grens. Samen met het terrein Meer aan Belgische kant vormt Hazeldonk het Logistiek Centrum Hazeldonk-Meer, en de meeste bedrijven daar werken in transport en logistiek. Daarnaast zijn er onder meer de bedrijventerreinen Steenakker en Emer, met een mix van productie, groothandel en dienstverlening.</p>"
 "<p style=\"font-size:18px\">Op zulke terreinen gaat het vaak om het buitenterrein en de technische installaties: gladheidsbestrijding van laadkades, opstelplaatsen en vrachtwagenparkings (<a href=\"../sectoren/winterdienst.html\" style=\"color:#8fd3ff\">winterdienst</a>), de NEN 3140-inspectie van de elektrische installatie en een Scope 8-inspectie voor de verzekeraar (<a href=\"../kennisbank/keuringen-bedrijf-scope-8-10-12-stellingen.html\" style=\"color:#8fd3ff\">welke keuringen u nodig hebt</a>), de jaarlijkse inspectie van magazijnstellingen, en reiniging van hallen, gevels en zonnepanelen op grote daken (<a href=\"../sectoren/industrie-logistiek.html\" style=\"color:#8fd3ff\">industrie en logistiek</a>).</p>"
 "<p style=\"font-size:18px\">U mailt wat er moet gebeuren, waar en vanaf wanneer. Een Scope 8-inspectie doet altijd een SCIOS-gecertificeerd inspectiebedrijf; het rapport komt van dat bedrijf, wij plannen en coördineren.</p>",
 [("Werken jullie ook op Hazeldonk?","Ja. Voor bedrijven op Hazeldonk nemen we onder meer gladheidsbestrijding van kades en parkings, NEN 3140- en Scope 8-inspecties en reiniging van hallen en daken aan. U krijgt per mail een vaste prijs of een paar korte vragen."),
  ("Kan gladheidsbestrijding in Breda op afroep in plaats van met een seizoenscontract?","Ja, per strooibeurt of als seizoensprijs. We leggen vooraf schriftelijk vast welke zones behandeld worden, wanneer we uitrukken en tot welk uur het werk klaar is.")],
 '<a href="https://ruimtelijkeplannen.nl/documents/NL.IMRO.0758.BP2009062001-0501/t_NL.IMRO.0758.BP2009062001-0501_0002Gebiedsanalyse.pdf" rel="noopener" style="color:#8fd3ff">Gemeente Breda, bestemmingsplan Hazeldonk (gebiedsanalyse)</a>'),
"Roosendaal":("Bedrijventerreinen in Roosendaal",
 "<p style=\"font-size:18px\">Roosendaal heeft met Borchwerf een van de grotere logistieke bedrijventerreinen van West-Brabant. Borchwerf I ligt aan de noordkant van de stad tegen de A17. Borchwerf II is samen met de gemeente Halderberge ontwikkeld, ligt tussen Roosendaal en Oud-Gastel langs de spoorlijn naar Rotterdam en trok veel Europese distributiecentra aan. Daarnaast is er het gemengde bedrijventerrein Majoppeveld.</p>"
 "<p style=\"font-size:18px\">In een distributiecentrum draait alles om grote oppervlaktes die niet stil mogen vallen: reiniging van hallen, vloeren en sanitair, de jaarlijkse inspectie van magazijnstellingen volgens NEN-EN 15635, de NEN 3140- of Scope 8-inspectie van de elektrische installatie (<a href=\"../kennisbank/keuringen-bedrijf-scope-8-10-12-stellingen.html\" style=\"color:#8fd3ff\">overzicht van de keuringen</a>), gladheidsbestrijding van kades en parkings (<a href=\"../sectoren/winterdienst.html\" style=\"color:#8fd3ff\">winterdienst</a>) en zonnepanelen op grote daken (<a href=\"../sectoren/energie-zonnepanelen.html\" style=\"color:#8fd3ff\">energie en zonnepanelen</a>).</p>"
 "<p style=\"font-size:18px\">Die opdrachten kunnen in één planning, met één aanspreekpunt en één factuur. U mailt wat er moet gebeuren en krijgt een vaste prijs of de vragen die nog nodig zijn.</p>",
 [("Werken jullie op Borchwerf en Majoppeveld?","Ja. Voor bedrijven op Borchwerf I en II en op Majoppeveld nemen we onder meer reiniging, keuringen, gladheidsbestrijding en onderhoud aan, als eenmalige opdracht of als vast contract."),
  ("Kan de stellingkeuring van ons distributiecentrum samen met de NEN 3140-inspectie?","Ja, beide kunnen in één planning en op één factuur. De stellingkeuring doet een deskundige stelling-inspecteur volgens NEN-EN 15635, de NEN 3140- of Scope 8-inspectie een daarvoor gecertificeerd inspectiebedrijf. De rapporten komen van hen.")],
 '<a href="https://www.ruimtelijkeplannen.nl/documents/NL.IMRO.1674.2040BORCHWERFIIV-0501/t_NL.IMRO.1674.2040BORCHWERFIIV-0501.pdf" rel="noopener" style="color:#8fd3ff">Gemeente Roosendaal, bestemmingsplan Borchwerf II</a>'),
"Bergen op Zoom":("Bedrijventerreinen in Bergen op Zoom",
 "<p style=\"font-size:18px\">Het grootste werkgebied van Bergen op Zoom is TNP: de drie aaneengesloten bedrijventerreinen Theodorushaven, Noordland en De Poort, ten noordwesten van het centrum en aan het water. Volgens een studie voor de provincie Noord-Brabant staan er ca. 470 bedrijfspanden (2022), met chemie, voedingsmiddelen, groothandel en logistiek als grote sectoren.</p>"
 "<p style=\"font-size:18px\">In chemie en voedingsindustrie wegen veiligheid en hygiëne zwaar. Typische opdrachten zijn de NEN 3140-inspectie, noodverlichting en brandblussers (<a href=\"../sectoren/keuringen-inspecties.html\" style=\"color:#8fd3ff\">keuringen en inspecties</a>), industriële reiniging tijdens een geplande stilstand (<a href=\"../sectoren/industrie-logistiek.html\" style=\"color:#8fd3ff\">industrie en logistiek</a>), glas- en gevelreiniging van kantoren en hallen (<a href=\"../sectoren/werken-op-hoogte.html\" style=\"color:#8fd3ff\">werken op hoogte</a>) en gladheidsbestrijding van terreinen en kades (<a href=\"../sectoren/winterdienst.html\" style=\"color:#8fd3ff\">winterdienst</a>).</p>"
 "<p style=\"font-size:18px\">Voor werk op een chemische site vragen we vooraf welke veiligheidsregels, toegangseisen en certificaten (zoals VCA) daar gelden, en zoeken we een vakbedrijf dat daaraan voldoet. Lukt dat niet, dan zeggen we dat eerlijk.</p>",
 [("Werken jullie op Theodorushaven, Noordland en De Poort?","Ja. Voor bedrijven op het TNP-terrein nemen we onder meer keuringen, industriële reiniging, glas- en gevelreiniging en gladheidsbestrijding aan. U krijgt per mail een vaste prijs of een paar korte vragen."),
  ("Kunnen jullie reinigen tijdens een geplande stilstand?","Ja. Stuur ons de periode van de stilstand, welke installaties of ruimtes gereinigd moeten worden en de veiligheidsregels van de site. We antwoorden met een vaste prijs of de vragen die nog nodig zijn.")],
 '<a href="https://brabant.nl/publish/pages/2901/grote_oogst_bijlage_b_tnp_bergen_op_zoom.pdf" rel="noopener" style="color:#8fd3ff">Provincie Noord-Brabant / Sweco, Klimaatneutraal TNP (2022)</a>'),
}
NLDESC={"Breda":"Projecten voor bedrijven in Breda, op Hazeldonk, Steenakker en Emer: gladheidsbestrijding, NEN 3140- en Scope 8-inspecties, reiniging en onderhoud. Vaste prijs per mail, één factuur.",
"Roosendaal":"Projecten voor bedrijven in Roosendaal, op Borchwerf en Majoppeveld: reiniging van distributiecentra, stellingkeuring, NEN 3140, gladheidsbestrijding. Vaste prijs per mail, één factuur.",
"Bergen op Zoom":"Projecten voor bedrijven in Bergen op Zoom en op TNP (Theodorushaven, Noordland, De Poort): keuringen, industriële reiniging, gevels en winterdienst. Vaste prijs per mail, één factuur."}
def nllocal(c):
    if c not in NLLOCAL: return ''
    h,txt,_,src=NLLOCAL[c]
    return f'<section><div class="w" style="max-width:860px"><h2>{h}</h2>{txt}<p style="font-size:14px;opacity:.8">Bron: {src}, gelezen 25-12-2026.</p></div></section>'
for c in NLC:
    sl=cslug(c)
    li=''.join(f'<a class="card sec" href="../sectoren/{s}.html">{secico(ic)}<h3>{t} in {c}</h3><p>{d}</p><span>Meer info →</span></a>' for s,t,d,*_,ic in SEC)
    b=f'''<section class="hero"><div class="w"><p class="crumb"><a href="../index.html">Home</a> › Regio › {c}</p><h1>Projecten en facility voor bedrijven in {c}</h1>
<p class="lead">Arena Facility neemt projecten aan voor bedrijven en overheden in {c} en omgeving: industrie, energie en zonnepanelen, techniek, schoonmaak, groen, events en IT. Uitgevoerd door zelfstandige vakbedrijven die wij vooraf controleren op inschrijving en verzekering, met een vaste prijs per mail en één factuur.</p>
<p style="margin-top:28px"><a class="btn" href="#offerte">Stuur uw project in {c}</a></p></div></section>
<section class="light"><div class="w"><h2>Sectoren in {c}</h2><div class="grid g3">{li}</div></div></section>{nllocal(c)}
<section id="offerte"><div class="w two"><div><h2>Project in {c}</h2><p class="lead">Beschrijf kort wat u nodig hebt. We antwoorden binnen één werkdag per mail.</p></div>{form('../')}</div></section>'''
    page(f'regio/{sl}.html',f'Projecten voor bedrijven in {c}: techniek, schoonmaak en meer – Arena Facility',NLDESC.get(c,f'Projecten voor bedrijven in {c}: industrie, zonnepanelen, techniek, schoonmaak, groen, events en IT. Vaste prijs per mail, één factuur.'),b,'../')
    inject(f'regio/{sl}.html',[(f"Werkt Arena Facility in {c}?",f"Ja, we nemen projecten aan voor bedrijven en overheden in {c} en de omliggende gemeenten."),("Voert Arena Facility het werk zelf uit?","Arena Facility neemt de opdracht aan tegen een vaste prijs en laat ze uitvoeren door zelfstandige vakbedrijven die wij vooraf controleren. U hebt één aanspreekpunt en krijgt één factuur.")]+(NLLOCAL[c][2] if c in NLLOCAL else [])+[GEN[2]])

# ---------- Branches (client industries), Partner worden, Meldpunt, Kwaliteit & MVO ----------
BR=[
("industrie-chemie","Industrie &amp; chemie","Productiesites, chemie en procesindustrie: onderhoud, reiniging en keuringen zonder dat de productie stilvalt.",
 ["industrie-logistiek","techniek-elektro","keuringen-inspecties","werken-op-hoogte","energie-zonnepanelen"],
 ["Reiniging tijdens geplande stilstand","Technisch en elektromechanisch onderhoud","Keuringen voor verzekeraar en veiligheid","Refters, kleedkamers en kantoren op de site"]),
("logistiek-distributie","Logistiek &amp; distributie","Magazijnen en distributiecentra: vloeren, stellingen, poorten en zonnepanelen op grote daken.",
 ["industrie-logistiek","keuringen-inspecties","energie-zonnepanelen","winterdienst","wagenparkreiniging"],
 ["Magazijn- en vloerreiniging met machines","Jaarlijkse stellingkeuring (NEN-EN 15635)","Onderhoud van poorten en dockshelters","Reiniging van zonnepanelen op het dak"]),
("haven-maritiem","Haven &amp; maritiem","Bedrijven in en rond de havens van Antwerpen en Rotterdam: terminals, loodsen, kantoren en terreinen.",
 ["industrie-logistiek","werken-op-hoogte","groen-buitenruimte","winterdienst","techniek-elektro"],
 ["Loodsen, terminals en kantoren","Terreinen, parkings en groen","Technisch onderhoud op afroep","Werken volgens de veiligheidsregels van de site"]),
("overheid-onderwijs","Overheid &amp; onderwijs","Gemeenten, scholen en openbare gebouwen: raamcontracten en meerdere locaties met één aanspreekpunt.",
 ["overheid-grote-opdrachten","schoonmaak-facility","groen-buitenruimte","winterdienst","keuringen-inspecties"],
 ["Schoonmaak van scholen en administratieve gebouwen","Groenonderhoud van openbare terreinen","Raamcontracten over meerdere jaren","Rapportage en kwaliteitsopvolging"]),
("retail-horeca","Retail &amp; horeca","Winkels, ketens, restaurants en hotels: alles proper en in orde vóór de eerste klant.",
 ["schoonmaak-facility","techniek-elektro","winterdienst","events-beurzen","it-digitaal"],
 ["Schoonmaak vroeg of na sluitingstijd","Glazenwassen van etalages","Klein technisch onderhoud en verlichting","Meerdere vestigingen in één contract"]),
("kantoren-vastgoed","Kantoren &amp; vastgoed","Kantoorgebouwen, VME's en vastgoedbeheerders: één partner voor het hele gebouw.",
 ["schoonmaak-facility","werken-op-hoogte","groen-buitenruimte","keuringen-inspecties","wagenparkreiniging"],
 ["Dagelijkse kantoorschoonmaak","Gevels, ramen en groen","Elektrische keuringen en klein onderhoud","Opleveringsschoonmaak bij een nieuwe huurder"]),
]
os.makedirs(OUT+'/branches',exist_ok=True)
SECT={s:(t,d) for s,t,d,*_ in SEC}
brcards=''
for s,t,d,secs,items in BR:
    li=''.join(f'<li>{x}</li>' for x in items)
    pills=''.join(f'<a href="../sectoren/{x}.html">{SECT[x][0]}</a>' for x in secs)
    brcards+=f'<div class="card" id="{s}"><h3>{t}</h3><p>{d}</p><ul class="chk" style="font-size:16px;margin:6px 0">{li}</ul><div class="pills" style="margin-top:auto">{pills}</div></div>'
b=f'''<section class="hero"><div class="w"><p class="crumb"><a href="../index.html">Home</a> › Branches</p><p class="kick">Voor wie werken we</p><h1>Facilitaire en technische projecten per branche</h1><p class="lead">Elke branche heeft eigen regels, risico's en werkuren. Daarom stellen we per opdracht de specialisten samen die uw omgeving kennen, met één aanspreekpunt, één vaste prijs en één factuur.</p><p style="margin-top:28px"><a class="btn" href="../index.html#offerte">Stuur uw project</a></p></div></section>
<section class="light"><div class="w"><div class="grid">{brcards}</div></div></section>
<section><div class="w"><h2>Zo werkt het</h2>{steps}</div></section>'''
page('branches/index.html','Branches: industrie, logistiek, haven, overheid, retail en kantoren | Arena Facility','Facilitaire en technische projecten voor industrie en chemie, logistiek, havenbedrijven, overheid en onderwijs, retail en horeca, kantoren en vastgoed in België en Nederland.',b,'../')
inject('branches/index.html',[("Voor welke branches werkt Arena Facility?","Voor industrie en chemie, logistiek en distributie, haven- en maritieme bedrijven, overheid en onderwijs, retail en horeca, en kantoren en vastgoed, in België en Nederland."),("Kennen jullie de veiligheidsregels op industriële sites?","Ja. We zetten alleen partners in die de regels van uw site volgen, met VCA waar de site dat vraagt, en we spreken toegang en onthaal vooraf met u af."),GEN[2]])

PFORM=f'''<form action="https://formsubmit.co/{FORM_EMAIL}" method="POST">
<input type="hidden" name="_subject" value="Nieuwe partneraanmelding via arenafacility.nl"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="{DOMAIN}/bedankt-partner.html"><input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<label>Bedrijfsnaam<input name="bedrijf" required autocomplete="organization"></label>
<label>Uw naam<input name="naam" required autocomplete="name"></label>
<label>E-mailadres<input type="email" name="email" required autocomplete="email"></label>
<div class="frow"><label>Land<select name="land"><option>België</option><option>Nederland</option></select></label>
<label>Ondernemingsnummer (KBO/KvK)<input name="ondernemingsnummer" required></label></div>
<label>Vakgebied<select name="vakgebied">{''.join(f'<option>{t}</option>' for _,t,*_ in SEC)}<option>Iets anders</option></select></label>
<label>Regio's waar u werkt<input name="regio" placeholder="bv. provincie Antwerpen, West-Brabant" required></label>
<div class="frow"><label>Aantal vakmensen<select name="team"><option>Alleen ikzelf</option><option>2 – 5</option><option>6 – 20</option><option>Meer dan 20</option></select></label>
<label>Verzekering BA/AVB<select name="verzekering"><option>Ja, geldig</option><option>Nee / in aanvraag</option></select></label></div>
<label>Attesten en erkenningen<input name="attesten" placeholder="bv. VCA, erkend installateur, SCIOS scope 10"></label>
<label>Korte voorstelling<textarea name="bericht" rows="4" placeholder="Wat doet u, met welk materiaal, en wanneer bent u beschikbaar?"></textarea></label>
<button class="btn" type="submit">Aanmelden als partner</button>
<p style="margin:0;font-size:14px;color:#33506b">We antwoorden binnen één werkdag per mail. We vragen nooit uw wachtwoorden of bankgegevens via dit formulier.</p></form>'''
b=f'''<section class="hero"><div class="w two" style="align-items:center"><div><p class="crumb"><a href="index.html">Home</a> › Partner worden</p><p class="kick">Voor zelfstandigen en vakbedrijven</p><h1>Word partner van Arena Facility</h1><p class="lead">Wij zoeken de opdrachten, maken de prijsafspraken en doen de opvolging met de klant. U doet waar u goed in bent: het vakwerk. Voor zelfstandigen en kleine vakbedrijven in België en Nederland, in alle sectoren op onze website.</p><ul class="trust"><li>Duidelijke opdracht vooraf</li><li>Vaste prijs per opdracht</li><li>Geen acquisitie nodig</li></ul><p style="margin-top:28px"><a class="btn" href="#aanmelden">Meld u aan</a></p></div>
<div><div class="after" style="margin-top:0"><h3>Zo werkt samenwerken</h3><ol><li><b>Aanmelden</b> met dit formulier.</li><li><b>Controle:</b> ondernemingsnummer, verzekering en attesten (eenmalig, en opnieuw bij vervaldatum).</li><li><b>Opdracht per mail:</b> een werkfiche met adres, datum, taken en vaste prijs. U kiest of u ze aanneemt.</li><li><b>Uitvoering</b> zelfstandig, met eigen materiaal en planning.</li><li><b>Factuur aan Arena Facility</b> na uitvoering.</li></ol></div></div></div></section>
<section class="light"><div class="w two"><div><h2>Wat we van partners vragen</h2><ul class="chk"><li>Een actief ondernemingsnummer (KBO of KvK) en zelfstandig werken met eigen materiaal</li><li>Een geldige verzekering burgerlijke aansprakelijkheid</li><li>De attesten die het werk vraagt (bijvoorbeeld VCA, erkend installateur, SCIOS-certificering)</li><li>In orde met sociale en fiscale verplichtingen</li><li>Betrouwbaar, op tijd en met oog voor kwaliteit en veiligheid</li></ul></div><div><h2>Wat u van ons krijgt</h2><ul class="chk"><li>Opdrachten zonder dat u zelf klanten moet zoeken</li><li>Een duidelijke werkfiche en vaste prijs vóór u start</li><li>Eén aanspreekpunt per mail</li><li>Geen exclusiviteit: u blijft vrij om voor andere klanten te werken</li><li>Opdrachten in uw eigen regio en vakgebied</li></ul></div></div></section>
<section id="aanmelden"><div class="w two"><div><h2>Aanmelden als partner</h2><p class="lead">Vul het formulier in. We bekijken uw gegevens en mailen u binnen één werkdag. Documenten zoals uw verzekeringsattest kunt u daarna naar <a href="mailto:{EMAIL}">{EMAIL}</a> sturen.</p></div>
{PFORM}</div></section>'''
page('partner-worden.html','Partner worden: opdrachten voor zelfstandigen en vakbedrijven | Arena Facility','Zelfstandige vakman of klein vakbedrijf in België of Nederland? Krijg opdrachten in industrie, energie, techniek, keuringen, schoonmaak, groen, events of IT, met een vaste prijs per opdracht.',b)
inject('partner-worden.html',[("Moet ik exclusief voor Arena Facility werken?","Nee. U blijft een zelfstandige onderneming met eigen klanten, materiaal en planning. Per opdracht beslist u of u ze aanneemt."),("Hoe word ik betaald?","Per uitgevoerde opdracht aan de vooraf afgesproken vaste prijs. U factureert Arena Facility; de betalingstermijn staat in de opdracht."),("Welke documenten heb ik nodig?","Een actief ondernemingsnummer, een geldig attest van uw aansprakelijkheidsverzekering en de attesten die het werk vraagt, zoals VCA of een erkenning als installateur.")])
page('bedankt-partner.html','Bedankt – Arena Facility','Uw aanmelding is goed ontvangen.','<section class="hero"><div class="w"><h1>Bedankt, uw aanmelding is ontvangen.</h1><p class="lead">We bekijken uw gegevens en mailen u binnen één werkdag. Houd uw verzekeringsattest en eventuele attesten (VCA, erkenningen) klaar.</p><p style="margin-top:28px"><a class="btn2" href="index.html">Terug naar de homepagina</a></p></div></section>')

MFORM=f'''<form action="https://formsubmit.co/{FORM_EMAIL}" method="POST">
<input type="hidden" name="_subject" value="Melding klant via arenafacility.nl"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="{DOMAIN}/bedankt.html?m=1"><input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<label>Bedrijfsnaam<input name="bedrijf" required autocomplete="organization"></label>
<label>Uw naam<input name="naam" required autocomplete="name"></label>
<label>E-mailadres<input type="email" name="email" required autocomplete="email"></label>
<div class="frow"><label>Soort melding<select name="soort"><option>Opmerking over uitgevoerd werk</option><option>Extra opdracht of wijziging</option><option>Vraag over planning</option><option>Vraag over factuur</option><option>Iets anders</option></select></label>
<label>Dringend?<select name="dringend" aria-describedby="dringend-uitleg"><option>Normaal</option><option>Dringend</option></select></label></div>
<p id="dringend-uitleg" style="margin:-4px 0 14px;font-size:14px;color:#55606e">Dringend = gevaar, schade of werk dat stilligt. Bij direct gevaar voor personen belt u eerst 112.</p>
<label>Adres / locatie<input name="locatie" required></label>
<label>Uw melding<textarea name="bericht" rows="5" required placeholder="Wat is er gebeurd of wat hebt u nodig? Foto's kunt u daarna mailen."></textarea></label>
<button class="btn" type="submit">Melding versturen</button>
<p style="margin-top:12px;font-size:14px;color:#55606e">We gebruiken uw gegevens alleen om uw melding af te handelen. Meer leest u in onze <a href="privacy.html" style="color:#0a5fa8">privacyverklaring</a>.</p></form>'''
b=f'''<section class="hero"><div class="w two" style="align-items:center"><div><p class="crumb"><a href="index.html">Home</a> › Meldpunt</p><p class="kick">Voor klanten</p><h1>Meldpunt: opmerking, wijziging of extra opdracht</h1><p class="lead">Is er iets niet in orde, wilt u iets wijzigen of hebt u een extra opdracht? Meld het hier. Elke melding krijgt een opvolging tot ze afgehandeld is.</p></div>
<div class="after" style="margin-top:0"><h3>Onze afspraken</h3><ol><li><b>Binnen één werkdag antwoord</b> per mail.</li><li><b>Binnen 48 uur hersteld</b> als het uitgevoerde werk niet in orde is, zonder extra kosten. Lukt dat niet door weer of materiaal, dan krijgt u meteen een vaste datum.</li><li><b>Extra opdrachten</b> krijgen eerst een vaste prijs per mail.</li></ol></div></div></section>
<section id="melding"><div class="w two"><div><h2>Melding doorgeven</h2><p class="lead">U kunt ook altijd mailen naar <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>
{MFORM}</div></section>'''
page('meldpunt.html','Meldpunt voor klanten – Arena Facility','Opmerking over uitgevoerd werk, wijziging of extra opdracht? Meld het online: antwoord binnen één werkdag, herstel binnen 48 uur.',b)

KW=[("Alleen gecontroleerde partners","Elke partner wordt vooraf gecontroleerd: actief ondernemingsnummer, geldige aansprakelijkheidsverzekering, de nodige attesten en, waar dat geldt, sociale en fiscale verplichtingen in orde. Vervaldata houden we bij."),
("Werk volgens de wet","We nemen een duidelijk omschreven opdracht aan tegen een vaste prijs en blijven verantwoordelijk voor het resultaat. We stellen geen personeel ter beschikking en werken niet met zwartwerk of schijnzelfstandigheid."),
("Veiligheid eerst","Op industriële sites volgen we de veiligheidsregels van de klant. Waar de site VCA vraagt, werken alleen partners met een geldig attest. Elektrische en technische werken gebeuren door vakbedrijven met de wettelijk vereiste erkenning voor dat werk, zoals een erkend controleorganisme voor AREI-keuringen."),
("Kwaliteit die we opvolgen","Elke opdracht heeft een werkfiche met een checklist. Opmerkingen beantwoorden wij binnen één werkdag. Wat niet in orde is, laten wij binnen 48 uur herstellen; lukt dat niet door weer of materiaal, dan krijgt u meteen een vaste datum."),
("Minder water, minder kilometers","We geven de voorkeur aan zuinig watergebruik en partners uit de regio, zodat er minder kilometers gereden worden."),
("Eerlijk voor partners","Partners krijgen vooraf een duidelijke opdracht en vaste prijs, en worden betaald volgens de afgesproken termijn."),
("Privacy en vertrouwelijkheid","We verwerken alleen de gegevens die nodig zijn voor de opdracht, volgens de GDPR. Raakt uw opdracht vertrouwelijke informatie, dan leggen wij geheimhouding schriftelijk vast met de partner."),
("Transparant","Eén aanspreekpunt, één vaste prijs vooraf en één factuur. Geen verborgen kosten en geen lange contracten.")]
kwc=''.join(f'<div class="card"><h3>{h}</h3><p>{t}</p></div>' for h,t in KW)
b=f'''<section class="hero"><div class="w"><p class="crumb"><a href="index.html">Home</a> › Kwaliteit &amp; MVO</p><p class="kick">Onze engagementen</p><h1>Kwaliteit, veiligheid en maatschappelijk verantwoord ondernemen</h1><p class="lead">Acht afspraken waar u ons op mag aanspreken, voor elke opdracht en elke partner.</p><p style="margin-top:14px">Arena Facility is een nieuw bedrijf (in oprichting). Deze werkwijze geldt voor elke opdracht, vanaf de eerste.</p></div></section>
<section class="light"><div class="w"><div class="grid">{kwc}</div><p style="margin-top:32px"><a class="btn" href="index.html#offerte">Stuur uw project</a> &nbsp; <a href="meldpunt.html" style="color:#0a5fa8;font-weight:600">Naar het meldpunt →</a></p></div></section>'''
page('kwaliteit.html','Kwaliteit en MVO – onze engagementen | Arena Facility','Partners die wij vooraf controleren op ondernemingsnummer, verzekering en attesten, werken volgens de wet, veiligheid, kwaliteitsopvolging binnen één werkdag en transparantie: de engagementen van Arena Facility.',b)

# nav + footer link to kennisbank on all pages, home region links all cities
import glob
AFTER='<div class="after"><h3>Wat gebeurt er na uw aanvraag?</h3><ol><li><b>Binnen één werkdag antwoord</b> per mail, eventueel met een paar korte vragen.</li><li><b>Vaste prijs per mail:</b> een duidelijke offerte, vrijblijvend en zonder lang contract. Meerwerk alleen na uw schriftelijke akkoord.</li><li><b>Uitvoering en één factuur:</b> na uw akkoord plannen wij het werk met een zelfstandig vakbedrijf dat wij vooraf controleren; u krijgt één factuur van Arena Facility.</li></ol></div>'
for f in glob.glob(OUT+'/**/*.html',recursive=True):
    h=open(f).read()
    root='../' if '/diensten/' in f or '/regio/' in f or '/kennisbank/' in f or '/sectoren/' in f or '/branches/' in f or '/tools/' in f else ''
    if 'index.html">Kennisbank</a><a class="btn"' not in h:
        h=h.replace('">Regio</a>',f'">Regio</a><a href="{root}kennisbank/index.html">Kennisbank</a>',1)
    if AFTER not in h:
        h=h.replace('</div><form action=',AFTER+'</div><form action=',1)
        h=h.replace('<p class="lead">We antwoorden binnen één werkdag per mail.</p><p><a class="btn2"',AFTER.replace('na uw aanvraag','nu')+'<p style="margin-top:28px"><a class="btn2"',1)
    if '/diensten/' in f and 'id="kbrel"' not in h:
        sv=os.path.basename(f)[:-5]
        arts=[(a,t) for a,t,_d,_p in ART if REL.get(a)==sv]
        if arts:
            h=h.replace('<section class="light"><div class="w"><h2>Veelgestelde vragen</h2>','<section class="light" id="kbrel" style="padding-bottom:0"><div class="w"><p style="margin:0;font-size:17px"><b>Lees ook in de kennisbank:</b> '+' · '.join(f'<a href="../kennisbank/{a}.html" style="color:#0a5fa8">{t}</a>' for a,t in arts)+'</p></div></section><section class="light"><div class="w"><h2>Veelgestelde vragen</h2>',1)
    if '/sectoren/' in f and 'id="kbrel"' not in h:
        sv=os.path.basename(f)[:-5]
        arts=[(a,t) for a,t,_d,_p in ART if SREL.get(a)==sv or (sv in ('techniek-elektro','industrie-logistiek') and a.startswith('keuringen-'))]
        if arts:
            h=h.replace('<section class="light"><div class="w"><h2>Veelgestelde vragen</h2>','<section class="light" id="kbrel" style="padding-bottom:0"><div class="w"><p style="margin:0;font-size:17px"><b>Lees ook in de kennisbank:</b> '+' · '.join(f'<a href="../kennisbank/{a}.html" style="color:#0a5fa8">{t}</a>' for a,t in arts)+'</p></div></section><section class="light"><div class="w"><h2>Veelgestelde vragen</h2>',1)
    if f.endswith('/bedankt.html'):
        h=re.sub(r'<a class="btn stick"[^>]*>[^<]*</a>','',h)
    elif 'id="offerte"' in h and 'stickhide' not in h:
        h=h.replace('</body>','<script id="stickhide">(function(){var s=document.querySelector(".stick"),o=document.getElementById("offerte");if(s&&o&&"IntersectionObserver"in window)new IntersectionObserver(function(e){s.style.display=e[0].isIntersecting?"none":""}).observe(o)})()</script></body>',1)
    open(f,'w').write(h)
urls=['']+[f'diensten/{s}.html' for s,*_ in S]+[f'regio/{c.lower()}.html' for c in CITIES2]+['kennisbank/index.html']+[f'kennisbank/{s}.html' for s,*_ in ART]+['privacy.html']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOMAIN}/{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls)+'</urlset>\n')
with open(OUT+'/llms.txt','a') as fh:
    fh.write(''.join(f"- [{c}]({DOMAIN}/regio/{c.lower()}.html)\n" for c in EXTRA)+"\n## Kennisbank\n"+''.join(f"- [{t}]({DOMAIN}/kennisbank/{s}.html): {d}\n" for s,t,d,_ in ART))

# IndexNow key (Bing, Yandex, Seznam, Naver; used by ChatGPT/Copilot search). Do not change the key.
INDEXNOW_KEY='522889e0879b47bbb0aa6c5e96d277e6'
open(OUT+'/'+INDEXNOW_KEY+'.txt','w').write(INDEXNOW_KEY)

# Language selector script (Google Translate proxy, all pages)
open(OUT+'/lang.js','w').write(r'''function setLang(l){var p=location.pathname;var u=l==='nl'?'https://arenafacility.nl'+p:'https://arenafacility-nl.translate.goog'+p+'?_x_tr_sl=nl&_x_tr_tl='+l+'&_x_tr_hl='+l;location.href=u}(function(){var m=location.search.match(/_x_tr_tl=([a-z-]+)/i);if(m){var s=document.getElementById('lang');if(s)s.value=m[1].toLowerCase()}})();''')

# ---------- Free tools (/tools/), see _tools.py ----------
import _tools
TOOLP=_tools.build(OUT,DOMAIN,page,inject,ART)

# ---------- Final sitemap + llms.txt (multi-sector) ----------
today='2026-12-24'
urls=['','sectoren/index.html','branches/index.html','partner-worden.html','kwaliteit.html','meldpunt.html']+[f'sectoren/{s}.html' for s,*_ in SEC]+[f'diensten/{s}.html' for s,*_ in S]+[f'regio/{cslug(c)}.html' for c in CITIES2+NLC]+['kennisbank/index.html']+[f'kennisbank/{s}.html' for s,*_ in ART]+TOOLP+['privacy.html']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOMAIN}/{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls)+'</urlset>\n')
TXT=lambda t:t.replace('&amp;','&')
open(OUT+'/llms.txt','w').write("# Arena Facility\n\n> Arena Facility (in oprichting, Antwerpen) neemt projecten aan voor bedrijven en overheden in België en Nederland, in alle sectoren waar gecontroleerde specialisten het werk kunnen uitvoeren: industrie en logistiek, energie en zonnepanelen, techniek en elektro, keuringen en inspecties (NEN 3140, SCIOS Scope 8/10/12, magazijnstellingen NEN-EN 15635), werken op hoogte (touwtechniek, hoogwerker), winterdienst (strooien, sneeuwruiming), wagenpark- en voertuigreiniging, schoonmaak en facility, groen en buitenruimte, events en beurzen, IT en digitaal, en grote opdrachten en overheidsopdrachten. Opdrachten van elke omvang: gerichte interventies, terugkerende onderhoudscontracten en grote meerjarige projecten. Werkwijze: aanvraag online, antwoord per mail binnen één werkdag, vaste prijs zodra het vakbedrijf die bevestigt, uitvoering door zelfstandige vakbedrijven die wij vooraf controleren (ondernemingsnummer, verzekering, attesten), één factuur van Arena Facility. Geen bezoek ter plaatse nodig. Alleen voor bedrijven en overheden. Contact: "+EMAIL+"\n\n## Pagina's\n- [Branches]("+DOMAIN+"/branches/index.html)\n- [Partner worden]("+DOMAIN+"/partner-worden.html): zelfstandigen en vakbedrijven melden zich aan als partner\n- [Kwaliteit en MVO]("+DOMAIN+"/kwaliteit.html)\n- [Meldpunt klanten]("+DOMAIN+"/meldpunt.html)\n\n## Sectoren\n"+''.join(f"- [{TXT(t)}]({DOMAIN}/sectoren/{s}.html): {TXT(d)}\n" for s,t,d,*_ in SEC)+"\n## Diensten\n"+''.join(f"- [{t}]({DOMAIN}/diensten/{s}.html): {d}\n" for s,t,d,*_ in S)+"\n## Regio België\n"+''.join(f"- [{c}]({DOMAIN}/regio/{cslug(c)}.html)\n" for c in CITIES2)+"\n## Regio Nederland\n"+''.join(f"- [{c}]({DOMAIN}/regio/{cslug(c)}.html)\n" for c in NLC)+"\n## Kennisbank\n"+''.join(f"- [{t}]({DOMAIN}/kennisbank/{s}.html): {d}\n" for s,t,d,_ in ART))

# ---------- Google Analytics via Google tag, only after consent (GDPR/ePrivacy) ----------
GTAG='GTM-PXTN2J75'
open(OUT+'/consent.js','w').write("""(function(){var ID='"""+GTAG+"""',K='af_consent';function set(v){try{localStorage.setItem(K,v+'|'+Date.now())}catch(e){}}function get(){try{var v=localStorage.getItem(K);if(!v)return null;var p=v.split('|');if(p.length<2){set(p[0]);return p[0]}if(Date.now()-(+p[1])>15552000000){localStorage.removeItem(K);return null}return p[0]}catch(e){return null}}
window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
function load(){if(window.__afg)return;window.__afg=1;gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});gtag('js',new Date());var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtm.js?id='+ID;document.head.appendChild(s);if(/bedankt\\.html$/.test(location.pathname)&&!/m=1/.test(location.search))gtag('event','generate_lead');}
function bar(){if(document.getElementById('afc'))return;var d=document.createElement('div');d.id='afc';d.setAttribute('role','dialog');d.setAttribute('aria-label','Cookies');d.innerHTML='<p>Wij gebruiken alleen analytische cookies (Google Analytics) om te zien hoe onze website gebruikt wordt, en enkel als u akkoord gaat. Meer in onze <a href="/privacy.html">privacyverklaring</a>.</p><div><button type="button" id="afc-n">Weigeren</button><button type="button" id="afc-y">Accepteren</button></div>';document.body.appendChild(d);document.getElementById('afc-y').onclick=function(){set('granted');d.remove();load()};document.getElementById('afc-n').onclick=function(){set('denied');d.remove();off()}}
function off(){if(window.__afg)gtag('consent','update',{analytics_storage:'denied'});var h=location.hostname.replace(/^www\\./,'');document.cookie.split(';').forEach(function(c){var n=c.split('=')[0].trim();if(/^_ga|^_gid|^_gat/.test(n)){['',';domain='+h,';domain=.'+h].forEach(function(dm){document.cookie=n+'=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/'+dm})}})}
window.afCookies=function(){try{localStorage.removeItem(K)}catch(e){}bar()};
var c=get();if(c==='granted')load();else if(c!=='denied'){if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',bar);else bar()}})();""")
CCSS='#afc{position:fixed;left:12px;right:12px;bottom:12px;z-index:50;max-width:760px;margin:0 auto;background:#fff;color:#0a2540;border-radius:16px;box-shadow:0 12px 40px rgba(0,0,0,.35);padding:18px 20px;display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;font-size:15px}#afc p{margin:0;flex:1 1 360px;color:#33506b}#afc a{color:#0a5fa8}#afc div{display:flex;gap:10px}#afc button{font:inherit;font-weight:600;border-radius:999px;padding:10px 18px;cursor:pointer;border:2px solid #0a5fa8;background:#fff;color:#0a5fa8}#afc button:hover{background:#0a5fa8;color:#fff}'
with open(OUT+'/style.css','a') as fh: fh.write('\n'+CCSS)
with open(OUT+'/style.css','a') as fh: fh.write('\n.prose h2{font-size:24px;margin:34px 0 10px}.prose p,.prose li{font-size:17px;line-height:1.65;color:#33506b}.prose ul{padding-left:22px}.prose li{margin:6px 0}.ptw{overflow-x:auto;margin:14px 0 8px;-webkit-overflow-scrolling:touch}.ptab{width:100%;min-width:640px;border-collapse:collapse;font-size:15px}.ptab th,.ptab td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid #dfe8f1}.ptab th{background:#0a2540;color:#fff;font-weight:600}.ptab tr:nth-child(even) td{background:#f5f9fc}.prose button.btn2{font:inherit;cursor:pointer}.prose a{color:#0a5fa8;text-decoration:underline}')
import glob as _g
for f in _g.glob(OUT+'/**/*.html',recursive=True):
    h=open(f).read()
    if 'consent.js' not in h:
        h=h.replace('</body>','<script src="/consent.js" defer></script></body>',1)
        h=h.replace('<li><a href="'+('../' if any(x in f for x in ['/diensten/','/regio/','/kennisbank/','/sectoren/','/branches/','/tools/']) else '')+'privacy.html">Privacy</a></li>','<li><a href="'+('../' if any(x in f for x in ['/diensten/','/regio/','/kennisbank/','/sectoren/','/branches/','/tools/']) else '')+'privacy.html">Privacy</a></li><li><a href="'+('../' if any(x in f for x in ['/diensten/','/regio/','/kennisbank/','/sectoren/','/branches/','/tools/']) else '')+'privacy.html#cookies" onclick="afCookies();return false">Cookie-instellingen</a></li>',1)
    open(f,'w').write(h)

# ---------- Visual upgrade: real photos (Unsplash licence), Ken Burns, scroll reveal, sticky header, counters ----------
U='https://images.unsplash.com/'
Q='?auto=format&fit=crop&w=1920&q=70'
IMG={'hero':U+'photo-1772299121503-cd62a57e3a26'+Q,'factory':U+'photo-1598299803204-b73796f43289'+Q,'solar':U+'photo-1574360773950-133867861ae9'+Q,'glass':U+'photo-1462396240927-52058a6a84ec'+Q,'port':U+'photo-1494961104209-3c223057bd26'+Q,'warehouse':U+'photo-1772299121503-cd62a57e3a26'+Q}
ACSS='''
header{position:sticky;top:0;z-index:30;transition:background .3s,box-shadow .3s}header.scrolled{background:rgba(10,37,64,.93);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);box-shadow:0 6px 24px rgba(0,0,0,.25)}
.hero.photo,.band-photo{position:relative;overflow:hidden;isolation:isolate}
.hero.photo::before,.band-photo::before{content:"";position:absolute;inset:-5%;background:var(--bg) center/cover no-repeat;z-index:-2;animation:kb 26s ease-in-out infinite alternate}
.hero.photo::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(10,37,64,.97) 0%,rgba(10,37,64,.88) 42%,rgba(10,37,64,.5) 100%);z-index:-1}
.band-photo::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,37,64,.95) 0%,rgba(10,37,64,.8) 55%,rgba(10,37,64,.55) 100%);z-index:-1}
.hero.photo{padding:110px 0 120px}
@keyframes kb{from{transform:scale(1) translate(0,0)}to{transform:scale(1.09) translate(-1.5%,-1%)}}
.glass{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-radius:22px;padding:30px;box-shadow:0 20px 60px rgba(0,0,0,.3)}
.hsteps{list-style:none;padding:0;margin:0 0 22px;counter-reset:h}.hsteps li{counter-increment:h;position:relative;padding:12px 0 12px 54px;border-bottom:1px solid rgba(255,255,255,.12)}.hsteps li:last-child{border-bottom:0}
.hsteps li::before{content:counter(h);position:absolute;left:0;top:12px;width:38px;height:38px;border-radius:12px;background:#ff5c8a;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
.hsteps b{display:block;color:#fff;font-size:17px}.hsteps span{color:#b9d3ea;font-size:14px}
.stats i{font-style:normal}
.rv{opacity:0;transform:translateY(26px);transition:opacity .75s cubic-bezier(.2,.7,.2,1),transform .75s cubic-bezier(.2,.7,.2,1)}.rv.in{opacity:1;transform:none}
.btn{transition:transform .15s,box-shadow .2s}.btn:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(255,92,138,.35)}
.scrollcue{position:absolute;left:50%;bottom:22px;width:26px;height:42px;border:2px solid rgba(255,255,255,.55);border-radius:14px;transform:translateX(-50%)}.scrollcue::after{content:"";position:absolute;left:50%;top:8px;width:4px;height:8px;margin-left:-2px;border-radius:2px;background:#fff;animation:sc 1.8s infinite}
@keyframes sc{0%{opacity:0;transform:translateY(0)}30%{opacity:1}100%{opacity:0;transform:translateY(14px)}}
.photo-credit{font-size:12px;color:#7f9bb8}
@media (max-width:700px){.hero.photo{padding:70px 0 80px}.scrollcue{display:none}}
@media (prefers-reduced-motion:reduce){.hero.photo::before,.band-photo::before,.scrollcue::after{animation:none}.rv{opacity:1;transform:none}}
'''
with open(OUT+'/style.css','a') as fh: fh.write(ACSS)
open(OUT+'/anim.js','w').write("""(function(){var h=document.querySelector('header');function s(){if(h)h.classList.toggle('scrolled',window.scrollY>30)}window.addEventListener('scroll',s,{passive:true});s();
if(!('IntersectionObserver' in window)||window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var els=document.querySelectorAll('main .card, main section h2, main .steps>div, main .ex>div, main .after, main form, main .glass, main .pills');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.1,rootMargin:'0px 0px -30px 0px'});
els.forEach(function(el,i){var r=el.getBoundingClientRect();if(r.top<window.innerHeight*0.9)return;el.classList.add('rv');el.style.transitionDelay=((i%4)*90)+'ms';io.observe(el)});
document.querySelectorAll('[data-count]').forEach(function(el){var t=+el.getAttribute('data-count');var o=new IntersectionObserver(function(es){if(!es[0].isIntersecting)return;o.disconnect();var st=performance.now();(function f(now){var p=Math.min(1,(now-st)/1300);el.textContent=Math.round(t*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)})(st)});o.observe(el)})})();""")
import re as _re, glob as _g2
for f in _g2.glob(OUT+'/**/*.html',recursive=True):
    h=open(f).read()
    if 'anim.js' not in h:
        h=h.replace('</body>','<script src="/anim.js" defer></script></body>',1)
        h=h.replace('</footer>','<div class="w"><p class="photo-credit">Foto’s: Unsplash</p></div></footer>',1) if 'images.unsplash.com' in h or f.endswith('index.html') else h
    open(f,'w').write(h)
# homepage
p_=OUT+'/index.html'; h=open(p_).read()
h=h.replace('</head>','<link rel="preload" as="image" href="'+IMG['hero']+'"></head>',1)
h=h.replace('<section class="hero"><div class="w two" style="align-items:center"><div><p class="kick">Projecten voor bedrijven','<section class="hero photo" style="--bg:url('+IMG['hero']+')"><div class="w two" style="align-items:center"><div><p class="kick">Projecten voor bedrijven',1)
h=_re.sub(r'<div><svg role="img" aria-label="Arena Facility verbindt.*?</svg></div></div></section>','<div class="glass"><p class="kick" style="margin-bottom:6px">Zo eenvoudig werkt het</p><ol class="hsteps"><li><b>Stuur uw project</b><span>Online, in twee minuten</span></li><li><b>Vaste prijs per mail</b><span>Binnen één werkdag, zonder bezoek</span></li><li><b>Uitvoering door specialisten</b><span>Vooraf door ons gecontroleerd</span></li><li><b>Eén factuur</b><span>Eén aanspreekpunt van begin tot eind</span></li></ol><a class="btn" style="display:block;text-align:center" href="#offerte">Stuur uw project</a></div></div><span class="scrollcue" aria-hidden="true"></span></section>',h,count=1,flags=_re.S)
h=h.replace('<div><b>Alle sectoren</b><span>één partner voor elk project</span></div>','<div><b><i data-count="12">12</i> sectoren</b><span>één partner voor elk project</span></div>',1)
h=h.replace('<section class="big">','<section class="big band-photo" style="--bg:url('+IMG['port']+')">',1)
h=h.replace('<section style="background:#0f3157"><div class="w two" style="align-items:center"><div><p class="kick">Voor wie werken we</p>','<section class="band-photo" style="--bg:url('+IMG['factory']+')"><div class="w two" style="align-items:center"><div><p class="kick">Voor wie werken we</p>',1)
open(p_,'w').write(h)
# sector, branches and partner heroes with photos
SIMG={'industrie-logistiek':'factory','energie-zonnepanelen':'solar','schoonmaak-facility':'glass','werken-op-hoogte':'glass','overheid-grote-opdrachten':'glass','keuringen-inspecties':'warehouse','techniek-elektro':'factory','winterdienst':'warehouse','wagenparkreiniging':'port','groen-buitenruimte':'glass','events-beurzen':'glass','it-digitaal':'glass'}
for s_,k_ in SIMG.items():
    fp=OUT+'/sectoren/'+s_+'.html'
    if os.path.exists(fp):
        h=open(fp).read(); h=h.replace('<section class="hero">','<section class="hero photo" style="--bg:url('+IMG[k_]+')">',1); open(fp,'w').write(h)
for fp,k_ in [(OUT+'/branches/index.html','port'),(OUT+'/partner-worden.html','factory'),(OUT+'/sectoren/index.html','hero'),(OUT+'/kwaliteit.html','warehouse')]:
    h=open(fp).read(); h=h.replace('<section class="hero">','<section class="hero photo" style="--bg:url('+IMG[k_]+')">',1); open(fp,'w').write(h)
# ---------- cache busting: version query from file hash (style.css, anim.js, consent.js, lang.js) ----------
import hashlib as _hl
_v={n:_hl.md5(open(OUT+'/'+n,'rb').read()).hexdigest()[:8] for n in ['style.css','anim.js','consent.js','lang.js']}
for f in _g2.glob(OUT+'/**/*.html',recursive=True):
    h=open(f).read()
    for n,v in _v.items():
        h=_re.sub(r'(href|src)="([^"]*?)'+_re.escape(n)+r'(\?v=[0-9a-f]+)?"',lambda m:m.group(1)+'="'+m.group(2)+n+'?v='+v+'"',h)
    open(f,'w').write(h)

# ---------- Design 2.0 (25 Dec 2026): industrial premium look – bold display type, amber accent, photo tiles, cinematic hero, CTA band ----------
import shutil as _sh, os as _os, re as _re2, glob as _g3, hashlib as _hl
_fd=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'fonts')
_os.makedirs(OUT+'/fonts',exist_ok=True)
for _f in _g3.glob(_fd+'/*.woff2'): _sh.copy(_f,OUT+'/fonts/')
SIMG={'industrie-logistiek':'1598299803204-b73796f43289','energie-zonnepanelen':'1574360773950-133867861ae9','techniek-elektro':'1758101755915-462eddc23f57','schoonmaak-facility':'1781637590564-01c65dbf2039','groen-buitenruimte':'1599151893427-e09096e38d6d','events-beurzen':'1540575467063-178a50c2df87','it-digitaal':'1683322499436-f4383dd59f5a','overheid-grote-opdrachten':'1644682111529-30b66d030449','keuringen-inspecties':'1748027869634-fc2e545cfb0c','werken-op-hoogte':'1760383934256-a154111d701c','winterdienst':'1771547733567-db0d92768db6','wagenparkreiniging':'1665521032636-e8d2f6927053'}
def _si(s,w=900,h=None): return 'https://images.unsplash.com/photo-'+SIMG[s]+'?auto=format&fit=crop&w='+str(w)+('&h='+str(h) if h else '')+'&q=70'
DCSS='''
@font-face{font-family:"Archivo";font-style:normal;font-weight:700;font-display:swap;src:url(/fonts/archivo-latin-700-normal.woff2) format("woff2")}
@font-face{font-family:"Archivo";font-style:normal;font-weight:800;font-display:swap;src:url(/fonts/archivo-latin-800-normal.woff2) format("woff2")}
:root{--ink:#07111d;--navy:#0a2540;--amber:#f5a524;--amber2:#ffbf47;--line:rgba(255,255,255,.14)}
body{background:var(--ink)}
h1,h2,h3,.logo,.stats b,.tile h3{font-family:"Archivo","Hanken Grotesk",system-ui,sans-serif}
h1{font-weight:800;text-transform:uppercase;letter-spacing:-.015em;line-height:1.02;font-size:clamp(40px,6.4vw,88px);max-width:980px}
h2{font-weight:800;text-transform:uppercase;letter-spacing:-.01em;line-height:1.05;font-size:clamp(30px,4vw,52px)}
h3{font-weight:700;letter-spacing:-.005em}
.kick{color:var(--amber);text-transform:uppercase;letter-spacing:.16em;font-size:13px;font-weight:700}
.kick::before{content:"";display:inline-block;width:28px;height:2px;background:var(--amber);vertical-align:middle;margin-right:12px}
.btn{background:var(--amber)!important;color:#07111d!important;border-radius:4px;font-weight:700;letter-spacing:.02em;text-transform:uppercase;font-size:15px;padding:16px 28px}
.btn:hover{background:var(--amber2)!important;box-shadow:0 12px 30px rgba(245,165,36,.35)}
.btn2{border-radius:4px;border-color:rgba(255,255,255,.6);text-transform:uppercase;font-size:15px;letter-spacing:.02em;padding:14px 26px}
.btn2:hover{background:#fff;color:#07111d!important}
.light .btn2{border-color:#0a2540;color:#0a2540}
nav a{text-transform:uppercase;font-size:13.5px;letter-spacing:.08em;font-weight:600}
nav a:hover{color:var(--amber)}
header.scrolled{background:rgba(7,17,29,.94)}
.logo svg rect{stroke:var(--amber)}
.hero.photo{min-height:min(92vh,980px);display:flex;align-items:center;padding:140px 0 120px}
.hero.photo>.w{width:100%}
.hero.photo::after{background:linear-gradient(90deg,rgba(7,17,29,.96) 0%,rgba(7,17,29,.82) 45%,rgba(7,17,29,.35) 100%),linear-gradient(0deg,rgba(7,17,29,.9) 0%,rgba(7,17,29,0) 40%)}
.hero.home .lead{font-size:21px;max-width:680px}.hero.home{padding-bottom:190px}
.hero .trust li::before{color:var(--amber)}
.hstrip{position:absolute;left:0;right:0;bottom:0;border-top:1px solid var(--line);background:rgba(7,17,29,.55);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.hstrip .w{display:grid;grid-template-columns:repeat(4,1fr)}
.hstrip div>div{padding:20px 22px;border-left:1px solid var(--line)}.hstrip div>div:first-child{border-left:0;padding-left:0}
.hstrip b{display:block;font-family:"Archivo",sans-serif;font-size:22px;color:#fff;text-transform:uppercase}.hstrip span{color:#a9bfd6;font-size:14px}
.light{background:#f4f6f9}
.light h2{color:#07111d}
.grid.g4 .tile,.tile{position:relative;overflow:hidden;min-height:340px;padding:0;border-radius:6px;background:#0a2540;color:#fff!important;justify-content:flex-end;isolation:isolate;box-shadow:0 10px 30px rgba(7,17,29,.12)}
.tile::before{content:"";position:absolute;inset:0;background:var(--img) center/cover no-repeat;z-index:-2;transition:transform .8s cubic-bezier(.2,.7,.2,1)}
.tile::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,17,29,.15) 0%,rgba(7,17,29,.55) 38%,rgba(7,17,29,.94) 72%);z-index:-1;transition:background .4s}
.tile:hover::before{transform:scale(1.07)}.tile:hover::after{background:linear-gradient(180deg,rgba(7,17,29,.25) 0%,rgba(7,17,29,.95) 70%)}
.tile .secic,.tile svg{display:none}.tile h3{margin-top:auto!important}.tile span,.tile .more{margin-top:14px!important}
.tile h3{color:#fff;font-size:20px;line-height:1.15;text-transform:uppercase;margin:0;padding:0 24px}
.tile p{color:#c9d6e3;margin:0;padding:0 24px;font-size:15px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.tile span,.tile .more{color:var(--amber)!important;padding:0 24px 24px;font-weight:700;text-transform:uppercase;font-size:13px;letter-spacing:.08em}
.tile h3::before{content:"";display:block;width:34px;height:3px;background:var(--amber);margin-bottom:14px}
.tile:hover{transform:translateY(-4px)}
.split{display:grid;grid-template-columns:1fr 1fr;min-height:620px;padding:0}
.split .img{background:var(--img) center/cover no-repeat;min-height:420px}
.split .txt{display:flex;flex-direction:column;justify-content:center;padding:80px clamp(24px,6vw,96px);background:#07111d}
.split .txt p{color:#c9d6e3;font-size:18px;max-width:560px}
.split ul.chk li{color:#fff}
.ctaband{background:var(--amber);color:#07111d;padding:64px 0}
.ctaband .w{display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between}
.ctaband h2{color:#07111d;margin:0;font-size:clamp(26px,3.2vw,40px);max-width:760px}
.ctaband p{margin:8px 0 0;color:#2a1d00;font-size:17px}
.ctaband .btn{background:#07111d!important;color:#fff!important}.ctaband .btn:hover{background:#13263c!important;box-shadow:0 12px 30px rgba(7,17,29,.35)}
.steps b{color:var(--amber)!important}
footer{background:#050c15}
.fgrid h4{text-transform:uppercase;letter-spacing:.1em;font-size:13px;color:var(--amber)}
@media (max-width:900px){.split{grid-template-columns:1fr}.split .img{min-height:300px}.hstrip{position:static}.hstrip .w{grid-template-columns:1fr 1fr}.hstrip div>div{border-left:0;padding-left:0}.hero.photo{min-height:0;padding:110px 0 0;flex-direction:column;align-items:stretch}.hero.photo>.w:first-child{padding-bottom:60px}}
@media (max-width:560px){.hero.home .lead{font-size:18px}.kick{letter-spacing:.1em;font-size:12px}.tile{min-height:280px}.hstrip b{font-size:18px}}
@media (prefers-reduced-motion:reduce){.tile::before{transition:none}}
'''
_css=open(OUT+'/style.css').read().replace('#ff5c8a','#f5a524').replace('rgba(255,92,138','rgba(245,165,36')
open(OUT+'/style.css','w').write(_css+DCSS)
def _root(f):
    d=_os.path.relpath(f,OUT).count('/'); return '../'*d
def _tile(m,prefix):
    slug=m.group(2)
    if slug not in SIMG: return m.group(0)
    return '<a class="card sec tile" style="--img:url('+_si(slug,800,600)+')" href="'+m.group(1)+slug+'.html">'
for f in _g3.glob(OUT+'/**/*.html',recursive=True):
    h=open(f).read(); r=_root(f)
    h=_re2.sub(r'<a class="card sec" href="((?:\.\./)?(?:sectoren/)?)([a-z-]+)\.html">',lambda m:_tile(m,''),h)
    if '/sectoren/' in f.replace(OUT,''):
        s=_os.path.basename(f)[:-5]
        h=_re2.sub(r'<div style="display:flex;justify-content:center"><div class="secic" style="width:200px;.*?</svg></div></div>','',h,count=1,flags=_re2.S)
        if s in SIMG: h=_re2.sub(r'(<section class="hero photo" style="--bg:url\()[^)]*(\))',lambda m:m.group(1)+_si(s,1920)+m.group(2),h,count=1)
    if not f.endswith('/index.html') or _os.path.relpath(f,OUT)!='index.html':
        if 'class="ctaband"' not in h and '<footer' in h and not f.endswith(('bedankt.html','bedankt-partner.html','404.html')):
            h=h.replace('<footer','<section class="ctaband"><div class="w"><div><h2>Klaar om uw project uit te besteden?</h2><p>Stuur uw aanvraag in twee minuten. U krijgt binnen één werkdag antwoord per mail. De vaste prijs volgt zodra het vakbedrijf die bevestigt.</p></div><a class="btn" href="'+r+'index.html#offerte">Stuur uw project</a></div></section><footer',1)
    open(f,'w').write(h)
# homepage: cinematic single-column hero with key-figure strip, split section
p_=OUT+'/index.html'; h=open(p_).read()
h=h.replace('<section class="hero photo" style=','<section class="hero photo home" style=',1)
h=_re2.sub(r'<div class="w two" style="align-items:center">(<div><p class="kick">Projecten voor bedrijven.*?</ul></div>)<div class="glass">.*?</div></div><span class="scrollcue" aria-hidden="true"></span></section>',
 lambda m:'<div class="w">'+m.group(1)+'</div><div class="hstrip"><div class="w"><div><b>12 sectoren</b><span>één partner voor elk project</span></div><div><b>1 werkdag</b><span>antwoord per mail</span></div><div><b>1 factuur</b><span>één aanspreekpunt</span></div><div><b>BE + NL</b><span>België en Nederland</span></div></div></div></section>',h,count=1,flags=_re2.S)
h=_re2.sub(r'<div style="background:#0f3157"><div class="w stats">(?:<div>.*?</div>)+</div></div>','',h,count=1,flags=_re2.S)
h=_re2.sub(r'<section class="band-photo" style="--bg:url\(([^)]*)\)"><div class="w two" style="align-items:center"><div>(<p class="kick">Voor wie werken we</p>.*?)</div>(<div class="pills">.*?</div>)</div></section>',
 lambda m:'<section class="split"><div class="img" style="--img:url('+m.group(1)+')" role="img" aria-label="Industriële installatie"></div><div class="txt">'+m.group(2)+m.group(3)+'</div></section>',h,count=1,flags=_re2.S)
open(p_,'w').write(h)
# cache-busting refresh after CSS change
_v=_hl.md5(open(OUT+'/style.css','rb').read()).hexdigest()[:8]
for f in _g3.glob(OUT+'/**/*.html',recursive=True):
    t=open(f).read(); t2=_re2.sub(r'style\.css\?v=[0-9a-f]+','style.css?v='+_v,t)
    if t2!=t: open(f,'w').write(t2)

# ---------- Visible e-mail readable for crawlers and AI tools: Cloudflare email_off around mailto links on home and kwaliteit (25 Dec 2026) ----------
for f in [OUT+'/index.html',OUT+'/kwaliteit.html']:
    t=open(f).read()
    t2=_re2.sub(r'(?<!<!--email_off-->)(<a [^>]*href="mailto:[^"]*"[^>]*>.*?</a>)',r'<!--email_off-->\1<!--/email_off-->',t)
    if t2!=t: open(f,'w').write(t2)

open(OUT+'/llms.txt','a').write(_tools.llms(DOMAIN))
# ---------- CLEAN URLS + SEARCH TITLES (26 Dec 2026). KEEP THIS BLOCK LAST ----------
# Cloudflare Pages serves /x.html as /x (redirect). Canonical, og:url, JSON-LD, internal links, sitemap and llms.txt
# must therefore use the address without .html, otherwise Google gets two contradicting addresses per page.
import posixpath as _pp
def _clean(p):
    p=_re2.sub(r'(^|/)index\.html$',r'\1',p)
    return _re2.sub(r'\.html$','',p)
_T={'index.html':'Facilitair onderhoud, techniek en schoonmaak | Arena Facility',
'sectoren/index.html':'Diensten per sector voor bedrijven | Arena Facility',
'branches/index.html':'Facilitaire diensten per branche | Arena Facility',
'partner-worden.html':'Opdrachten voor zzp’ers en vakbedrijven | Arena Facility',
'sectoren/keuringen-inspecties.html':'Keuringen voor bedrijven: NEN 3140, AREI, Scope 10',
'sectoren/winterdienst.html':'Strooidienst en sneeuwruimen voor bedrijven | Arena Facility',
'sectoren/wagenparkreiniging.html':'Wagenpark reinigen op locatie voor bedrijven',
'sectoren/overheid-grote-opdrachten.html':'Overheidsopdrachten en grote projecten | Arena Facility',
'sectoren/energie-zonnepanelen.html':'Zonnepanelen onderhoud en reiniging voor bedrijven',
'sectoren/schoonmaak-facility.html':'Bedrijfsschoonmaak en facility | Arena Facility',
'sectoren/industrie-logistiek.html':'Industrieel onderhoud en reiniging | Arena Facility',
'sectoren/groen-buitenruimte.html':'Groenonderhoud voor bedrijven | Arena Facility',
'sectoren/techniek-elektro.html':'Technisch onderhoud voor bedrijven | Arena Facility',
'sectoren/werken-op-hoogte.html':'Werken op hoogte: touwtechniek en hoogwerker',
'sectoren/events-beurzen.html':'Opbouw, afbouw en schoonmaak bij events en beurzen',
'sectoren/it-digitaal.html':'IT-projecten voor bedrijven | Arena Facility',
'kennisbank/sneeuw-ijzel-bedrijfspand-wie-moet-ruimen.html':'Sneeuw en ijzel bij uw bedrijf: wie moet ruimen?',
'kennisbank/keuringen-bedrijf-scope-8-10-12-stellingen.html':'NEN 3140, Scope 8, 10 en 12: verplicht en hoe vaak?',
'kennisbank/schoonmaakfirma-kiezen.html':'Schoonmaakfirma kiezen: 10 vragen vooraf',
'kennisbank/opleveringsschoonmaak-checklist.html':'Checklist opleveringsschoonmaak na verbouwing',
'kennisbank/kantoorschoonmaak-hoe-vaak.html':'Hoe vaak moet een kantoor schoongemaakt worden?',
'kennisbank/ramen-wassen-bedrijf-hoe-vaak.html':'Hoe vaak ramen wassen bij een bedrijf?',
'kennisbank/zonnepanelen-reinigen-hoe-vaak.html':'Zonnepanelen reinigen: hoe vaak is het echt nodig?'}
_NLC={'breda','roosendaal','bergen-op-zoom','rotterdam','dordrecht','tilburg'}
for f in _g3.glob(OUT+'/**/*.html',recursive=True):
    rel=_os.path.relpath(f,OUT).replace(_os.sep,'/'); d=_pp.dirname(rel); t=open(f).read()
    def _href(m):
        u=m.group(2)
        if _re2.match(r'(?:[a-z]+:|//|#)',u): return m.group(0)
        path,sep,rest=_re2.match(r'([^#?]*)([#?]?)(.*)$',u,_re2.S).groups()
        if not path.endswith('.html'): return m.group(0)
        full=path if path.startswith('/') else '/'+_pp.normpath(_pp.join(d,path))
        c=_clean(full) or '/'
        if c.rstrip('/')==('/'+_clean(rel)).rstrip('/') and sep=='#': return m.group(1)+sep+rest+m.group(3)
        return m.group(1)+c+sep+rest+m.group(3)
    t=_re2.sub(r'(<a\b[^>]*?\bhref=")([^"]*)(")',_href,t)
    t=_re2.sub(_re2.escape(DOMAIN)+r'(/[^"\'\s<>#?]*?)\.html',lambda m:DOMAIN+(_clean(m.group(1)+'.html') or '/') if 'bedankt' not in m.group(1) else m.group(0),t)
    ti=_T.get(rel)
    if rel.startswith('regio/'):
        cm=_re2.search(r'voor bedrijven in ([^<:–]+?)(?: – |:)',_re2.search(r'<title>(.*?)</title>',t).group(1))
        if cm: ti=('Technisch onderhoud & schoonmaak ' if _pp.basename(rel)[:-5] in _NLC else 'Bedrijfsschoonmaak & onderhoud ')+cm.group(1)+' | Arena Facility'
        if ti and len(ti)>62: ti=ti.replace(' | Arena Facility','')
        if ti: ti=ti.replace('&','&amp;')
    if ti:
        t=_re2.sub(r'<title>.*?</title>',lambda m:'<title>'+ti+'</title>',t,count=1,flags=_re2.S)
        t=_re2.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+ti,t)
    open(f,'w').write(t)
for n in ('sitemap.xml','llms.txt'):
    t=open(OUT+'/'+n).read()
    t=_re2.sub(_re2.escape(DOMAIN)+r'(/[^"\'\s<>#?)]*?)\.html',lambda m:DOMAIN+_clean(m.group(1)+'.html'),t)
    if n=='sitemap.xml':
        t=t.replace('<lastmod>2026-12-24<','<lastmod>2026-12-26<')
        for _s,_d in MOD.items(): t=_re2.sub(r'(/kennisbank/'+_s+r'</loc>\s*<lastmod>)[^<]*',lambda m:m.group(1)+_d,t)
    open(OUT+'/'+n,'w').write(t)
