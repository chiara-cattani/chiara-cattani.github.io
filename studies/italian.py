"""Italian texts for the study pages. add() fills the 'it' entry of each study in studies.py."""
W, M_, B19, B21 = '#c2571a', '#2f6db5', '#8fb3dc', '#2f6db5'


def add(P, fig, leg, maps, fjs, ajs, cjs):
    sex = leg(('Donne', W), ('Uomini', M_))
    yrs = leg(('2019', B19), ('2021', B21))
    fer, air, amp = P
    url = lambda p, i: p['en']['btns'][i][1]
    fer['it'] = dict(title='Figli e longevità', sub='Avere figli costa anni di vita? E i geni contano qualcosa?',
     desc="Come il numero di figli, l'istruzione e la predisposizione genetica si legano all'età raggiunta, in 12.050 americani sopra i 50 anni. Tesi magistrale di Chiara Cattani, Università di Bologna.",
     meta='Chiara Cattani, tesi di laurea magistrale in Statistical Sciences, Università di Bologna, 2023. Relatore: Nicola Barban. Titolo originale: Investigating the Genetic and Behavioural Components of the Fertility-Longevity Trade-Off.',
     btns=[('Codice R', url(fer, 0))],
     abs="Secondo una vecchia idea della biologia, crescere dei figli richiede energia che il corpo non può più usare per mantenersi in vita. Questa tesi mette alla prova l'idea su 12.050 partecipanti allo Health and Retirement Study, una lunga indagine sugli americani sopra i 50 anni. Li segue fino alla morte o all'ultima intervista e confronta la sopravvivenza con il numero di figli, l'istruzione, lo stato civile e la predisposizione genetica. Le donne con due o tre figli avevano un rischio di morte più basso di quelle senza figli. Per gli uomini il numero di figli non faceva una differenza chiara.",
     kpi=[('12.050 persone', 'Nate tra il 1905 e il 1980; 4.226 sono morte nel corso dello studio'),
          ('19% e 22% in meno', 'Rischio di morte delle donne con due e con tre figli, rispetto alle donne senza figli'),
          ('90 e 87 anni', 'Età raggiunta dalla metà delle donne e dalla metà degli uomini')],
     body='<h2>Le donne vivono di più</h2>\n<p>Metà delle donne dello studio ha raggiunto i 90 anni. Metà degli uomini è arrivata a 87. La differenza è così grande che tutto quello che segue è calcolato separatamente per donne e uomini.</p>\n'
     + fig('c1', 'Quota di persone ancora in vita, per età', 'Percentuale, dai 70 anni in poi (stima di Kaplan-Meier).', sex)
     + '<h2>Due o tre figli</h2>\n<p>La relazione non è una linea retta. Il rischio di morte più basso è quello delle donne con due o tre figli. Con un solo figlio, o con più di tre, il rischio era più o meno lo stesso di chi non ne aveva. Una regola semplice come "più figli, vita più corta" non si adatta a questi numeri. Per gli uomini tutte le differenze sono così piccole che possono essere dovute al caso.</p>\n'
     + fig('c2', 'Rischio di morte per numero di figli', "Rispetto a chi non ha figli (1 = stesso rischio). Le linee mostrano l'intervallo al 95%; se una linea attraversa l'1, non c'è una differenza chiara. Risultati corretti per anno di nascita, istruzione, stato civile e punteggi genetici.", sex)
     + "<h2>L'istruzione conta di più</h2>\n<p>Il risultato più netto dello studio non riguarda i figli. Più alto è il livello di istruzione, più basso è il rischio di morte, sia per le donne sia per gli uomini.</p>\n"
     + fig('c3', 'Rischio di morte per livello di istruzione', 'Rispetto a chi ha un diploma di scuola superiore (1 = stesso rischio), dallo stesso modello.', sex)
     + '<h2>Una piccola parte per i geni</h2>\n<p>Un punteggio poligenico riassume in un solo numero migliaia di piccole differenze genetiche. Le donne con un punteggio più alto per la longevità hanno effettivamente vissuto un po\' di più: circa il 6% di rischio in meno per ogni deviazione standard. Il punteggio per avere più figli andava nella direzione opposta, ma questo risultato è incerto. Per gli uomini nessuno dei due punteggi mostrava un effetto chiaro.</p>\n'
     + fig('c4', 'Rischio di morte per punteggio genetico', 'Per ogni aumento di una deviazione standard del punteggio (1 = nessun effetto).', sex)
     + '''<h2>Che cosa tenere presente</h2>
<ul>
<li>Sono associazioni, non prove di causa. La salute da giovani può influire sia sul numero di figli sia sull'età raggiunta.</li>
<li>I partecipanti sono entrati nello studio dopo i 50 anni, e i dati genetici vengono da persone ancora in vita tra il 2006 e il 2012. Chi è morto giovane non c'è.</li>
<li>Le persone vedove sembrano vivere più a lungo di quelle sposate. In parte è inevitabile: più si vive, più è probabile perdere il partner.</li>
<li>I punteggi genetici sono stati costruiti per persone di origine europea, quindi l'analisi si limita a quel gruppo.</li>
<li>L'effetto di alcune variabili cambia con l'età, e il modello non lo coglie del tutto.</li>
</ul>
<h2>Metodo e dati</h2>
<p>Le curve di sopravvivenza sono stimate con il metodo di Kaplan-Meier e i rischi con modelli di Cox a rischi proporzionali, che includono anche dieci componenti principali genetiche. L'analisi è stata fatta in R. I numeri di questa pagina sono stati ricalcolati dai dati originali e coincidono con le tabelle della tesi.</p>
<p>I dati provengono dallo <a href="https://hrs.isr.umich.edu/">Health and Retirement Study</a>, finanziato dal National Institute on Aging (numero di finanziamento NIA U01AG009740) e condotto dall'Università del Michigan. I dati dei partecipanti non si possono condividere: questa pagina e il codice contengono quindi solo totali e risultati dei modelli. Chi fa ricerca può chiedere l'accesso direttamente allo studio.</p>
<h2>Come citare</h2>
<p>Cattani, C. (2023). <em>Investigating the Genetic and Behavioural Components of the Fertility-Longevity Trade-Off</em>. Tesi di laurea magistrale, Università di Bologna. https://chiara-cattani.github.io/fertility-and-longevity/</p>''',
     js=fjs('Donne', 'Uomini', ['1 figlio', '2 figli', '3 figli', 'Più di 3|figli'], ['Nessun diploma', 'College', 'Master|o oltre'],
            ['Punteggio per|longevità', 'Punteggio per|più figli'],
            ['Quota di donne e uomini ancora in vita per età', 'Età', 'Rischio di morte per numero di figli', 'Rischio di morte per livello di istruzione', 'Rischio di morte per punteggio genetico']))
    air['it'] = dict(title='Inquinamento atmosferico e mortalità per COVID-19', sub="Dove l'aria è più sporca sono morte più persone di COVID-19?",
     desc="Esposizione prolungata al particolato fine e morti per COVID-19 in 3.108 contee degli Stati Uniti nella primavera del 2020. Tesi triennale di Chiara Cattani, Università di Bologna.",
     meta="Chiara Cattani, tesi di laurea triennale in Scienze statistiche, Università di Bologna, 2021. Relatore: Massimo Ventrucci. Titolo originale: Regressione ecologica per valutare l'impatto dell'inquinamento atmosferico sulla mortalità per COVID-19.",
     btns=[('Leggi la tesi (PDF)', 'thesis.pdf'), ('Codice R', url(air, 1))],
     abs="Il particolato fine nell'aria (PM2,5) danneggia i polmoni e il cuore. Questa tesi si chiede se le contee americane con più particolato tra il 2000 e il 2016 abbiano avuto anche più morti per COVID-19 nei primi mesi della pandemia, fino al 12 maggio 2020. Confronta 3.108 contee e tiene conto di altre venti differenze tra loro, come l'età, la povertà e il tempo trascorso dal primo caso. Nel modello migliore, ogni microgrammo in più di particolato per metro cubo si accompagna al 12,6% di morti in più. Il margine di incertezza attorno a quel numero è ampio.",
     kpi=[('3.108 contee', 'Tutti gli Stati Uniti continentali tranne New York, un caso troppo estremo per un confronto'),
          ('77.754 morti', 'Segnalate fino al 12 maggio 2020; il 52% delle contee non ne aveva ancora'),
          ('+12,6%', 'Morti per COVID-19 per ogni microgrammo in più di particolato fine, con un intervallo al 95% dal 3,8% al 22,1%')],
     body="<h2>Due mappe</h2>\n<p>La mappa del particolato è graduale: valori alti a est e in California, bassi nell'ovest poco abitato. Quella della mortalità è a macchie, con picchi intorno a New York, a New Orleans e in Georgia. La domanda è quanto le due abbiano in comune.</p>\n"
     + maps('Particolato fine (PM2,5), media 2000-2016. Il giallo indica valori più alti.', 'Morti per COVID-19 per abitante fino al 12 maggio 2020, in scala logaritmica. Il giallo indica valori più alti, il grigio nessuna morte segnalata.', 'Particolato fine e mortalità per COVID-19 per contea', 'Mappe tratte dalla tesi.')
     + "<h2>A prima vista, un legame chiaro</h2>\n<p>Se si ordinano le contee per quantità di particolato e si dividono in cinque gruppi uguali, il gruppo con l'aria più sporca ha quasi otto volte le morti per abitante di quello con l'aria più pulita. Ma il confronto non è equo. L'aria è sporca dove molte persone vivono vicine, ed è proprio lì che il virus è arrivato prima.</p>\n"
     + fig('c1', 'Morti per COVID-19 per livello di particolato fine', 'Morti ogni 100.000 abitanti fino al 12 maggio 2020, senza alcuna correzione. Contee divise in cinque gruppi per PM2,5 medio (microgrammi per metro cubo). Calcolo fatto per questa pagina con i dati della tesi.')
     + "<h2>La risposta dipende dal modello</h2>\n<p>È il cuore della tesi. Il modello più semplice, corretto per venti caratteristiche, fa addirittura pensare che l'aria sporca protegga. È un campanello d'allarme, non una scoperta: quel modello ignora che gli stati sono diversi tra loro e che le contee vicine si somigliano. Quando se ne tiene conto, il legame diventa positivo e resta positivo. L'ultimo modello, in cui le contee vicine si scambiano informazione, è quello che si adatta meglio ai dati.</p>\n"
     + fig('c2', 'Variazione delle morti per COVID-19 per ogni microgrammo in più di particolato', "Quattro modelli, dal più semplice al più completo. Le linee mostrano l'intervallo al 95%. Più un modello è onesto su ciò che non sa, più l'intervallo è ampio.")
     + '''<h2>Che cosa tenere presente</h2>
<ul>
<li>I dati descrivono contee, non persone. Se nelle contee più inquinate si moriva di più, non significa che proprio chi è morto avesse respirato aria più sporca. È la cosiddetta fallacia ecologica.</li>
<li>Lo studio copre solo i primi mesi, quando i test erano pochi e il virus non era ancora arrivato in tutte le contee.</li>
<li>Qualcosa che non è stato misurato può ancora spiegare una parte del legame. Il risultato è un'associazione, non una prova di causa.</li>
</ul>
<h2>Metodo e dati</h2>
<p>Il numero di morti è modellato con regressioni di Poisson e binomiale negativa, con la popolazione della contea come offset. Il modello finale aggiunge un effetto spaziale per le contee vicine (un modello autoregressivo condizionale) e spiega l'85,4% della devianza. L'analisi è stata fatta in R con i pacchetti lme4 e mgcv.</p>
<p>I dati sono stati raccolti e pubblicati da <a href="https://github.com/wxwx1993/PM_COVID">Wu, Nethery, Sabath, Braun e Dominici</a> per il loro studio su Science Advances (2020). Uniscono le morti registrate dalla Johns Hopkins University, il particolato dell'Atmospheric Composition Analysis Group e i dati del censimento americano.</p>
<h2>Come citare</h2>
<p>Cattani, C. (2021). <em>Regressione ecologica per valutare l'impatto dell'inquinamento atmosferico sulla mortalità per COVID-19</em>. Tesi di laurea triennale, Università di Bologna. https://chiara-cattani.github.io/air-pollution-and-covid-mortality/</p>''',
     js=ajs('morti ogni 100.000', ['Più pulita', 'Più sporca'], ['Morti per COVID-19 ogni 100.000 abitanti per livello di particolato fine', 'Variazione delle morti per ogni microgrammo in più in quattro modelli'],
            ['Semplice|(Poisson)', '+ differenze|tra stati', '+ variabilità extra|(bin. negativa)', '+ contee|vicine']))
    amp['it'] = dict(title='COVID-19 e amputazioni nel diabete', sub='Che cosa è successo alle persone con diabete quando le cure ordinarie si sono interrotte?',
     desc="Amputazioni di gamba e piede tra le persone con diabete negli ospedali dello stato di New York, prima e dopo l'inizio della pandemia di COVID-19, 2019 e 2021. Studio di C. Cattani, M.V. Picciaiola e S.B. Veuskens.",
     meta='Chiara Cattani, Maria Vittoria Picciaiola e Sebastian Benno Veuskens, progetto di studio in statistica sanitaria, 2023.',
     btns=[("Leggi l'articolo (PDF, in inglese)", 'Report.pdf'), ('Dati e codice R', url(amp, 1))],
     abs="Con una buona assistenza quotidiana, nelle persone con diabete l'amputazione di un dito, del piede o della gamba spesso si può evitare. Durante la pandemia quell'assistenza era più difficile da ottenere. Questo studio confronta i ricoveri per diabete nello stato di New York nel 2019 e nel 2021. La quota di ricoveri con un'amputazione è cambiata pochissimo: circa l'11% in entrambi gli anni. Nel 2021, però, i pazienti risultavano meno gravi, e a parità di gravità registrata un'amputazione era diventata più probabile: gli odds erano più alti del 30%.",
     kpi=[('85.000 ricoveri', 'Per diabete, in 189 ospedali dello stato di New York, tra 2019 e 2021'),
          ("11,3% e 11,1%", "Quota di ricoveri con un'amputazione nel 2019 e nel 2021"),
          ('Odds +30%', "Di un'amputazione nel 2021, a parità di età, sesso, etnia e gravità registrata")],
     body='<h2>Il totale nasconde uno spostamento</h2>\n<p>A guardare solo il totale, sembra che non sia successo nulla. Ma i pazienti non erano gli stessi. Nel 2021 quelli registrati come gravi erano meno, e quelli lievi o moderati di più. Con casi più lievi ci si aspetterebbero meno amputazioni.</p>\n'
     + fig('c1', 'Gravità registrata della malattia', 'Percentuale dei ricoveri per diabete in ciascun anno.', yrs)
     + "<h2>A ogni livello, più amputazioni</h2>\n<p>Quel calo non c'è stato. A ogni livello di gravità, nel 2021 la quota di pazienti con un'amputazione era più alta che nel 2019.</p>\n"
     + fig('c2', "Ricoveri con un'amputazione, per gravità", 'Percentuale dei ricoveri di quel livello di gravità.', yrs)
     + "<p>Ci sono due modi di leggere questo dato. Forse i pazienti arrivavano davvero con piedi in condizioni peggiori di quanto dica la cartella, dopo un anno di controlli saltati. Oppure nel 2021 gli ospedali registravano la gravità in modo diverso. Con questi dati non si può distinguere tra le due spiegazioni.</p>\n<h2>Chi rischia di più</h2>\n<p>A parità di tutto il resto, gli odds di un'amputazione erano doppi per gli uomini rispetto alle donne. Il rischio cresce molto anche dopo i 50 anni. L'ospedale in sé contava poco: i pazienti dello stesso ospedale non si somigliavano molto più di quelli di ospedali diversi.</p>\n"
     + fig('c3', "Odds di un'amputazione", "Rispetto al gruppo tra parentesi (1 = stessi odds). Le linee mostrano l'intervallo al 95%. Risultati corretti anche per età, gravità e rischio di mortalità. Etnia come registrata dall'ospedale.")
     + '''<h2>Che cosa tenere presente</h2>
<ul>
<li>Il confronto è tra due anni. Non può dimostrare che la causa sia stata la pandemia.</li>
<li>I dati contano i ricoveri, non le persone: chi è stato ricoverato due volte conta due volte.</li>
<li>Glicemia, durata del diabete e altre malattie non sono presenti nei dati.</li>
</ul>
<h2>Metodo e dati</h2>
<p>Lo studio confronta tassi standardizzati tra ospedali e contee, e usa la regressione logistica e le equazioni di stima generalizzate (GEE) per tenere conto delle differenze tra i pazienti. I dati sono quelli ospedalieri pubblici e anonimizzati dello stato di New York (SPARCS). I primi due grafici sono stati fatti per questa pagina con i file di dati del repository. Questi contengono 41.114 ricoveri per il 2021, poco più dei 40.573 dell'articolo, quindi le percentuali possono differire leggermente. Gli odds sono quelli dell'articolo.</p>
<h2>Come citare</h2>
<p>Cattani, C., Picciaiola, M.V. e Veuskens, S.B. (2023). <em>The Impact of COVID-19 on the Incidence of Lower Extremity Amputations in Diabetic Patients</em>. Progetto di studio. https://chiara-cattani.github.io/COVID-19-and-Amputations/</p>''',
     js=cjs(['Lieve', 'Moderata', 'Grave', 'Estrema'], ['Gravità registrata nel 2019 e nel 2021', 'Quota di ricoveri con amputazione per gravità', 'Odds di amputazione'],
            ['2021|(2019)', 'Uomini|(donne)', 'Bianchi|(neri)', 'Altra etnia|(neri)']))
