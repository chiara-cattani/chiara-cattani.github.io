"""Builds nl/ and it/ of the Demographic Transition study from its English page.
Edit the English page in its own repo, then run this. Every text below must occur in it."""
import re
from pathlib import Path
D = Path(__file__).parent.parent.parent / 'Demographic-Transition-in-the-US'
BASE = 'https://chiara-cattani.github.io/'
U = BASE + 'Demographic-Transition-in-the-US/'
LANGS = {'en': 'English', 'nl': 'Nederlands', 'it': 'Italiano'}
# (English, Dutch, Italian)
TX = [
 ('>The Demographic Transition in the United States<', '>De demografische transitie in de Verenigde Staten<', '>La transizione demografica negli Stati Uniti<'),
 ('<title>The Demographic Transition in the United States -', '<title>De demografische transitie in de Verenigde Staten -', '<title>La transizione demografica negli Stati Uniti -'),
 ('og:title" content="The Demographic Transition in the United States"', 'og:title" content="De demografische transitie in de Verenigde Staten"', 'og:title" content="La transizione demografica negli Stati Uniti"'),
 ('How mortality and fertility reshaped the population of the United States between 1933 and 2021, with a 50-year forecast of life expectancy. A study by Chiara Cattani.',
  'Hoe sterfte en geboorte de bevolking van de Verenigde Staten veranderden tussen 1933 en 2021, met een prognose van de levensverwachting voor vijftig jaar. Een studie van Chiara Cattani.',
  'Come mortalità e fecondità hanno cambiato la popolazione degli Stati Uniti tra il 1933 e il 2021, con una previsione della speranza di vita a 50 anni. Uno studio di Chiara Cattani.'),
 ('Mortality and fertility, 1933 to 2021, with a 50-year forecast. A study by Chiara Cattani.', 'Sterfte en geboorte van 1933 tot 2021, met een prognose voor vijftig jaar. Een studie van Chiara Cattani.', 'Mortalità e fecondità dal 1933 al 2021, con una previsione a 50 anni. Uno studio di Chiara Cattani.'),
 ('University of Bologna (study project)', 'Universiteit van Bologna (studieproject)', 'Università di Bologna (progetto di studio)'),
 ('Read the full paper (PDF, 17 pages)', "Lees het volledige artikel (pdf, Engels, 17 pagina's)", "Leggi l'articolo completo (PDF, in inglese, 17 pagine)"),
 ('Data and R code', 'Gegevens en R-code', 'Dati e codice R'),
 ('Abstract.', 'Samenvatting.', 'Riassunto.'),
 ('This study follows the population of the United States from 1933 to 2021. It combines mortality and fertility records with data on income, work and education to see how longer lives and smaller families changed the shape of the population. Two mortality models are then compared: Lee-Carter, and Renshaw-Haberman, which adds the effect of the year of birth. The Lee-Carter model is used to project life expectancy fifty years ahead.',
  'Deze studie volgt de bevolking van de Verenigde Staten van 1933 tot 2021. Ze combineert sterfte- en geboortecijfers met gegevens over inkomen, werk en onderwijs, om te zien hoe langere levens en kleinere gezinnen de opbouw van de bevolking veranderden. Daarna worden twee sterftemodellen vergeleken: Lee-Carter en Renshaw-Haberman, dat ook het effect van het geboortejaar meeneemt. Met het Lee-Cartermodel is de levensverwachting vijftig jaar vooruit berekend.',
  "Questo studio segue la popolazione degli Stati Uniti dal 1933 al 2021. Unisce i dati su mortalità e fecondità a quelli su reddito, lavoro e istruzione, per capire come vite più lunghe e famiglie più piccole abbiano cambiato la struttura della popolazione. Poi confronta due modelli di mortalità: Lee-Carter e Renshaw-Haberman, che aggiunge l'effetto dell'anno di nascita. Con il modello di Lee-Carter la speranza di vita è proiettata a cinquant'anni di distanza."),
 ('60.9 to 79.0 years', '60,9 naar 79,0 jaar', 'Da 60,9 a 79,0 anni'),
 ('Life expectancy at birth, 1933 to 2019, before the fall to 76.4 in 2021', 'Levensverwachting bij geboorte, van 1933 tot 2019, voor de daling naar 76,4 in 2021', 'Speranza di vita alla nascita, dal 1933 al 2019, prima del calo a 76,4 nel 2021'),
 ('3.74 to 1.64 children', '3,74 naar 1,64 kinderen', 'Da 3,74 a 1,64 figli'),
 ('Children per woman, from the peak in 1957 to the low in 2020', 'Kinderen per vrouw, van de piek in 1957 tot het dieptepunt in 2020', 'Figli per donna, dal picco del 1957 al minimo del 2020'),
 ('82.4 years', '82,4 jaar', '82,4 anni'),
 ('Projected life expectancy in 2071, with an 80% interval from 79.5 to 84.5', 'Verwachte levensduur in 2071, met een 80%-interval van 79,5 tot 84,5', "Speranza di vita prevista nel 2071, con un intervallo all'80% da 79,5 a 84,5"),
 ('<h2>Longer lives</h2>', '<h2>Langere levens</h2>', '<h2>Vite più lunghe</h2>'),
 ('Life expectancy rose for almost ninety years, as medicine, public health and access to care improved. Women have lived longer than men in every year of the series. The one sharp break comes at the end: the COVID-19 pandemic took more than two years off life expectancy for both sexes between 2019 and 2021.',
  'De levensverwachting steeg bijna negentig jaar lang, doordat de geneeskunde, de volksgezondheid en de toegang tot zorg verbeterden. In elk jaar van de reeks leefden vrouwen langer dan mannen. De enige scherpe breuk komt aan het eind: door de coronapandemie daalde de levensverwachting tussen 2019 en 2021 voor beide seksen met ruim twee jaar.',
  "La speranza di vita è cresciuta per quasi novant'anni, grazie ai progressi della medicina, della sanità pubblica e dell'accesso alle cure. In ogni anno della serie le donne hanno vissuto più a lungo degli uomini. L'unica rottura netta arriva alla fine: tra il 2019 e il 2021 la pandemia di COVID-19 ha tolto più di due anni alla speranza di vita di entrambi i sessi."),
 ('Life expectancy at birth by sex, 1933-2021</b>Years. The axis starts at 55.', 'Levensverwachting bij geboorte naar sekse, 1933-2021</b>Jaren. De as begint bij 55.', "Speranza di vita alla nascita per sesso, 1933-2021</b>Anni. L'asse parte da 55."),
 ('</i>Women</span>', '</i>Vrouwen</span>', '</i>Donne</span>'),
 ('</i>Men</span>', '</i>Mannen</span>', '</i>Uomini</span>'),
 ('<h2>Smaller families</h2>', '<h2>Kleinere gezinnen</h2>', '<h2>Famiglie più piccole</h2>'),
 ('After the Second World War fertility climbed to a peak in 1957, the height of the baby boom. It then fell quickly as contraception became widely available and more women studied and worked. Since 1972 it has stayed close to or below the replacement level of 2.1 children per woman.',
  'Na de Tweede Wereldoorlog steeg het kindertal tot een piek in 1957, het hoogtepunt van de babyboom. Daarna daalde het snel, toen anticonceptie algemeen beschikbaar kwam en meer vrouwen gingen studeren en werken. Sinds 1972 ligt het rond of onder het vervangingsniveau van 2,1 kinderen per vrouw.',
  'Dopo la Seconda guerra mondiale la fecondità è salita fino al picco del 1957, il culmine del baby boom. Poi è scesa in fretta, quando i contraccettivi sono diventati facilmente disponibili e più donne hanno studiato e lavorato. Dal 1972 è rimasta vicina o inferiore al livello di sostituzione di 2,1 figli per donna.'),
 ('Total fertility rate, 1933-2021</b>Children per woman.', 'Totaal vruchtbaarheidscijfer, 1933-2021</b>Kinderen per vrouw.', 'Tasso di fecondità totale, 1933-2021</b>Figli per donna.'),
 ('<h2>A different population</h2>', '<h2>Een andere bevolking</h2>', '<h2>Una popolazione diversa</h2>'),
 ('Together these trends turned a young population into an ageing one. The baby boom can be followed through time: it is the bulge among young people in 1977, and it reaches retirement age by 2021. That matters for health care, pensions and the labour market.',
  'Samen maakten deze ontwikkelingen van een jonge bevolking een vergrijzende. De babyboom is door de tijd te volgen: in 1977 is het de verdikking bij de jongeren, in 2021 heeft die groep de pensioenleeftijd bereikt. Dat heeft gevolgen voor de zorg, de pensioenen en de arbeidsmarkt.',
  "Insieme, queste tendenze hanno trasformato una popolazione giovane in una che invecchia. Il baby boom si può seguire nel tempo: nel 1977 è il rigonfiamento tra i giovani, nel 2021 ha raggiunto l'età della pensione. Questo pesa sulla sanità, sulle pensioni e sul mercato del lavoro."),
 ('Population by age and sex</b>Millions of people in five-year age groups; the top group is 90 and over.', 'Bevolking naar leeftijd en sekse</b>Miljoenen mensen in leeftijdsgroepen van vijf jaar; de bovenste groep is 90 jaar en ouder.', 'Popolazione per età e sesso</b>Milioni di persone in fasce di cinque anni; la fascia più alta è 90 anni e oltre.'),
 ('<h2>Fifty years ahead</h2>', '<h2>Vijftig jaar vooruit</h2>', "<h2>Tra cinquant'anni</h2>"),
 ('The Lee-Carter model describes the death rate at each age with an average level and one trend over time:', 'Het Lee-Cartermodel beschrijft het sterftecijfer op elke leeftijd met een gemiddeld niveau en één ontwikkeling in de tijd:', 'Il modello di Lee-Carter descrive il tasso di mortalità a ogni età con un livello medio e una sola tendenza nel tempo:'),
 ('It explains 95.5% of the variation in the data. Extended to 2071, it points to a slow further rise in life expectancy.', 'Het verklaart 95,5% van de variatie in de gegevens. Doorgetrokken tot 2071 wijst het op een langzame verdere stijging van de levensverwachting.', 'Spiega il 95,5% della variazione nei dati. Esteso fino al 2071, indica un ulteriore lento aumento della speranza di vita.'),
 ('Life expectancy at birth, observed and projected</b>Years, both sexes together. The shaded band is the 80% prediction interval. The axis starts at 55.', 'Levensverwachting bij geboorte, waargenomen en voorspeld</b>Jaren, beide seksen samen. De gekleurde band is het 80%-voorspellingsinterval. De as begint bij 55.', "Speranza di vita alla nascita, osservata e prevista</b>Anni, i due sessi insieme. La fascia colorata è l'intervallo di previsione all'80%. L'asse parte da 55."),
 ('The errors of this model still show a pattern by year of birth. The Renshaw-Haberman model adds that cohort effect and fits better: in the comparison, made on men aged 60 to 89, its BIC is 50,423 against 96,708 for Lee-Carter (lower is better).',
  'De fouten van dit model vertonen nog een patroon naar geboortejaar. Het Renshaw-Habermanmodel voegt dat cohorteffect toe en past beter: in de vergelijking, gemaakt voor mannen van 60 tot en met 89 jaar, is de BIC 50.423 tegen 96.708 voor Lee-Carter (lager is beter).',
  "Gli errori di questo modello mostrano ancora una regolarità legata all'anno di nascita. Il modello di Renshaw-Haberman aggiunge questo effetto di coorte e si adatta meglio: nel confronto, fatto sugli uomini tra 60 e 89 anni, il suo BIC è 50.423 contro 96.708 per Lee-Carter (più basso è meglio)."),
 ('<h2>What to keep in mind</h2>', '<h2>Wat je moet weten bij deze cijfers</h2>', '<h2>Che cosa tenere presente</h2>'),
 ('The projection assumes that the past trend continues. It cannot foresee new shocks such as a pandemic.', 'De prognose gaat ervan uit dat de ontwikkeling uit het verleden doorzet. Nieuwe schokken, zoals een pandemie, kan ze niet voorzien.', 'La proiezione presuppone che la tendenza del passato continui. Non può prevedere nuovi shock, come una pandemia.'),
 ('Migration is not modelled, although it shapes the size and age of the population.', 'Migratie zit niet in het model, hoewel die de omvang en de leeftijd van de bevolking mede bepaalt.', "Le migrazioni non sono nel modello, anche se influiscono sulla dimensione e sull'età della popolazione."),
 ('The links with income, education and work are associations, not proof of cause.', 'De verbanden met inkomen, onderwijs en werk zijn samenhangen, geen bewijs voor een oorzaak.', 'I legami con reddito, istruzione e lavoro sono associazioni, non prove di causa.'),
 ('<h2>Sources</h2>', '<h2>Bronnen</h2>', '<h2>Fonti</h2>'),
 ('Mortality and population: <a', 'Sterfte en bevolking: <a', 'Mortalità e popolazione: <a'),
 ('Fertility: <a', 'Geboorte: <a', 'Fecondità: <a'),
 ('Income, employment and education: <a', 'Inkomen, werk en onderwijs: <a', 'Reddito, lavoro e istruzione: <a'),
 ('The analysis was done in R with the packages demography, forecast and StMoMo. The charts on this page are redrawn from the same data and the same Lee-Carter model; the prediction interval is simulated, so it can differ slightly from the figure in the paper. The full list of references is in the paper.',
  'De analyse is gedaan in R met de pakketten demography, forecast en StMoMo. De grafieken op deze pagina zijn opnieuw getekend uit dezelfde gegevens en hetzelfde Lee-Cartermodel; het voorspellingsinterval is gesimuleerd en kan daarom licht afwijken van de figuur in het artikel. De volledige literatuurlijst staat in het artikel.',
  "L'analisi è stata fatta in R con i pacchetti demography, forecast e StMoMo. I grafici di questa pagina sono ridisegnati dagli stessi dati e dallo stesso modello di Lee-Carter; l'intervallo di previsione è simulato, quindi può differire leggermente dalla figura dell'articolo. La bibliografia completa è nell'articolo."),
 ('<h2>How to cite</h2>', '<h2>Verwijzen naar dit onderzoek</h2>', '<h2>Come citare</h2>'),
 ('Study project, University of Bologna.', 'Studieproject, Universiteit van Bologna.', 'Progetto di studio, Università di Bologna.'),
 ("'Show the numbers'", "'Toon de cijfers'", "'Mostra i numeri'"),
 ("'Replacement level 2.1'", "'Vervangingsniveau 2,1'", "'Livello di sostituzione 2,1'"),
 ("'80% interval'", "'80%-interval'", "'intervallo 80%'"),
 ("+' to '+", "+' tot '+", "+' - '+"),
 ("'Life expectancy of women and men, 1933 to 2021'", "'Levensverwachting van vrouwen en mannen, 1933 tot 2021'", "'Speranza di vita di donne e uomini, dal 1933 al 2021'"),
 ("n:'women',end:'Women'", "n:'vrouwen',end:'Vrouwen'", "n:'donne',end:'Donne'"),
 ("n:'men',end:'Men'", "n:'mannen',end:'Mannen'", "n:'uomini',end:'Uomini'"),
 ("['Year','Women','Men']", "['Jaar','Vrouwen','Mannen']", "['Anno','Donne','Uomini']"),
 ("'Children per woman, 1933 to 2021'", "'Kinderen per vrouw, 1933 tot 2021'", "'Figli per donna, dal 1933 al 2021'"),
 ("n:'children per woman',end:'1.66'", "n:'kinderen per vrouw',end:'1,66'", "n:'figli per donna',end:'1,66'"),
 ("['Year','Children per woman']", "['Jaar','Kinderen per vrouw']", "['Anno','Figli per donna']"),
 ("'Life expectancy observed to 2021 and projected to 2071'", "'Levensverwachting, waargenomen tot 2021 en voorspeld tot 2071'", "'Speranza di vita osservata fino al 2021 e prevista fino al 2071'"),
 ("n:'observed'", "n:'waargenomen'", "n:'osservata'"),
 ("n:'projected',dash:1,end:'82.4'", "n:'voorspeld',dash:1,end:'82,4'", "n:'prevista',dash:1,end:'82,4'"),
 ("['Year','Projected','Low','High']", "['Jaar','Voorspeld','Laag','Hoog']", "['Anno','Prevista','Minimo','Massimo']"),
 ("'Population by age and sex in '", "'Bevolking naar leeftijd en sekse in '", "'Popolazione per età e sesso nel '"),
 ("['Age '+ag(i)", "['Leeftijd '+ag(i)", "['Età '+ag(i)"),
 ("' M','men']", "' mln','mannen']", "' mln','uomini']"),
 ("' M','women']", "' mln','vrouwen']", "' mln','donne']"),
 ("['Age',...", "['Leeftijd',...", "['Età',..."),
 ("p.y+' men',p.y+' women'", "p.y+' mannen',p.y+' vrouwen'", "p.y+' uomini',p.y+' donne'"),
 # decimal comma
 ("f1=v=>v.toFixed(1)", "f1=v=>v.toFixed(1).replace('.',',')", "f1=v=>v.toFixed(1).replace('.',',')"),
 ("q.y[i].toFixed(o.dec)", "q.y[i].toFixed(o.dec).replace('.',',')", "q.y[i].toFixed(o.dec).replace('.',',')"),
 ("o.band.lo[i].toFixed(1)", "f1(o.band.lo[i])", "f1(o.band.lo[i])"),
 ("o.band.hi[i].toFixed(1)", "f1(o.band.hi[i])", "f1(o.band.hi[i])"),
 ("D.tfr[i].toFixed(2)", "D.tfr[i].toFixed(2).replace('.',',')", "D.tfr[i].toFixed(2).replace('.',',')"),
 ("p.m[i].toFixed(2),p.f[i].toFixed(2)", "p.m[i].toFixed(2).replace('.',','),p.f[i].toFixed(2).replace('.',',')", "p.m[i].toFixed(2).replace('.',','),p.f[i].toFixed(2).replace('.',',')"),
]
sub = lambda l: '' if l == 'en' else l + '/'


def shell(h, lang):
    """Language links and addresses, the same way on every version."""
    up = '' if lang == 'en' else '../'
    links = ''.join(f'<a href="{(up + sub(l)) or "./"}" hreflang="{l}" lang="{l}">{n}</a>' for l, n in LANGS.items() if l != lang)
    h = re.sub(r'<nav>.*?</nav>', f'<nav><a href="{BASE + sub(lang)}">Chiara Cattani</a><span class="langs">{links}</span></nav>', h)
    alt = '\n'.join(f'<link rel="alternate" hreflang="{l}" href="{U + sub(l)}">' for l in LANGS) + f'\n<link rel="alternate" hreflang="x-default" href="{U}">'
    h = re.sub(r'(<link rel="alternate"[^>]*>\n)+', '', h)
    h = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{U + sub(lang)}">\n{alt}', h)
    h = re.sub(r'nav\{padding-top:22px;font-size:14px[^}]*\}(\.langs\{[^}]*\})?', 'nav{padding-top:22px;font-size:14px;display:flex;justify-content:space-between}.langs{display:flex;gap:16px}', h)
    if lang != 'en':
        h = h.replace('<html lang="en">', f'<html lang="{lang}">').replace('href="Report.pdf"', 'href="../Report.pdf"')
        h = h.replace(f'<footer>Chiara Cattani - <a href="{BASE}">', f'<footer>Chiara Cattani - <a href="{BASE + sub(lang)}">')
    return h


en = shell((D / 'index.html').read_text(encoding='utf8'), 'en')
(D / 'index.html').write_text(en, encoding='utf8', newline='\n')
for n, lang in enumerate(('nl', 'it'), 1):
    h = shell(en, lang)
    for row in TX:
        assert row[0] in h, row[0]
        h = h.replace(row[0], row[n])
    (D / lang).mkdir(exist_ok=True)
    (D / lang / 'index.html').write_text(h, encoding='utf8', newline='\n')
print('demographic ok')
