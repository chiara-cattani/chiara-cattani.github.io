"""Builds the study pages (English, Dutch and Italian). Charts use aggregate numbers only."""
import json
from pathlib import Path
import italian
H=Path(__file__).parent;DEV=H.parent.parent;BASE='https://chiara-cattani.github.io/'
css=(H/'page.css').read_text(encoding='utf8')+"""
nav{display:flex;justify-content:space-between}.langs{display:flex;gap:16px}.sub{font-size:20px;line-height:1.4;color:var(--soft);margin:-4px 0 14px}
.maps{display:grid;grid-template-columns:1fr 1fr;gap:16px}.maps img{width:100%;height:auto;display:block}.maps p{font:14px/1.45 system-ui,"Segoe UI",sans-serif;color:var(--soft);margin:8px 0 0}@media(max-width:620px){.maps{grid-template-columns:1fr}}
.kpi b{text-wrap:balance}svg .strong{fill:var(--ink)}"""
js=(H/'charts.js').read_text(encoding='utf8').replace("'Show the numbers'","T.num")
js+=r"""
function tipbox(box){const t=document.createElement('div');t.className='tip';t.hidden=true;box.appendChild(t);return t}
function tell(t,rows){t.replaceChildren();rows.forEach(r=>{const p=document.createElement('div'),b=document.createElement('b');b.textContent=r[0];p.append(b,' '+(r[1]||''));t.appendChild(p)});t.hidden=false}
function forest(id,o){const box=document.getElementById(id),small=innerWidth<620,W=small?380:720,L=small?118:190,R=small?52:64,n=o.s.length,gap=n>1?22:0,rowH=n>1?62:46,H=26+o.rows.length*rowH+30,y0=20;
 const lg=o.log?Math.log:v=>v,x=v=>L+(lg(v)-lg(o.x0))/(lg(o.x1)-lg(o.x0))*(W-L-R),s=el(box,'svg',{viewBox:`0 0 ${W} ${H}`,role:'img','aria-label':o.label}),t=tipbox(box);
 o.xt.forEach(v=>{el(s,'line',{x1:x(v),x2:x(v),y1:y0-8,y2:H-26,stroke:v==o.ref?'#5b6068':'#e8e5de','stroke-width':v==o.ref?1.5:1});el(s,'text',{x:x(v),y:H-8,'text-anchor':'middle'},o.fx(v))});
 o.rows.forEach((r,i)=>{const c=y0+rowH*(i+.5);const w=r.l.split('|');w.forEach((q,k)=>el(s,'text',{x:L-14,y:c+5+(k-(w.length-1)/2)*16,'text-anchor':'end',class:'strong'},q));
  r.v.forEach((v,k)=>{const y=c+(k-(n-1)/2)*gap,g=el(s,'g',{});el(g,'line',{x1:x(v[1]),x2:x(v[2]),y1:y,y2:y,stroke:o.s[k].c,'stroke-width':2.5,'stroke-linecap':'round'});el(g,'circle',{cx:x(v[0]),cy:y,r:6,fill:o.s[k].c,stroke:'#fff','stroke-width':2});el(s,'text',{x:W-R+12,y:y+5,class:'strong'},o.f(v[0]));el(g,'rect',{x:L,y:y-(n>1?11:20),width:W-L,height:n>1?22:40,fill:'transparent'});
   g.addEventListener('pointermove',()=>{tell(t,[[r.l.replaceAll('|',' '),n>1?'- '+o.s[k].n:''],[o.f(v[0]),''],[o.f(v[1])+' '+T.to+' '+o.f(v[2]),T.ci]]);t.style.left=Math.min(x(v[0])/W*box.clientWidth,box.clientWidth-t.offsetWidth)+'px';t.style.top=(y+14)/H*box.clientHeight+'px'});g.addEventListener('pointerleave',()=>t.hidden=true)})});
 table(box,['',...o.s.flatMap(q=>[(q.n||T.est),T.ci])],o.rows.map(r=>[r.l.replaceAll('|',' '),...r.v.flatMap(v=>[o.f(v[0]),o.f(v[1])+' '+T.to+' '+o.f(v[2])])]))}
function bars(id,o){const box=document.getElementById(id),small=innerWidth<620,W=small?380:720,L=small?104:150,R=52,n=o.s.length,bh=20,rowH=n*(bh+2)+18,H=o.rows.length*rowH+8,s=el(box,'svg',{viewBox:`0 0 ${W} ${H}`,role:'img','aria-label':o.label}),t=tipbox(box),k=(W-L-R)/o.max;
 el(s,'line',{x1:L,x2:L,y1:0,y2:H,stroke:'#b9b5ab'});
 o.rows.forEach((r,i)=>{const top=i*rowH+9,w=r.l.split('|');w.forEach((q,j)=>el(s,'text',{x:L-12,y:top+n*(bh+2)/2+4+(j-(w.length-1)/2)*16,'text-anchor':'end',class:'strong'},q));
  r.v.forEach((v,j)=>{const y=top+j*(bh+2),w=Math.max(1,v*k),q=Math.min(4,w);const g=el(s,'g',{});el(g,'path',{d:`M${L} ${y}h${w-q}a${q} ${q} 0 0 1 ${q} ${q}v${bh-2*q}a${q} ${q} 0 0 1 ${-q} ${q}h${-(w-q)}z`,fill:o.s[j].c});el(g,'text',{x:L+w+7,y:y+15,class:'strong'},o.f(v));el(g,'rect',{x:L,y,width:W-L,height:bh,fill:'transparent'});
   g.addEventListener('pointermove',()=>{tell(t,[[o.f(v),o.s[j].n],[r.l.replaceAll('|',' '),'']]);t.style.left=Math.min((L+w+50)/W*box.clientWidth,box.clientWidth-t.offsetWidth)+'px';t.style.top=y/H*box.clientHeight+'px'});g.addEventListener('pointerleave',()=>t.hidden=true)})});
 table(box,['',...o.s.map(q=>q.n)],o.rows.map(r=>[r.l.replaceAll('|',' '),...r.v.map(o.f)]))}
const F='#c2571a',M='#2f6db5',dec=(v,d)=>v.toLocaleString(T.loc,{minimumFractionDigits:d,maximumFractionDigits:d});
"""
UI={'en':dict(num='Show the numbers',to='to',ci='95% interval',est='Estimate',loc='en-GB'),'nl':dict(num='Toon de cijfers',to='tot',ci='95%-interval',est='Schatting',loc='nl-NL'),'it':dict(num='Mostra i numeri',to='-',ci='Intervallo al 95%',est='Stima',loc='it-IT')}
LANGS={'en':'English','nl':'Nederlands','it':'Italiano'}
def leg(*a): return '<div class="legend">'+''.join(f'<span><i style="background:{c};height:10px"></i>{n}</span>' for n,c in a)+'</div>'
def fig(i,title,note,legend=''): return f'<figure><figcaption><b>{title}</b>{note}</figcaption>{legend}<div class="plot" id="{i}"></div></figure>'
def page(p,lang):
    x=p[lang];u=BASE+p['repo']+'/';sub=lambda l:'' if l=='en' else l+'/';url=u+sub(lang);up='' if lang=='en' else '../'
    home=BASE+sub(lang)
    pdf=f'<meta name="citation_pdf_url" content="{u}{p["pdf"]}">\n' if p.get('pdf') else ''
    sw='<span class="langs">'+''.join(f'<a href="{(up+sub(l)) or "./"}" hreflang="{l}" lang="{l}">{n}</a>' for l,n in LANGS.items() if l!=lang)+'</span>'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{x['title']} - Chiara Cattani</title>
<meta name="description" content="{x['desc']}">
<meta name="author" content="Chiara Cattani">
<meta name="citation_title" content="{p['ctitle']}">
{''.join(f'<meta name="citation_author" content="{a}">'+chr(10) for a in p['authors'])}<meta name="citation_publication_date" content="{p['year']}">
{pdf}<link rel="canonical" href="{url}">
{chr(10).join(f'<link rel="alternate" hreflang="{l}" href="{u+sub(l)}">' for l in LANGS)}
<link rel="alternate" hreflang="x-default" href="{u}">
<meta property="og:type" content="article">
<meta property="og:title" content="{x['title']}">
<meta property="og:description" content="{x['desc']}">
<meta property="og:url" content="{url}">
<style>{css}</style>
</head>
<body>
<nav><a href="{home}">Chiara Cattani</a>{sw}</nav>
<main>
<h1>{x['title']}</h1>
<p class="sub">{x['sub']}</p>
<p class="meta">{x['meta']}</p>
<div class="btns">{''.join(f'<a href="{(up+h) if "://" not in h else h}">{n}</a>' for n,h in x['btns'])}</div>
<section class="abstract"><p><strong>{dict(en='Abstract',nl='Samenvatting',it='Riassunto')[lang]}.</strong> {x['abs']}</p></section>
<div class="kpis">{''.join(f'<div class="kpi"><b>{a}</b><span>{b}</span></div>' for a,b in x['kpi'])}</div>
{x['body'].replace('@@',up)}
</main>
<footer>Chiara Cattani - <a href="{home}">chiara-cattani.github.io</a></footer>
<script>
const T={json.dumps(UI[lang],ensure_ascii=False)};
{js}
{x['js']}
</script>
<noscript><style>.plot{{display:none}}</style></noscript>
</body>
</html>
'''
P=[]
# ---------------- 1. fertility and longevity
KW="0.955,0.949,0.942,0.931,0.922,0.912,0.897,0.88,0.863,0.845,0.826,0.801,0.783,0.754,0.723,0.688,0.649,0.613,0.571,0.525,0.486,0.447,0.396,0.344,0.298,0.259,0.211,0.171,0.137"
KM_="0.941,0.93,0.919,0.906,0.894,0.877,0.861,0.841,0.824,0.801,0.777,0.748,0.713,0.679,0.64,0.6,0.551,0.494,0.443,0.4,0.355,0.297,0.254,0.204,0.17,0.135,0.104,0.071,0.052"
def fjs(w,m,L,E,G,lab):
    return f'''const A=Array.from({{length:29}},(_,i)=>70+i),KW=[{KW}].map(v=>v*100),KM=[{KM_}].map(v=>v*100),two=[{{n:'{w}',c:F}},{{n:'{m}',c:M}}],f2=v=>dec(v,2);
table(lines('c1',{{label:'{lab[0]}',x0:70,x1:98,y0:0,y1:100,yt:[0,25,50,75,100],xt:[70,75,80,85,90,95],dec:0,s:[{{x:A,y:KW,c:F,n:'% {w.lower()}',end:'{w}'}},{{x:A,y:KM,c:M,n:'% {m.lower()}',end:'{m}'}}]}}),['{lab[1]}','{w} (%)','{m} (%)'],A.map((v,i)=>[v,dec(KW[i],1),dec(KM[i],1)]));
const h={{log:1,x0:.45,x1:1.6,xt:[.5,.75,1,1.5],ref:1,fx:v=>dec(v,v==1?0:v==.5||v==1.5?1:2),f:f2}};
forest('c2',{{...h,x0:.6,x1:1.4,xt:[.6,.8,1,1.2,1.4],fx:v=>dec(v,1),label:'{lab[2]}',s:two,rows:[{{l:'{L[0]}',v:[[1.061,.878,1.281],[1.071,.872,1.314]]}},{{l:'{L[1]}',v:[[.815,.688,.964],[.924,.774,1.102]]}},{{l:'{L[2]}',v:[[.779,.655,.926],[.945,.788,1.133]]}},{{l:'{L[3]}',v:[[.937,.791,1.111],[.920,.765,1.107]]}}]}});
forest('c3',{{...h,label:'{lab[3]}',s:two,rows:[{{l:'{E[0]}',v:[[1.355,1.215,1.512],[1.365,1.214,1.536]]}},{{l:'{E[1]}',v:[[.735,.647,.835],[.786,.697,.887]]}},{{l:'{E[2]}',v:[[.651,.528,.802],[.560,.479,.655]]}}]}});
forest('c4',{{...h,x0:.88,x1:1.12,xt:[.9,1,1.1],fx:v=>dec(v,1),label:'{lab[4]}',s:two,rows:[{{l:'{G[0]}',v:[[.944,.897,.993],[.998,.944,1.055]]}},{{l:'{G[1]}',v:[[1.041,.993,1.092],[1.039,.987,1.093]]}}]}});'''
RF='https://github.com/chiara-cattani/fertility-and-longevity'
P.append(dict(repo='fertility-and-longevity',year='2023',ctitle='Investigating the Genetic and Behavioural Components of the Fertility-Longevity Trade-Off',authors=['Chiara Cattani'],
en=dict(title='Fertility and Longevity',sub='Does having children cost years of life, and do our genes play a part?',desc="How number of children, education and genetic predisposition relate to the age people reach, in 12,050 Americans over 50. Master's thesis by Chiara Cattani, University of Bologna.",
 meta="Chiara Cattani, master's thesis in Statistical Sciences, University of Bologna, 2023. Supervisor: Nicola Barban. Original title: Investigating the Genetic and Behavioural Components of the Fertility-Longevity Trade-Off.",
 btns=[('R code',RF)],
 abs="An old idea in biology says that raising offspring takes energy that the body cannot spend on keeping itself alive. This thesis tests that idea on 12,050 participants of the Health and Retirement Study, a long-running survey of Americans over 50. It follows them until death or the last interview, and relates survival to the number of children, education, marital status and genetic predisposition. Women with two or three children had a lower risk of dying than women without children. For men the number of children made no clear difference.",
 kpi=[('12,050 people','Born between 1905 and 1980; 4,226 of them died during the study'),('19% and 22% lower','Risk of dying for women with two and with three children, compared with women without children'),('90 and 87 years','Age reached by half of the women and half of the men')],
 body='<h2>Women live longer</h2>\n<p>Of the women in the study, half reached the age of 90. Of the men, half reached 87. Because the two sexes differ this much, everything below was worked out separately for women and men.</p>\n'
 +fig('c1','Share of people still alive, by age','Percent, from age 70 (Kaplan-Meier estimate).',leg(('Women','#c2571a'),('Men','#2f6db5')))
 +'<h2>Two or three children</h2>\n<p>The relationship is not a straight line. Women with two or three children had the lowest risk of dying. With one child, or with more than three, the risk was about the same as without children. A simple rule of "more children, shorter life" does not fit these numbers. For men, all the differences are small enough to be chance.</p>\n'
 +fig('c2','Risk of dying by number of children','Compared with people without children (1 = same risk). Lines show the 95% interval; if a line crosses 1, there is no clear difference. Adjusted for year of birth, education, marital status and genetic scores.',leg(('Women','#c2571a'),('Men','#2f6db5')))
 +'<h2>Education matters more</h2>\n<p>The clearest pattern in the study has nothing to do with children. The higher the level of education, the lower the risk of dying, for women and for men.</p>\n'
 +fig('c3','Risk of dying by education','Compared with people with a high school diploma (1 = same risk), from the same model.',leg(('Women','#c2571a'),('Men','#2f6db5')))
 +'<h2>A small part for the genes</h2>\n<p>A polygenic score adds up thousands of small genetic differences into one number. Women with a higher score for longevity did live somewhat longer: about 6% less risk for each step of one standard deviation. The score for having more children pointed the other way, but that result is not certain. For men, neither score showed a clear effect.</p>\n'
 +fig('c4','Risk of dying by genetic score','For each increase of one standard deviation in the score (1 = no effect).',leg(('Women','#c2571a'),('Men','#2f6db5')))
 +'''<h2>What to keep in mind</h2>
<ul>
<li>These are associations, not proof of cause. Health early in life can influence both the number of children and the age someone reaches.</li>
<li>Participants joined after the age of 50, and the genetic data come from people who were still alive between 2006 and 2012. People who died young are missing.</li>
<li>Widowed people appear to live longer than married people. That is at least partly built in: the longer you live, the more likely you are to lose a partner.</li>
<li>The genetic scores were built for people of European ancestry, so the analysis is limited to that group.</li>
<li>The effect of some variables changes with age, which the model does not fully capture.</li>
</ul>
<h2>Method and data</h2>
<p>Survival curves were estimated with the Kaplan-Meier method, and risks with Cox proportional hazards models that also include ten genetic principal components. The analysis was done in R. The numbers on this page were calculated again from the original data and agree with the tables in the thesis.</p>
<p>The data come from the <a href="https://hrs.isr.umich.edu/">Health and Retirement Study</a>, which is sponsored by the National Institute on Aging (grant number NIA U01AG009740) and conducted by the University of Michigan. The records of participants may not be shared, so this page and the code contain only totals and model results. Researchers can request access from the study itself.</p>
<h2>How to cite</h2>
<p>Cattani, C. (2023). <em>Investigating the Genetic and Behavioural Components of the Fertility-Longevity Trade-Off</em>. Master's thesis, University of Bologna. https://chiara-cattani.github.io/fertility-and-longevity/</p>''',
 js=fjs('Women','Men',['1 child','2 children','3 children','More than 3|children'],['No degree','College degree','Advanced degree'],['Score for|longevity','Score for|more children'],['Share of women and men still alive by age','Age','Risk of dying by number of children','Risk of dying by education','Risk of dying by genetic score'])),
nl=dict(title='Kindertal en levensduur',sub='Kosten kinderen levensjaren, en spelen onze genen een rol?',desc='Hoe kindertal, opleiding en erfelijke aanleg samenhangen met de leeftijd die mensen bereiken, bij 12.050 Amerikanen boven de 50. Masterscriptie van Chiara Cattani, Universiteit van Bologna.',
 meta='Chiara Cattani, masterscriptie Statistical Sciences, Universiteit van Bologna, 2023. Begeleider: Nicola Barban. Oorspronkelijke titel: Investigating the Genetic and Behavioural Components of the Fertility-Longevity Trade-Off.',
 btns=[('R-code',RF)],
 abs='Volgens een oud idee uit de biologie kost het grootbrengen van nakomelingen energie die het lichaam niet meer in zijn eigen onderhoud kan steken. Deze scriptie toetst dat idee bij 12.050 deelnemers aan de Health and Retirement Study, een langlopend onderzoek onder Amerikanen boven de 50. Zij zijn gevolgd tot hun overlijden of het laatste interview. Hun overleving is vergeleken met kindertal, opleiding, burgerlijke staat en erfelijke aanleg. Vrouwen met twee of drie kinderen hadden een lager sterfterisico dan vrouwen zonder kinderen. Bij mannen maakte het kindertal geen duidelijk verschil.',
 kpi=[('12.050 mensen','Geboren tussen 1905 en 1980; 4.226 van hen overleden tijdens het onderzoek'),('19% en 22% lager','Sterfterisico van vrouwen met twee en met drie kinderen, vergeleken met vrouwen zonder kinderen'),('90 en 87 jaar','Leeftijd die de helft van de vrouwen en de helft van de mannen bereikte')],
 body='<h2>Vrouwen leven langer</h2>\n<p>Van de vrouwen in het onderzoek werd de helft 90 jaar. Van de mannen werd de helft 87. Omdat het verschil zo groot is, is alles hieronder apart berekend voor vrouwen en mannen.</p>\n'
 +fig('c1','Deel van de mensen dat nog leeft, naar leeftijd','Procent, vanaf 70 jaar (Kaplan-Meierschatting).',leg(('Vrouwen','#c2571a'),('Mannen','#2f6db5')))
 +'<h2>Twee of drie kinderen</h2>\n<p>Het verband is geen rechte lijn. Vrouwen met twee of drie kinderen hadden het laagste sterfterisico. Met één kind, of met meer dan drie, was het risico ongeveer even groot als zonder kinderen. Een simpele regel als "meer kinderen, korter leven" past niet bij deze cijfers. Bij mannen zijn alle verschillen zo klein dat ze op toeval kunnen berusten.</p>\n'
 +fig('c2','Sterfterisico naar kindertal','Vergeleken met mensen zonder kinderen (1 = even groot risico). De lijnen geven het 95%-interval; loopt een lijn over de 1, dan is er geen duidelijk verschil. Gecorrigeerd voor geboortejaar, opleiding, burgerlijke staat en genetische scores.',leg(('Vrouwen','#c2571a'),('Mannen','#2f6db5')))
 +'<h2>Opleiding telt zwaarder</h2>\n<p>Het duidelijkste patroon in dit onderzoek gaat niet over kinderen. Hoe hoger de opleiding, hoe lager het sterfterisico, bij vrouwen en bij mannen.</p>\n'
 +fig('c3','Sterfterisico naar opleiding','Vergeleken met mensen met een diploma van de middelbare school (1 = even groot risico), uit hetzelfde model.',leg(('Vrouwen','#c2571a'),('Mannen','#2f6db5')))
 +'<h2>Een kleine rol voor de genen</h2>\n<p>Een polygene score telt duizenden kleine genetische verschillen op tot één getal. Vrouwen met een hogere score voor een lang leven leefden inderdaad iets langer: ongeveer 6% minder risico per stap van één standaarddeviatie. De score voor meer kinderen wees de andere kant op, maar dat resultaat is onzeker. Bij mannen had geen van beide scores een duidelijk effect.</p>\n'
 +fig('c4','Sterfterisico naar genetische score','Per toename van één standaarddeviatie in de score (1 = geen effect).',leg(('Vrouwen','#c2571a'),('Mannen','#2f6db5')))
 +'''<h2>Wat je moet weten bij deze cijfers</h2>
<ul>
<li>Het gaat om samenhang, niet om bewijs voor een oorzaak. Gezondheid op jonge leeftijd kan zowel het kindertal als de levensduur beïnvloeden.</li>
<li>Deelnemers stapten in na hun vijftigste, en de genetische gegevens komen van mensen die tussen 2006 en 2012 nog leefden. Wie jong overleed, ontbreekt.</li>
<li>Weduwen en weduwnaars lijken langer te leven dan gehuwden. Dat komt voor een deel vanzelf: hoe ouder je wordt, hoe groter de kans dat je een partner verliest.</li>
<li>De genetische scores zijn gemaakt voor mensen van Europese afkomst. De analyse beperkt zich daarom tot die groep.</li>
<li>Het effect van sommige kenmerken verandert met de leeftijd. Dat vangt het model niet helemaal.</li>
</ul>
<h2>Methode en gegevens</h2>
<p>De overlevingscurven zijn geschat met de Kaplan-Meiermethode en de risico's met Cox-modellen, waarin ook tien genetische hoofdcomponenten zijn opgenomen. De analyse is gedaan in R. De cijfers op deze pagina zijn opnieuw berekend uit de oorspronkelijke gegevens en komen overeen met de tabellen in de scriptie.</p>
<p>De gegevens komen uit de <a href="https://hrs.isr.umich.edu/">Health and Retirement Study</a>, die wordt gefinancierd door het National Institute on Aging (subsidienummer NIA U01AG009740) en uitgevoerd door de University of Michigan. Gegevens van deelnemers mogen niet worden gedeeld. Deze pagina en de code bevatten daarom alleen totalen en modeluitkomsten. Onderzoekers kunnen zelf toegang aanvragen.</p>
<h2>Verwijzen naar dit onderzoek</h2>
<p>Cattani, C. (2023). <em>Investigating the Genetic and Behavioural Components of the Fertility-Longevity Trade-Off</em>. Masterscriptie, Universiteit van Bologna. https://chiara-cattani.github.io/fertility-and-longevity/</p>''',
 js=fjs('Vrouwen','Mannen',['1 kind','2 kinderen','3 kinderen','Meer dan 3|kinderen'],['Geen diploma','College','Master of|hoger'],['Score voor|lang leven','Score voor|meer kinderen'],['Deel van de vrouwen en mannen dat nog leeft naar leeftijd','Leeftijd','Sterfterisico naar kindertal','Sterfterisico naar opleiding','Sterfterisico naar genetische score']))))
# ---------------- 2. air pollution
def ajs(un,q,lab,mods): return f'''const f1=v=>dec(v,1),pc=v=>(v>0?'+':v<0?'\\u2212':'')+dec(Math.abs(v),1)+'%';
bars('c1',{{label:'{lab[0]}',max:42,f:f1,s:[{{n:'{un}',c:M}}],rows:[[4.9,'{q[0]}|2.1 - 5.8'],[9.8,'5.8 - 8.1'],[11.3,'8.1 - 9.5'],[20.1,'9.5 - 10.7'],[38.1,'{q[1]}|10.7 - 15.8']].map(r=>({{l:T.loc!='en-GB'?r[1].replace(/(\\d)\\.(\\d)/g,'$1,$2'):r[1],v:[r[0]]}}))}});
forest('c2',{{label:'{lab[1]}',x0:-7,x1:24,xt:[-5,0,5,10,15,20],ref:0,fx:v=>(v>0?'+':v<0?'\\u2212':'')+Math.abs(v)+'%',f:pc,s:[{{n:'',c:M}}],rows:[{{l:'{mods[0]}',v:[[-4.2,-4.7,-3.7]]}},{{l:'{mods[1]}',v:[[11.2,9.9,12.5]]}},{{l:'{mods[2]}',v:[[5.7,.8,10.9]]}},{{l:'{mods[3]}',v:[[12.6,3.8,22.1]]}}]}});'''
RA='https://github.com/chiara-cattani/air-pollution-and-covid-mortality'
def maps(a,b,t,n): return f'<figure><figcaption><b>{t}</b>{n}</figcaption><div class="maps"><div><img src="@@map-pm25.png" width="1000" height="642" loading="lazy" alt="{a}"><p>{a}</p></div><div><img src="@@map-mortality.png" width="1000" height="642" loading="lazy" alt="{b}"><p>{b}</p></div></div></figure>'
P.append(dict(repo='air-pollution-and-covid-mortality',year='2021',pdf='thesis.pdf',ctitle="Regressione ecologica per valutare l'impatto dell'inquinamento atmosferico sulla mortalità per COVID-19",authors=['Chiara Cattani'],
en=dict(title='Air Pollution and COVID-19 Mortality',sub='Did more people die of COVID-19 in places with dirtier air?',desc="Long-term exposure to fine particles and COVID-19 deaths in 3,108 counties of the United States in the spring of 2020. Bachelor's thesis by Chiara Cattani, University of Bologna.",
 meta="Chiara Cattani, bachelor's thesis in Statistical Sciences, University of Bologna, 2021. Supervisor: Massimo Ventrucci. Original title: Regressione ecologica per valutare l'impatto dell'inquinamento atmosferico sulla mortalità per COVID-19.",
 btns=[('Read the thesis (PDF, in Italian)','thesis.pdf'),('R code',RA)],
 abs='Fine dust in the air (PM2.5) harms the lungs and the heart. This thesis asks whether American counties with more fine dust between 2000 and 2016 also had more deaths from COVID-19 in the first months of the pandemic, up to 12 May 2020. It compares 3,108 counties and takes twenty other differences between them into account, such as age, poverty and the time since the first case. In the best model, every extra microgram of fine dust per cubic metre goes with 12.6% more deaths. The margin around that number is wide.',
 kpi=[('3,108 counties','All of the mainland United States except New York City, which was too extreme to compare'),('77,754 deaths','Reported up to 12 May 2020; 52% of the counties had none yet'),('+12.6%','COVID-19 deaths for each extra microgram of fine dust, with a 95% interval from 3.8% to 22.1%')],
 body='<h2>Two maps</h2>\n<p>The fine dust map is smooth: high in the east and in California, low in the empty west. The mortality map is patchy, with peaks around New York, New Orleans and in Georgia. The question is how much the two have in common.</p>\n'
 +maps('Fine dust (PM2.5), average 2000-2016. Yellow is more.','COVID-19 deaths per inhabitant up to 12 May 2020, on a logarithmic scale. Yellow is more, grey is no deaths reported.','Fine dust and COVID-19 mortality by county','Maps from the thesis.')
 +'<h2>At first sight, a clear link</h2>\n<p>When the counties are sorted by fine dust and split into five equal groups, the group with the dirtiest air has almost eight times as many deaths per inhabitant as the cleanest. But that comparison is not fair. Dirty air is found where many people live close together, and that is also where the virus arrived first.</p>\n'
 +fig('c1','COVID-19 deaths by level of fine dust','Deaths per 100,000 inhabitants up to 12 May 2020, without any correction. Counties in five groups by average PM2.5 (micrograms per cubic metre). Calculated for this page from the data of the thesis.')
 +'<h2>The answer depends on the model</h2>\n<p>This is the heart of the thesis. The simplest model, corrected for twenty characteristics, even suggests that dirty air protects. That is a warning, not a finding: the model ignores that states differ and that neighbouring counties resemble each other. Once those are taken into account, the link turns positive and stays positive. The last model, which lets neighbouring counties inform each other, fits best.</p>\n'
 +fig('c2','Change in COVID-19 deaths for each extra microgram of fine dust','Four models, from simple to complete. Lines show the 95% interval. The more honest the model is about what it does not know, the wider the interval.')
 +'''<h2>What to keep in mind</h2>
<ul>
<li>The data describe counties, not people. That people in dirtier counties died more often does not show that the people who died had breathed dirtier air. This is known as the ecological fallacy.</li>
<li>The study covers only the first months, when testing was limited and the virus had not yet reached every county.</li>
<li>Something that was not measured can still explain part of the link. The result is an association, not proof of cause.</li>
</ul>
<h2>Method and data</h2>
<p>The number of deaths was modelled with Poisson and negative binomial regression, with the population of the county as offset. The final model adds a spatial effect for neighbouring counties (a conditional autoregressive model) and explains 85.4% of the deviance. The analysis was done in R with the packages lme4 and mgcv.</p>
<p>The data were collected and published by <a href="https://github.com/wxwx1993/PM_COVID">Wu, Nethery, Sabath, Braun and Dominici</a> for their study in Science Advances (2020). They combine deaths from Johns Hopkins University, fine dust from the Atmospheric Composition Analysis Group and figures from the US Census.</p>
<h2>How to cite</h2>
<p>Cattani, C. (2021). <em>Regressione ecologica per valutare l'impatto dell'inquinamento atmosferico sulla mortalità per COVID-19</em>. Bachelor's thesis, University of Bologna. https://chiara-cattani.github.io/air-pollution-and-covid-mortality/</p>''',
 js=ajs('deaths per 100,000',['Cleanest','Dirtiest'],['COVID-19 deaths per 100,000 by level of fine dust','Change in deaths per extra microgram in four models'],['Simple|(Poisson)','+ differences|between states','+ extra spread|(neg. binomial)','+ neighbouring|counties'])),
nl=dict(title='Luchtvervuiling en sterfte aan COVID-19',sub='Stierven er meer mensen aan COVID-19 op plekken met vuilere lucht?',desc='Langdurige blootstelling aan fijnstof en sterfte aan COVID-19 in 3.108 Amerikaanse county\'s in het voorjaar van 2020. Bachelorscriptie van Chiara Cattani, Universiteit van Bologna.',
 meta="Chiara Cattani, bachelorscriptie Statistical Sciences, Universiteit van Bologna, 2021. Begeleider: Massimo Ventrucci. Oorspronkelijke titel: Regressione ecologica per valutare l'impatto dell'inquinamento atmosferico sulla mortalità per COVID-19.",
 btns=[('Lees de scriptie (pdf, in het Italiaans)','thesis.pdf'),('R-code',RA)],
 abs="Fijnstof in de lucht (PM2,5) is slecht voor longen en hart. Deze scriptie onderzoekt of Amerikaanse county's met meer fijnstof tussen 2000 en 2016 ook meer sterfte aan COVID-19 hadden in de eerste maanden van de pandemie, tot 12 mei 2020. Het onderzoek vergelijkt 3.108 county's en houdt rekening met twintig andere verschillen, zoals leeftijd, armoede en de tijd sinds de eerste besmetting. In het beste model hangt elke extra microgram fijnstof per kubieke meter samen met 12,6% meer sterfte. De marge rond dat getal is groot.",
 kpi=[("3.108 county's",'Het hele vasteland van de Verenigde Staten, behalve New York City, dat te extreem was om te vergelijken'),('77.754 doden',"Gemeld tot 12 mei 2020; 52% van de county's had er nog geen"),('+12,6%','Sterfte aan COVID-19 per extra microgram fijnstof, met een 95%-interval van 3,8% tot 22,1%')],
 body='<h2>Twee kaarten</h2>\n<p>De kaart van het fijnstof verloopt geleidelijk: veel in het oosten en in Californië, weinig in het lege westen. De kaart van de sterfte is grillig, met pieken rond New York, New Orleans en in Georgia. De vraag is hoeveel die twee met elkaar te maken hebben.</p>\n'
 +maps('Fijnstof (PM2,5), gemiddelde 2000-2016. Geel is meer.','Sterfte aan COVID-19 per inwoner tot 12 mei 2020, op een logaritmische schaal. Geel is meer, grijs is geen gemelde sterfte.','Fijnstof en sterfte aan COVID-19 per county','Kaarten uit de scriptie.')
 +"<h2>Op het eerste gezicht een duidelijk verband</h2>\n<p>Verdeel de county's naar fijnstof in vijf even grote groepen, en de groep met de vuilste lucht heeft bijna acht keer zoveel doden per inwoner als de schoonste. Maar die vergelijking is niet eerlijk. Vuile lucht vind je waar veel mensen dicht op elkaar wonen, en juist daar kwam het virus het eerst aan.</p>\n"
 +fig('c1','Sterfte aan COVID-19 naar hoeveelheid fijnstof',"Doden per 100.000 inwoners tot 12 mei 2020, zonder correctie. County's in vijf groepen naar gemiddelde PM2,5 (microgram per kubieke meter). Voor deze pagina berekend uit de gegevens van de scriptie.")
 +"<h2>Het antwoord hangt af van het model</h2>\n<p>Dit is de kern van de scriptie. Het eenvoudigste model, gecorrigeerd voor twintig kenmerken, wekt zelfs de indruk dat vuile lucht beschermt. Dat is een waarschuwing en geen ontdekking: het model negeert dat staten verschillen en dat buurcounty's op elkaar lijken. Zodra je daar rekening mee houdt, wordt het verband positief, en dat blijft het. Het laatste model, waarin buurcounty's informatie met elkaar delen, past het best.</p>\n"
 +fig('c2','Verandering in sterfte aan COVID-19 per extra microgram fijnstof','Vier modellen, van eenvoudig naar volledig. De lijnen geven het 95%-interval. Hoe eerlijker een model is over wat het niet weet, hoe breder het interval.')
 +'''<h2>Wat je moet weten bij deze cijfers</h2>
<ul>
<li>De gegevens gaan over county's, niet over personen. Dat er in vuilere county's meer mensen stierven, bewijst niet dat juist de overledenen vuilere lucht hadden ingeademd. Dit heet de ecologische fout.</li>
<li>Het onderzoek gaat alleen over de eerste maanden, toen er weinig werd getest en het virus nog niet overal was.</li>
<li>Iets wat niet is gemeten, kan een deel van het verband verklaren. Het gaat om samenhang, niet om bewijs voor een oorzaak.</li>
</ul>
<h2>Methode en gegevens</h2>
<p>Het aantal doden is gemodelleerd met Poisson- en negatief-binomiale regressie, met de bevolking van de county als offset. Het laatste model voegt een ruimtelijk effect toe voor buurcounty's (een conditioneel autoregressief model) en verklaart 85,4% van de deviantie. De analyse is gedaan in R met de pakketten lme4 en mgcv.</p>
<p>De gegevens zijn verzameld en gepubliceerd door <a href="https://github.com/wxwx1993/PM_COVID">Wu, Nethery, Sabath, Braun en Dominici</a> voor hun studie in Science Advances (2020). Ze combineren sterfte van Johns Hopkins University, fijnstof van de Atmospheric Composition Analysis Group en cijfers van de US Census.</p>
<h2>Verwijzen naar dit onderzoek</h2>
<p>Cattani, C. (2021). <em>Regressione ecologica per valutare l'impatto dell'inquinamento atmosferico sulla mortalità per COVID-19</em>. Bachelorscriptie, Universiteit van Bologna. https://chiara-cattani.github.io/air-pollution-and-covid-mortality/</p>''',
 js=ajs('doden per 100.000',['Schoonst','Vuilst'],['Sterfte aan COVID-19 per 100.000 naar hoeveelheid fijnstof','Verandering in sterfte per extra microgram in vier modellen'],['Eenvoudig|(Poisson)','+ verschillen|tussen staten','+ extra spreiding|(neg. binomiaal)',"+ buurcounty\\'s"]))))
# ---------------- 3. amputations
def cjs(sv,lab,o): return f'''const y2=[{{n:'2019',c:'#8fb3dc'}},{{n:'2021',c:M}}],pc=v=>dec(v,1)+'%',f2=v=>dec(v,2);
bars('c1',{{label:'{lab[0]}',max:54,f:pc,s:y2,rows:[{{l:'{sv[0]}',v:[9.7,13.4]}},{{l:'{sv[1]}',v:[37.6,47.8]}},{{l:'{sv[2]}',v:[44.5,32.5]}},{{l:'{sv[3]}',v:[8.1,6.2]}}]}});
bars('c2',{{label:'{lab[1]}',max:28,f:pc,s:y2,rows:[{{l:'{sv[0]}',v:[.46,1.04]}},{{l:'{sv[1]}',v:[6.21,8.06]}},{{l:'{sv[2]}',v:[15.98,17.19]}},{{l:'{sv[3]}',v:[21.86,24.66]}}]}});
forest('c3',{{log:1,label:'{lab[2]}',x0:.75,x1:2.4,xt:[.8,1,1.5,2],ref:1,fx:v=>dec(v,v%1?1:0),f:f2,s:[{{n:'',c:M}}],rows:[{{l:'{o[0]}',v:[[1.30,1.24,1.37]]}},{{l:'{o[1]}',v:[[2.02,1.92,2.13]]}},{{l:'{o[2]}',v:[[1.40,1.33,1.48]]}},{{l:'{o[3]}',v:[[1.18,1.11,1.26]]}}]}});'''
RC='https://github.com/chiara-cattani/COVID-19-and-Amputations'
P.append(dict(repo='COVID-19-and-Amputations',year='2023',pdf='Report.pdf',ctitle='The Impact of COVID-19 on the Incidence of Lower Extremity Amputations in Diabetic Patients',authors=['Chiara Cattani','Maria Vittoria Picciaiola','Sebastian Benno Veuskens'],
en=dict(title='COVID-19 and Diabetic Amputations',sub='What happened to people with diabetes when ordinary care was interrupted?',desc='Leg and foot amputations among people with diabetes in New York State hospitals before and after the start of the COVID-19 pandemic, 2019 and 2021. Study by C. Cattani, M.V. Picciaiola and S.B. Veuskens.',
 meta='Chiara Cattani, Maria Vittoria Picciaiola and Sebastian Benno Veuskens, study project in health statistics, 2023.',
 btns=[('Read the paper (PDF)','Report.pdf'),('Data and R code',RC)],
 abs='Good daily care can often prevent the amputation of a toe, foot or leg in people with diabetes. During the pandemic that care was harder to get. This study compares hospital stays for diabetes in New York State in 2019 and 2021. The share of stays with an amputation hardly changed: about 11% in both years. But patients were recorded as less severely ill in 2021, and at the same recorded severity an amputation had become more likely: the odds were 30% higher.',
 kpi=[('85,000 hospital stays','For diabetes, in 189 hospitals in New York State, in 2019 and 2021 together'),('11.3% and 11.1%','Share of stays with an amputation in 2019 and in 2021'),('30% higher odds','Of an amputation in 2021, comparing patients of the same age, sex, race and recorded severity')],
 body='<h2>The total hides a shift</h2>\n<p>Looking only at the total, nothing seems to have happened. But the patients were not the same. In 2021, fewer of them were recorded as severely ill, and more as minor or moderate. With milder cases, you would expect fewer amputations.</p>\n'
 +fig('c1','Recorded severity of illness','Percent of hospital stays for diabetes in each year.',leg(('2019','#8fb3dc'),('2021','#2f6db5')))
 +'<h2>At every level, more amputations</h2>\n<p>That drop did not come. At each level of severity, a larger share of patients had an amputation in 2021 than in 2019.</p>\n'
 +fig('c2','Stays with an amputation, by severity','Percent of the stays at that level of severity.',leg(('2019','#8fb3dc'),('2021','#2f6db5')))
 +'<p>There are two ways to read this. Patients may really have arrived with worse feet than their file suggests, after a year of missed check-ups. Or hospitals may have recorded severity differently in 2021. These data cannot tell the two apart.</p>\n<h2>Who runs the greatest risk</h2>\n<p>With everything else equal, the odds of an amputation were twice as high for men as for women. The risk also rises steeply after the age of 50. The hospital itself mattered little: patients in the same hospital hardly resembled each other more than patients in different ones.</p>\n'
 +fig('c3','Odds of an amputation','Compared with the group in brackets (1 = same odds). Lines show the 95% interval. Adjusted for age, severity and risk of mortality as well. Race as recorded by the hospital.')
 +'''<h2>What to keep in mind</h2>
<ul>
<li>The comparison is between two years. It cannot prove that the pandemic was the cause.</li>
<li>The records count hospital stays, not people: someone who was admitted twice counts twice.</li>
<li>Blood sugar, the duration of the diabetes and other illnesses are not in the data.</li>
</ul>
<h2>Method and data</h2>
<p>The study compares standardised rates between hospitals and counties, and uses logistic regression and generalised estimating equations (GEE) to take differences between patients into account. The data are the public, de-identified hospital records of New York State (SPARCS). The first two charts were made for this page from the data files in the repository. These hold 41,114 stays for 2021, slightly more than the 40,573 in the paper, so percentages can differ a little. The odds are those of the paper.</p>
<h2>How to cite</h2>
<p>Cattani, C., Picciaiola, M.V. and Veuskens, S.B. (2023). <em>The Impact of COVID-19 on the Incidence of Lower Extremity Amputations in Diabetic Patients</em>. Study project. https://chiara-cattani.github.io/COVID-19-and-Amputations/</p>''',
 js=cjs(['Minor','Moderate','Major','Extreme'],['Recorded severity of illness in 2019 and 2021','Share of stays with an amputation by severity','Odds of an amputation'],['2021|(2019)','Men|(women)','White|(Black)','Other race|(Black)'])),
nl=dict(title='COVID-19 en amputaties bij diabetes',sub='Wat gebeurde er met mensen met diabetes toen de gewone zorg stokte?',desc='Amputaties aan been en voet bij mensen met diabetes in ziekenhuizen in de staat New York, voor en na het begin van de coronapandemie, 2019 en 2021. Studie van C. Cattani, M.V. Picciaiola en S.B. Veuskens.',
 meta='Chiara Cattani, Maria Vittoria Picciaiola en Sebastian Benno Veuskens, studieproject gezondheidsstatistiek, 2023.',
 btns=[('Lees het artikel (pdf, Engels)','Report.pdf'),('Gegevens en R-code',RC)],
 abs='Met goede dagelijkse zorg is de amputatie van een teen, voet of been bij mensen met diabetes vaak te voorkomen. Tijdens de pandemie was die zorg moeilijker te krijgen. Deze studie vergelijkt ziekenhuisopnames voor diabetes in de staat New York in 2019 en 2021. Het deel van de opnames met een amputatie veranderde nauwelijks: ongeveer 11% in beide jaren. Maar patiënten stonden in 2021 als minder ernstig ziek geregistreerd, en bij dezelfde geregistreerde ernst was een amputatie waarschijnlijker geworden: de odds lagen 30% hoger.',
 kpi=[('85.000 opnames','Voor diabetes, in 189 ziekenhuizen in de staat New York, in 2019 en 2021 samen'),('11,3% en 11,1%','Deel van de opnames met een amputatie in 2019 en in 2021'),('30% hogere odds','Op een amputatie in 2021, bij patiënten met dezelfde leeftijd, sekse, etniciteit en geregistreerde ernst')],
 body='<h2>Het totaal verbergt een verschuiving</h2>\n<p>Wie alleen naar het totaal kijkt, ziet geen verschil. Maar de patiënten waren niet dezelfde. In 2021 stonden er minder als ernstig ziek geregistreerd, en meer als licht of matig. Bij lichtere gevallen verwacht je minder amputaties.</p>\n'
 +fig('c1','Geregistreerde ernst van de ziekte','Procent van de opnames voor diabetes in elk jaar.',leg(('2019','#8fb3dc'),('2021','#2f6db5')))
 +'<h2>Op elk niveau meer amputaties</h2>\n<p>Die daling bleef uit. Op elk niveau van ernst kreeg in 2021 een groter deel van de patiënten een amputatie dan in 2019.</p>\n'
 +fig('c2','Opnames met een amputatie, naar ernst','Procent van de opnames op dat niveau.',leg(('2019','#8fb3dc'),('2021','#2f6db5')))
 +'<p>Je kunt dit op twee manieren lezen. Misschien kwamen patiënten echt met slechtere voeten binnen dan hun dossier laat zien, na een jaar van gemiste controles. Of ziekenhuizen registreerden de ernst in 2021 anders. Met deze gegevens is dat verschil niet te zien.</p>\n<h2>Wie loopt het grootste risico</h2>\n<p>Bij verder gelijke kenmerken waren de odds op een amputatie voor mannen twee keer zo hoog als voor vrouwen. Ook na het vijftigste jaar stijgt het risico sterk. Het ziekenhuis zelf maakte weinig uit: patiënten in hetzelfde ziekenhuis leken nauwelijks meer op elkaar dan patiënten in verschillende ziekenhuizen.</p>\n'
 +fig('c3','Odds op een amputatie','Vergeleken met de groep tussen haakjes (1 = gelijke odds). De lijnen geven het 95%-interval. Ook gecorrigeerd voor leeftijd, ernst en sterfterisico. Etniciteit zoals geregistreerd door het ziekenhuis.')
 +'''<h2>Wat je moet weten bij deze cijfers</h2>
<ul>
<li>De studie vergelijkt twee jaren. Ze kan niet bewijzen dat de pandemie de oorzaak was.</li>
<li>De gegevens tellen opnames, geen personen: wie twee keer werd opgenomen, telt twee keer mee.</li>
<li>Bloedsuiker, de duur van de diabetes en andere ziekten zitten niet in de gegevens.</li>
</ul>
<h2>Methode en gegevens</h2>
<p>De studie vergelijkt gestandaardiseerde cijfers van ziekenhuizen en county's, en gebruikt logistische regressie en gegeneraliseerde schattingsvergelijkingen (GEE) om rekening te houden met verschillen tussen patiënten. De gegevens zijn de openbare, geanonimiseerde ziekenhuisgegevens van de staat New York (SPARCS). De eerste twee grafieken zijn voor deze pagina gemaakt uit de gegevensbestanden in de repository. Die bevatten 41.114 opnames voor 2021, iets meer dan de 40.573 in het artikel, dus percentages kunnen licht verschillen. De odds komen uit het artikel.</p>
<h2>Verwijzen naar dit onderzoek</h2>
<p>Cattani, C., Picciaiola, M.V. en Veuskens, S.B. (2023). <em>The Impact of COVID-19 on the Incidence of Lower Extremity Amputations in Diabetic Patients</em>. Studieproject. https://chiara-cattani.github.io/COVID-19-and-Amputations/</p>''',
 js=cjs(['Licht','Matig','Ernstig','Extreem'],['Geregistreerde ernst in 2019 en 2021','Deel van de opnames met een amputatie naar ernst','Odds op een amputatie'],['2021|(2019)','Mannen|(vrouwen)','Wit|(zwart)','Anders|(zwart)']))))
italian.add(P,fig,leg,maps,fjs,ajs,cjs)
for p in P:
    d=DEV/p['repo']
    for l in LANGS:
        h=page(p,l);assert '—' not in h and '–' not in h,p['repo']
        o=d if l=='en' else d/l;o.mkdir(parents=True,exist_ok=True);(o/'index.html').write_text(h,encoding='utf8',newline='\n')
    (d/'.nojekyll').write_text('')
    print(p['repo'],'ok')
