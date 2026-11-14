# QA — valsesia.html

**Esito: non conforme, con errore JavaScript bloccante.**

La pagina contiene la struttura narrativa e le 17 località, ma lo script si interrompe prima di attivare le interazioni principali. Anche dopo la correzione del blocco iniziale restano difetti nel percorso, nelle scene sticky, nella navigazione e nei contenuti.

## Ambito e verifiche eseguite

- Requisiti: `C:\temp\prompt-sito-premium-valsesia-sp299.md`.
- File: `C:\temp\tictactoe23\valsesia.html`.
- SHA-256: `39f51439fb2939c569ccd2f05b110ecc25e0dca59d5041482a6b7e5085f5764f`.
- Lettura integrale e confronto con il prompt; controlli automatici su immagini, ancore, identificativi e sintassi JavaScript.
- Esecuzione dello script in Node con un DOM minimo simulato per riprodurre il primo errore. Non è un test in browser.
- Non eseguiti rendering, screenshot, misure effettive del contrasto, prove alle quattro larghezze richieste o richieste HTTP alle risorse. I rischi di layout sono indicati come tali; non viene certificata la raggiungibilità attuale dei link.
- I numeri di riga si riferiscono alla versione identificata dall'hash.

## Risultati sintetici

| Requisito | Esito |
| --- | --- |
| File unico, CSS e JS incorporati, nessun framework | Conforme strutturalmente |
| Un solo h1, lingua italiana, viewport | Conforme |
| 17 località nel contenuto e 17 selettori ordinati nel dialogo | Presenti; selezione non operativa |
| Identificativi HTML univoci e ancore statiche con destinazione esistente | Conforme; il posizionamento richiede correzioni |
| Almeno 8 foto differenti dell'elenco autorizzato | 10 autorizzate, più 1 non autorizzata |
| Hero con priorità alta e senza lazy loading | Conforme |
| Percorso animato continuo e due intrecci | Non conforme |
| Due scene sticky | Presenti in CSS; animazioni/fasi non funzionanti |
| Dialogo e pulsanti della galleria | Non operativi a causa dell'errore iniziale |
| Indicatore persistente di avanzamento | Presente ma bloccato |
| Fallback per immagini fallite | Assente |
| Reduced motion e assenza di JS | Supporto parziale, da verificare dopo le correzioni |
| Come arrivare, fonti e dicitura Concept indipendente | Presenti |

## P0 — Blocco funzionale

### QA-01 — ReferenceError durante l'avvio

**Righe 902–928, in particolare 906:** `bindStickyScene()` chiama `$$$(phaseSel)`, ma gli helper definiti sono solo `$` e `$$`.

Riprodotto nel test di esecuzione: `ReferenceError: $$$ is not defined`.

L'eccezione si verifica alla prima chiamata per `sesia-sticky`. L'esecuzione dell'IIFE termina prima della registrazione dei gestori del dialogo, della galleria e dello scroll e prima delle chiamate di inizializzazione dei percorsi.

**Conseguenze:** “Esplora la 299” non apre il dialogo; precedente/successivo della galleria non funzionano; le path SVG restano senza geometria; avanzamento e navigazione dinamica non si aggiornano. Lo scroll nativo e le ancore HTML rimangono disponibili. L'IntersectionObserver, registrato prima dell'errore, può ancora gestire le apparizioni.

**Correzione:** usare l'helper corretto e rieseguire l'intero flusso. Questa sola modifica non risolve i problemi successivi.

## P1 — Difetti sostanziali

### QA-02 — Le fasi sticky non possono avanzare

**Righe 902–928:** la funzione non restituisce `scene`; pertanto `stickyScenes` diventa un array vuoto dopo `.filter(Boolean)`. Inoltre `start = rect.top - navH` e `(start - rect.top) / total` si riducono a `-navH / total`: per la normale altezza della scena il progresso viene sempre limitato a zero.

**Righe 484–498:** gli elementi `.phase` sono paragrafi che contengono `h3` e altri `p`, struttura HTML non valida. Il parser chiude automaticamente i paragrafi: titoli e descrizioni non appartengono alle fasi come previsto dal sorgente.

Non è implementato alcun aggiornamento scroll-driven di `transform` sulle fotografie: i commenti e `will-change` non producono il movimento lento e lo zoom richiesti.

**Correzione:** contenitori `div`/`article`, restituzione della scena, progresso calcolato rispetto all'ingresso nella zona sticky e trasformazioni effettive delle foto. Evitare che `.reveal.in` renda visibili anche le fasi non attive. Per reduced motion e no-JS usare una disposizione statica leggibile.

### QA-03 — Percorso discontinuo, marker immobile e intrecci insufficienti

**Righe 800–805:** ogni curva parte dal bordo sinistro al 78% dell'altezza della sezione ed esce dal bordo destro al 34%; non si raccorda alla sezione successiva. I progressi sono calcolati separatamente.

**Righe 796, 827–855:** `r.dots` resta sempre vuoto. Il ramo che sposta il marker non viene mai eseguito; ogni nuovo layout aggiunge altre coppie di cerchi senza registrarli.

**Righe 110 e 349–350:** il percorso è a livello 1 e i wrapper di contenuto a livello 2. Non emerge una costruzione dei due intrecci davanti/dietro le fotografie richiesta dal prompt; il livello unico mantiene il percorso sotto i wrapper.

**Righe 810–813 e 482:** per l'SVG dentro la scena Sesia vengono usate le dimensioni dell'intera sezione, non quelle del suo contenitore sticky.

**Correzione:** raccordare le estremità, sincronizzare il progresso, conservare i marker creati e progettare esplicitamente segmenti davanti/dietro le immagini.

### QA-04 — Nomi geografici e contenuti non aderenti al prompt

- **Righe 7, 386, 403–407, 679, 729 e altre:** l'intero asse è presentato come SP299. Il prompt richiede “la 299”, distinguendo la presenza di tratti SS299 e provinciali.
- **Righe 637–639:** “Aerostati sul Monte Rosa” presenta un'attività non documentata dalle fonti fornite; immagine e link rimandano genericamente ad Alagna. Rimuovere o documentare con una fonte pertinente.
- **Righe 667–668:** “L'asolo Biellese” e il ramo che si staccherebbe da Prato Sesia non sono supportati dal prompt. Limitarsi al Biellese come territorio vicino e possibile deviazione, senza inventare un itinerario.
- **Righe 543–547, 647, 753, 1046:** la fiera del bestiame è trattata come tema accertato, proprio ciò che il prompt vieta di dedurre dal solo nome del file. Serve riscontro esplicito o un testo neutro su Campertogno.
- **Righe 634–635:** il percorso ciclopedonale Balmuccia–Alagna viene descritto come tratto di SP299; la fotografia del Sesia e ponte di Morca viene attribuita al tratto Balmuccia–Alagna. Separare strada, ciclabile e soggetto fotografico.
- **Riga 678:** “Sei paesi” nella chiusura contraddice il viaggio complessivo di 17 tappe.

Sono invece corretti l'arrivo ad Alagna, l'appartenenza di Riva Valdobbia al suo comune e la quota di 4554 m riferita alla Capanna Regina Margherita sulla Punta Gnifetti, con accesso alpinistico. Per maggiore aderenza, esplicitare il 2019 e il nome completo del sito UNESCO dei Sacri Monti del Piemonte e della Lombardia.

### QA-05 — Foto e collegamenti non pertinenti

**Riga 642:** `https://visitvalsesiavercelli.it/wp-content/uploads/2023/01/A9A09621.jpg` non appartiene ai 12 URL consentiti. Sostituire con un'immagine pertinente dell'elenco, ad esempio `trekking-1.jpg`.

**Righe 645–647:** la scheda della fiera di Campertogno usa la fotografia del Sacro Monte e il collegamento a Varallo. È una discrepanza verificabile direttamente nel codice.

Sono presenti 15 elementi `img`, 11 URL distinti, dei quali 10 autorizzati. Nessun gestore `error` nasconde le icone delle immagini fallite: lo sfondo CSS da solo non soddisfa il fallback richiesto.

### QA-06 — Navigazione alle tappe e layout mobile da correggere

**Righe 47, 1055–1065:** `scroll-margin-top` è applicato alle sezioni, ma le destinazioni `t-01`–`t-17` sono link, figure, articoli, titoli o div. Non hanno una compensazione propria per l'header fisso; `scrollIntoView({block:'start'})` può nasconderle sotto la navigazione.

**Righe 573–581:** `t-17` avvolge anche `t-16`, che identifica la foto delle case Walser ad Alagna anziché il testo di Riva Valdobbia. Le due destinazioni non distinguono chiaramente le tappe e manca un'evidenziazione della selezione.

**Righe 302–326:** l'header mobile dispone i tre comandi in colonna, ma l'offset dichiarato scende a 64/56 px senza misurare l'altezza effettiva. Rischio concreto di sovrapposizione da verificare a 768 e 390 px.

**Righe 317–318:** nel dialogo mobile la lista ha `order:-1`, quindi precede visivamente l'intestazione e il pulsante di chiusura; con 17 tappe la chiusura può finire lontano dalla prima schermata.

## P2 — Qualità, accessibilità e prestazioni

- **Bridge verso Varallo, righe 131 e 438–445:** `.bridge` è un link inline senza `display:block`; altezza minima e composizione della foto assoluta non sono affidabili come previste. `figcaption` è inoltre fuori da un `figure`. Correggere e controllare il rendering.
- **Geometrie, righe 843, 955, 986:** vengono rilette durante ogni aggiornamento scroll; il caricamento font è ascoltato su `docEl.fonts` anziché `document.fonts`. Il ResizeObserver richiede un tick ma non ricostruisce il percorso.
- **Header, righe 971–976 e 1175:** il primo listener scroll imposta `tickingScroll=true`; quello della navigazione controlla subito `!tickingScroll`, saltando normalmente l'aggiornamento. Integrare `updateNav()` nel tick unico.
- **Indicatore, righe 936–943:** mancano i capitoli “Il viaggio”, “Da vivere” e chiusura; dopo Monte Rosa continua a riportare quel nome. “Le porte” mostra 02–06 invece di 01–06.
- **Immagini:** nessuna delle 15 ha attributi `width`/`height`; non c'è `aspect-ratio`. Alcuni contenitori riservano spazio, altri no: possibile instabilità del layout al caricamento.
- **Dialogo, riga 734:** `role="tablist"` senza tab, tabpanel, stato selezionato e comportamento tastiera coerenti. Usare una lista di normali pulsanti oppure implementare il pattern completo.
- **Testi, riga 407:** spiegazione del segno grafico e del suo passaggio davanti/dietro gli elementi, contro la richiesta di evitare spiegazioni tecniche delle animazioni.
- **Refusi:** “camina” (516), “Progreso” (767), “sono riprodotto” (713), “ciclopath” (635 e 705). `showStop()` antepone “La ” alle descrizioni delle prime sei tappe, generando frasi come “La La porta” e “La Il grande nodo”.
- **Crediti:** attribuzione generica e fonti presenti, ma manca l'esplicita precisazione che le immagini sono riferimenti per l'anteprima di test e che gli URL pubblici non costituiscono licenza.

## Ordine di intervento e criteri di riesame

1. Eliminare il ReferenceError e verificare l'assenza di ulteriori errori in browser.
2. Ricostruire fasi sticky, movimento delle foto, marker e continuità/intrecci del percorso.
3. Correggere contenuti geografici, immagini e link non pertinenti.
4. Verificare tutte le 17 selezioni, ritorno del focus, Esc, ancore e comandi della galleria.
5. Provare 1440, 1024, 768 e 390 px, reduced motion, JavaScript disabilitato e fallimento di un'immagine.

**Firma QA:** GPT-6 Astra — OpenAI (`openai/gpt-6-astra`)  
**Data:** 13 novembre 2026
