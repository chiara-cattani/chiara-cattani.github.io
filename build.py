"""Builds index.html (English), nl/index.html (Dutch) and it/index.html (Italian). Edit the texts here, then run: python build.py"""
from pathlib import Path
ROOT = Path(__file__).parent
BASE = "https://chiara-cattani.github.io/"
UP, DEM = BASE + "unmapped-past/", BASE + "Demographic-Transition-in-the-US/"
FER, AIR, AMP = BASE + "fertility-and-longevity/", BASE + "air-pollution-and-covid-mortality/", BASE + "COVID-19-and-Amputations/"
DOI = "https://doi.org/10.1007/s00406-021-01329-w"

T = {
"en": dict(
  title="Chiara Cattani - Co-founder of Umbra Labs, statistical programmer",
  desc="Chiara Cattani is co-founder of Umbra Labs, an AI agency and product studio in the Netherlands, and a statistical programmer in clinical research. She also does independent research on population and Dutch history.",
  alt="Portrait of Chiara Cattani",
  role="Co-founder of Umbra Labs. Statistical programmer. The Hague.",
  intro=["I like finding out how things really work, and building something useful when the answer is missing. With Andrea Rettaroli I co-founded <a href='https://www.umbralabs.co'>Umbra Labs</a>, where we design and build AI products for clients and run our own.",
         "My background is in statistics and clinical research. That is where I learned to care about traceable data and results that hold up when someone checks them. I take the same habit into my own research, on population and on Dutch history."],
  nav=[("work", "Work"), ("research", "Research"), ("path", "Background"), ("contact", "Contact")],
  products=[("Umbra Labs", "https://www.umbralabs.co", "AI agency and product studio: prototypes and platforms, automation, data and AI engineering, research and training.", "Co-founder"),
            ("OneOrbit", "https://oneorbit.live", "One live overview of all the AI agents, models, tools and knowledge in an organisation, discovered automatically and ready to govern.", "Product by Umbra Labs"),
            ("SayBefore", "https://saybefore.app", "Practise a job interview out loud with an AI interviewer that asks questions based on the job ad and gives short feedback. In eight languages.", "Product by Umbra Labs")],
  research=[("Unmapped Past", UP, "Old photographs of the Netherlands whose place nobody knows, worked out with archives, newspapers and maps. Each case shows its evidence, its doubts and its dead ends.", "Open casebook, in English, Dutch and Italian"),
            ("The Demographic Transition in the United States", DEM, "How longer lives and smaller families reshaped a population between 1933 and 2021, with a projection of life expectancy to 2071.", "Study with full paper, data and code"),
            ("Fertility and longevity", FER, "Does having children cost years of life, and do our genes play a part? A study of more than 12,000 participants of a long-running American survey.", "Master's thesis, University of Bologna"),
            ("Air pollution and COVID-19 mortality", AIR, "Whether more people died of COVID-19 in places with dirtier air, in 3,108 counties of the United States, and how the answer changes with the model.", "Bachelor's thesis, University of Bologna"),
            ("COVID-19 and diabetic amputations", AMP, "What happened to people with diabetes in New York State when ordinary care was interrupted. With M.V. Picciaiola and S.B. Veuskens.", "Study project with full paper, data and code"),
            ("Conversation in schizophrenia", DOI, "Measuring how patients take turns in conversation, and how that relates to their symptoms. V. Lucarini and others, European Archives of Psychiatry and Clinical Neuroscience 272 (2022).", "Journal article, co-author")],
  jobs=[("2026 - now", "Co-founder", "Umbra Labs"), ("2025 - now", "Clinical Statistical Programmer", "Danone Research &amp; Innovation, Utrecht"), ("2023 - 2025", "Statistical Programmer", "Fortrea, Leiden"),
        ("2021 - 2023", "MSc Statistical Sciences, cum laude", "University of Bologna, with an exchange at KU Leuven"), ("2018 - 2021", "BSc Statistical Sciences, cum laude", "University of Bologna")],
  contact="For projects and collaborations, write to me on <a href='https://www.linkedin.com/in/chiara-cattani'>LinkedIn</a> or through <a href='https://www.umbralabs.co'>Umbra Labs</a>. My code is on <a href='https://github.com/chiara-cattani'>GitHub</a>, and so is that of <a href='https://github.com/UmbraLabs'>Umbra Labs</a>."),
"nl": dict(
  title="Chiara Cattani - Medeoprichter van Umbra Labs, statistisch programmeur",
  desc="Chiara Cattani is medeoprichter van Umbra Labs, een Nederlands AI-bureau en productstudio, en statistisch programmeur in klinisch onderzoek. Daarnaast doet ze zelfstandig onderzoek naar bevolking en Nederlandse geschiedenis.",
  alt="Portret van Chiara Cattani",
  role="Medeoprichter van Umbra Labs. Statistisch programmeur. Den Haag.",
  intro=["Ik zoek graag uit hoe iets echt zit, en bouw iets bruikbaars als het antwoord nog ontbreekt. Met Andrea Rettaroli heb ik <a href='https://www.umbralabs.co'>Umbra Labs</a> opgericht, waar we AI-producten ontwerpen en bouwen voor klanten en ook eigen producten maken.",
         "Mijn achtergrond ligt in de statistiek en het klinisch onderzoek. Daar heb ik geleerd hoe belangrijk herleidbare gegevens zijn, en resultaten die overeind blijven als iemand ze controleert. Zo werk ik ook in mijn eigen onderzoek naar bevolking en Nederlandse geschiedenis."],
  nav=[("work", "Werk"), ("research", "Onderzoek"), ("path", "Achtergrond"), ("contact", "Contact")],
  products=[("Umbra Labs", "https://www.umbralabs.co", "AI-bureau en productstudio: prototypes en platforms, automatisering, data- en AI-engineering, onderzoek en training.", "Medeoprichter"),
            ("OneOrbit", "https://oneorbit.live", "Eén actueel overzicht van alle AI-agents, modellen, tools en kennis in een organisatie, automatisch gevonden en klaar om te beheren.", "Product van Umbra Labs"),
            ("SayBefore", "https://saybefore.app", "Oefen een sollicitatiegesprek hardop met een AI-interviewer die vragen stelt op basis van de vacature en korte feedback geeft. In acht talen.", "Product van Umbra Labs")],
  research=[("Unmapped Past", UP + "nl/", "Oude foto's uit Nederland waarvan niemand meer weet waar ze zijn gemaakt, uitgezocht met archieven, kranten en kaarten. Bij elke zaak staan het bewijs, de twijfels en de doodlopende sporen.", "Openbaar onderzoeksdossier, in het Nederlands, Engels en Italiaans"),
            ("De demografische transitie in de Verenigde Staten", DEM + "nl/", "Hoe langere levens en kleinere gezinnen een bevolking veranderden tussen 1933 en 2021, met een prognose van de levensverwachting tot 2071.", "Studie met volledig artikel (Engels), gegevens en code"),
            ("Kindertal en levensduur", FER + "nl/", "Kosten kinderen levensjaren, en spelen onze genen een rol? Een studie onder ruim 12.000 deelnemers aan een langlopend Amerikaans onderzoek.", "Masterscriptie, Universiteit van Bologna"),
            ("Luchtvervuiling en sterfte aan COVID-19", AIR + "nl/", "Of er meer mensen aan COVID-19 stierven op plekken met vuilere lucht, in 3.108 Amerikaanse county's, en hoe het antwoord verandert met het model.", "Bachelorscriptie, Universiteit van Bologna"),
            ("COVID-19 en amputaties bij diabetes", AMP + "nl/", "Wat er gebeurde met mensen met diabetes in de staat New York toen de gewone zorg stokte. Met M.V. Picciaiola en S.B. Veuskens.", "Studieproject met volledig artikel, gegevens en code"),
            ("Gesprekken bij schizofrenie", DOI, "Meten hoe patiënten elkaar in een gesprek afwisselen, en hoe dat samenhangt met hun klachten. V. Lucarini e.a., European Archives of Psychiatry and Clinical Neuroscience 272 (2022).", "Wetenschappelijk artikel, medeauteur")],
  jobs=[("2026 - heden", "Medeoprichter", "Umbra Labs"), ("2025 - heden", "Statistisch programmeur", "Danone Research &amp; Innovation, Utrecht"), ("2023 - 2025", "Statistisch programmeur", "Fortrea, Leiden"),
        ("2021 - 2023", "Master Statistical Sciences, cum laude", "Universiteit van Bologna, met een uitwisseling aan de KU Leuven"), ("2018 - 2021", "Bachelor Statistical Sciences, cum laude", "Universiteit van Bologna")],
  contact="Voor projecten en samenwerking kun je me bereiken via <a href='https://www.linkedin.com/in/chiara-cattani'>LinkedIn</a> of via <a href='https://www.umbralabs.co'>Umbra Labs</a>. Mijn code staat op <a href='https://github.com/chiara-cattani'>GitHub</a>, net als die van <a href='https://github.com/UmbraLabs'>Umbra Labs</a>."),
"it": dict(
  title="Chiara Cattani - Cofondatrice di Umbra Labs, programmatrice statistica",
  desc="Chiara Cattani è cofondatrice di Umbra Labs, agenzia di IA e studio di prodotto nei Paesi Bassi, e programmatrice statistica nella ricerca clinica. Fa anche ricerca indipendente sulla popolazione e sulla storia olandese.",
  alt="Ritratto di Chiara Cattani",
  role="Cofondatrice di Umbra Labs. Programmatrice statistica. L'Aia.",
  intro=["Mi piace capire come funzionano davvero le cose, e costruire qualcosa di utile quando la risposta ancora non c'è. Con Andrea Rettaroli ho fondato <a href='https://www.umbralabs.co'>Umbra Labs</a>, dove progettiamo e sviluppiamo prodotti di IA per i clienti e ne portiamo avanti di nostri.",
         "Vengo dalla statistica e dalla ricerca clinica. È lì che ho imparato quanto contano i dati tracciabili e i risultati che reggono quando qualcuno li controlla. Porto la stessa abitudine nelle mie ricerche, sulla popolazione e sulla storia olandese."],
  nav=[("work", "Lavoro"), ("research", "Ricerca"), ("path", "Percorso"), ("contact", "Contatti")],
  products=[("Umbra Labs", "https://www.umbralabs.co", "Agenzia di IA e studio di prodotto: prototipi e piattaforme, automazione, data e AI engineering, ricerca e formazione.", "Cofondatrice"),
            ("OneOrbit", "https://oneorbit.live", "Una vista unica e aggiornata di tutti gli agenti, i modelli, gli strumenti e le conoscenze di IA di un'organizzazione, trovati in automatico e pronti da governare.", "Prodotto di Umbra Labs"),
            ("SayBefore", "https://saybefore.app", "Prova ad alta voce un colloquio di lavoro con un intervistatore IA che fa domande basate sull'annuncio e dà un breve feedback. In otto lingue.", "Prodotto di Umbra Labs")],
  research=[("Unmapped Past", UP + "it/", "Vecchie fotografie dei Paesi Bassi di cui nessuno conosce il luogo, studiate con archivi, giornali e mappe. Ogni caso mostra le prove, i dubbi e i vicoli ciechi.", "Raccolta di casi aperta, in italiano, inglese e olandese"),
            ("La transizione demografica negli Stati Uniti", DEM + "it/", "Come vite più lunghe e famiglie più piccole hanno cambiato una popolazione tra il 1933 e il 2021, con una proiezione della speranza di vita fino al 2071.", "Studio con articolo completo (in inglese), dati e codice"),
            ("Figli e longevità", FER + "it/", "Avere figli costa anni di vita? E i geni contano qualcosa? Uno studio su oltre 12.000 partecipanti a una lunga indagine americana.", "Tesi magistrale, Università di Bologna"),
            ("Inquinamento atmosferico e mortalità per COVID-19", AIR + "it/", "Se dove l'aria è più sporca sono morte più persone di COVID-19, in 3.108 contee degli Stati Uniti, e come la risposta cambia con il modello.", "Tesi triennale, Università di Bologna"),
            ("COVID-19 e amputazioni nel diabete", AMP + "it/", "Che cosa è successo alle persone con diabete nello stato di New York quando le cure ordinarie si sono interrotte. Con M.V. Picciaiola e S.B. Veuskens.", "Progetto di studio con articolo completo (in inglese), dati e codice"),
            ("La conversazione nella schizofrenia", DOI, "Misurare come i pazienti si alternano nella conversazione, e come questo si lega ai loro sintomi. V. Lucarini e altri, European Archives of Psychiatry and Clinical Neuroscience 272 (2022).", "Articolo scientifico, coautrice")],
  jobs=[("2026 - oggi", "Cofondatrice", "Umbra Labs"), ("2025 - oggi", "Programmatrice statistica clinica", "Danone Research &amp; Innovation, Utrecht"), ("2023 - 2025", "Programmatrice statistica", "Fortrea, Leida"),
        ("2021 - 2023", "Laurea magistrale in Statistical Sciences, 110 e lode", "Università di Bologna, con uno scambio alla KU Leuven"), ("2018 - 2021", "Laurea triennale in Scienze statistiche, 110 e lode", "Università di Bologna")],
  contact="Per progetti e collaborazioni scrivimi su <a href='https://www.linkedin.com/in/chiara-cattani'>LinkedIn</a> o tramite <a href='https://www.umbralabs.co'>Umbra Labs</a>. Il mio codice è su <a href='https://github.com/chiara-cattani'>GitHub</a>, e così quello di <a href='https://github.com/UmbraLabs'>Umbra Labs</a>."),
}

LANGS = {"en": "English", "nl": "Nederlands", "it": "Italiano"}

CSS = """:root{--bg:#fbfaf7;--card:#fff;--ink:#1d1f23;--soft:#5b6068;--line:#e2dfd8;--accent:#1f3a5f;--link:#0b57d0;color-scheme:light}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.6 Georgia,"Times New Roman",serif}
.wrap{max-width:960px;margin:0 auto;padding:0 24px}
.sans,nav,.role,.card p,.card small,.job,footer{font-family:system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}
nav{display:flex;flex-wrap:wrap;gap:8px 24px;padding-top:24px;font-size:15px}
nav.wrap{padding-top:24px}nav a{color:var(--soft);text-decoration:none}nav a:hover{color:var(--accent);text-decoration:underline}.langs{display:flex;gap:14px;margin-left:auto}nav .langs a{color:var(--link)}@media(max-width:440px){nav{gap:8px 14px;font-size:14px}}
a{color:var(--link);text-underline-offset:3px}a:focus-visible{outline:2px solid var(--link);outline-offset:3px;border-radius:3px}
.hero{display:grid;grid-template-columns:1fr 230px;gap:56px;align-items:center;padding:56px 0 24px}
.hero img{width:100%;height:auto;border-radius:10px;display:block}
h1{font-weight:normal;font-size:clamp(38px,6vw,56px);line-height:1.05;margin:0 0 12px;color:var(--accent)}
.role{font-size:17px;color:var(--soft);margin:0 0 24px}
p{margin:0 0 16px}
h2{font-weight:normal;font-size:28px;color:var(--accent);margin:56px 0 20px;scroll-margin-top:20px}
.grid{display:grid;gap:18px}.g3{grid-template-columns:repeat(3,1fr)}.g2{grid-template-columns:repeat(2,1fr)}
.card{position:relative;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:22px 22px 18px;display:flex;flex-direction:column}
a.card{color:inherit;text-decoration:none;transition:border-color .15s,box-shadow .15s}a.card:hover{border-color:var(--link);box-shadow:0 6px 20px #1f3a5f1a}
.card h3{font-weight:normal;font-size:21px;line-height:1.25;margin:0 0 8px}a.card h3{color:var(--link);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
.card p{font-size:15.5px;line-height:1.55;margin:0 0 14px}.card small{margin-top:auto;font-size:13.5px;color:var(--soft)}
.job{display:grid;grid-template-columns:130px 1fr;gap:4px 20px;padding:12px 0;border-top:1px solid var(--line);font-size:16px}.job:last-child{border-bottom:1px solid var(--line)}
.job span{color:var(--soft)}.job b{font-weight:600}
footer{padding:48px 24px 40px;color:var(--soft);font-size:14px}
@media(max-width:820px){.g3{grid-template-columns:1fr}}
@media(max-width:640px){body{font-size:17px}.hero{grid-template-columns:1fr;gap:26px;padding-top:36px}.hero img{width:150px;grid-row:1}.g2{grid-template-columns:1fr}.job{grid-template-columns:1fr;gap:0}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}a.card{transition:none}}"""


def card(name, url, text, note):
    body = f"<h3>{name}</h3><p>{text}</p><small>{note}</small>"
    return f'<a class="card" href="{url}">{body}</a>' if url else f'<div class="card">{body}</div>'


def page(lang):
    sub = lambda l: "" if l == "en" else l + "/"
    t, root = T[lang], "" if lang == "en" else "../"
    canon = BASE + sub(lang)
    links = "".join(f'<a href="{(root + sub(l)) or "./"}" hreflang="{l}" lang="{l}">{n}</a>' for l, n in LANGS.items() if l != lang)
    heads = dict(t["nav"])
    ld = ('{"@context":"https://schema.org","@type":"ProfilePage","mainEntity":{"@type":"Person","name":"Chiara Cattani","url":"' + BASE + '","image":"' + BASE + 'chiara-cattani.jpg",'
          '"jobTitle":"Co-founder, Umbra Labs; statistical programmer","worksFor":{"@type":"Organization","name":"Umbra Labs","url":"https://www.umbralabs.co"},'
          '"homeLocation":{"@type":"Place","name":"The Hague, Netherlands"},"alumniOf":"University of Bologna",'
          '"knowsAbout":["Artificial intelligence","Statistical programming","Clinical trials","Demography","Dutch history","Nederlandse geschiedenis","storia olandese"],'
          '"sameAs":["https://www.linkedin.com/in/chiara-cattani","https://github.com/chiara-cattani"]}}')
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="author" content="Chiara Cattani">
<link rel="canonical" href="{canon}">
{chr(10).join(f'<link rel="alternate" hreflang="{l}" href="{BASE + sub(l)}">' for l in LANGS)}
<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta property="og:type" content="profile">
<meta property="og:title" content="Chiara Cattani">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}chiara-cattani.jpg">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head>
<body>
<nav class="wrap">{''.join(f'<a href="#{i}">{n}</a>' for i, n in t['nav'])}<span class="langs">{links}</span></nav>
<main class="wrap">
<section class="hero"><div><h1>Chiara Cattani</h1><p class="role">{t['role']}</p>{''.join(f'<p>{p}</p>' for p in t['intro'])}</div><img src="{root}chiara-cattani.jpg" width="480" height="600" alt="{t['alt']}"></section>
<h2 id="work">{heads['work']}</h2>
<div class="grid g3">{''.join(card(*c) for c in t['products'])}</div>
<h2 id="research">{heads['research']}</h2>
<div class="grid g2">{''.join(card(*c) for c in t['research'])}</div>
<h2 id="path">{heads['path']}</h2>
<div>{''.join(f'<div class="job"><span>{y}</span><div><b>{r}</b><br>{w}</div></div>' for y, r, w in t['jobs'])}</div>
<h2 id="contact">{heads['contact']}</h2>
<p>{t['contact']}</p>
</main>
<footer class="wrap">&copy; 2026 Chiara Cattani</footer>
</body>
</html>
"""


for lang in LANGS:
    out = ROOT if lang == "en" else ROOT / lang
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page(lang), encoding="utf-8", newline="\n")
urls = "".join(f"<url><loc>{u}</loc><lastmod>2026-12-22</lastmod></url>\n" for u in (u + x for u in (BASE, DEM, FER, AIR, AMP) for x in ("", "nl/", "it/")))
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n", encoding="utf-8", newline="\n")
