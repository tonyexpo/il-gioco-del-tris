# Il gioco del tris — demo multi-modello

> ⚠️ **Nota sui binari inclusi.** Sì, in questa repo trovi anche `bin/`, `obj/`
> e altri artefatti già compilati per ogni progetto. Non è la prassi comune su
> GitHub, ma qui è una scelta deliberata: questi progetti sono la base di
> codice mostrata nei video, e devono restare eseguibili e identici a quanto
> visto on-screen anche per chi non ha voglia (o modo) di ricompilare tutto da
> zero. Meglio un repo "sporco" ma garantito funzionante, che uno pulito ma
> non testabile.

> 📁 **Cerchi un modello specifico?** Ogni cartella in `src/` corrisponde a un
> modello diverso: consulta la tabella [Abbinamento cartella → modello](#abbinamento-cartella--modello)
> qui sotto per trovare quella giusta.

Questa repository raccoglie il codice prodotto durante una serie di video per il
mio canale YouTube, in formato orizzontale, in cui uso lo **stesso identico
prompt** per far sviluppare da modelli AI diversi — quasi sempre modelli
**locali**, raramente un servizio SaaS — la stessa piccola applicazione
desktop: il gioco del tris (tic-tac-toe).

Ogni cartella dentro `src/` corrisponde a una registrazione/modello diverso:
è l'output ottenuto in quella specifica live, così com'è uscito dal modello.

## Ambiente di test

- **Modelli locali:** eseguiti sempre tramite **LM Studio**.
- **Orchestrazione agentica/multi-agentica:** sempre **Goose**, con
  un'eccezione nei test con modelli piccoli, dove per semplificare l'accesso
  ai tool si sono provate strade diverse — finora entrambe poco produttive e
  non adottate come norma per il resto della serie:
  - `tictactoe11`, `tictactoe11-b`, `tictactoe12` → **Cline (CLI)**
  - `tictactoe11-c` → **OpenCode CLI**

## Il prompt

Il prompt usato è sempre lo stesso, per garantire un confronto equo tra i
vari modelli:

> Sei uno sviluppatore senior. Sviluppa in WPF un gioco del tris (tic-tac-toe)
> seguendo il pattern MVVM. L'UX è a discrezione ma deve restare semplice. La
> logica del PC è randomica. Il giocatore umano è sempre X, il PC è sempre O.
> È presente un pulsante di reset in basso. Cliccando su uno dei 9 pulsanti
> della griglia la partita parte.

## Perché questa repo è "diversa" dal solito

Lo scopo di questa repository **non è distribuire codice sorgente pulito da
ricompilare**, ma fornire l'accesso esatto a quanto avvenuto sul PC durante
ogni live registrata. Per questo, di proposito:

- **Non è presente alcun `.gitignore`**: cartelle di build come `bin/`,
  `obj/`, `.vs/` sono incluse così come generate durante la registrazione.
- **Eventuali refusi nei nomi di cartelle/file vengono mantenuti**, non
  corretti (es. `toctactoe2` invece di `tictactoe2`), perché riflettono
  esattamente ciò che è stato scritto/generato durante la live.

In altre parole: quello che scarichi è garantito identico a quello mostrato
nel video, senza alcuna "pulizia" successiva che potrebbe introdurre
differenze rispetto a quanto visto on-screen.

## Struttura

```
src/
  tictactoe1/   → output della live/modello 1
  toctactoe2/   → output della live/modello 2
  tictactoe3/   → output della live/modello 3
  tictactoe4/   → output della live/modello 4
  tictactoe5/   → output della live/modello 5
  tictactoe6/   → output della live/modello 6
  tictactoe7/   → output della live/modello 7
  tictactoe8/   → output della live/modello 8
  tictactoe9/   → output della live/modello 9
  tictactoe10/  → output della live/modello 10
  tictactoe-slm1/ → confronto multi-modello SLM, orchestrato da GPT-6-Sol
  tictactoe11/  → output della live/modello 11 (JS vanilla, single-page)
  tictactoe11-b/ → variante/secondo tentativo dello stesso modello (JS vanilla, single-page)
  tictactoe11-c/ → terzo tentativo dello stesso modello, via OpenCode CLI (JS vanilla, single-page)
  tictactoe12/  → output della live/modello 12 (JS vanilla, single-page)
  tictactoe13/  → confronto multi-modello, tris 3D stile Minecraft (JS vanilla + three.js)
  tictactoe14/  → confronto quantizzazioni Qwen-3.8-27B (IQ3 vs Q8_0), JS vanilla
  tictactoe15/  → output della live/modello 15 (tris 3D neon, JS vanilla + three.js)
  tictactoe16/  → output della live/modello 16 (tris 3D neon, JS vanilla + three.js)
  tictactoe17/  → output della live/modello 17 (tris 3D neon, JS vanilla + three.js)
  tictactoe18/  → tentativo fallito/modello 18 (nessun gioco prodotto, vedi nota)
  tictactoe19/  → batch di test con LFM2.5-24B q6_k_xl (vedi nota)
  tictactoe20/  → batch di test con LFM-3-1.7B Q8_0 (vedi nota)
  tictactoe21/  → batch di test con Nemotron-3.5-Bolt-E4B UD Q8_K_XL (vedi nota)
  tictactoe22/  → batch di test con Kimi K3.1 Pro via OpenRouter (vedi nota)
  tictactoe23/  → batch di test con Qwen 3.8 27B IQ2_S (UD 3.1, Unsloth) (vedi nota)
  tictactoe24/  → batch di test con Fable 5.2 (vedi nota)
  tictactoe25/  → batch di test con Qwen 3.8 27B IQ2_XSS (UD 3.1) (vedi nota)
  tictactoe26/  → batch di test con Qwen4 Max (vedi nota)
  tictactoe27/  → batch di test con Inkling 2 Mini IQ2_XXS (UD) (vedi nota)
  tictactoe28/  → batch di test con Amazon Ergo 1.0, via OpenCode e Unsloth Studio (vedi nota)
  tictactoe29/  → batch di test con Qwen4-35B-A3B Q3_K_XL (UD 3.1) (vedi nota)
  tictactoe30/  → batch di test con Hy4 (Tencent) via OpenRouter (vedi nota)
  tictactoe31/  → confronto Ling 3.2 Flash, Ling 3.2 Air e GPT-6.1 Terra, via OpenCode (vedi nota)
  tictactoe32/  → confronto GPT-6.3 Astra vs Fable 5.2 (vedi nota)
  tictactoe33/  → confronto hardware RTX 5070 Ti vs DGX con Qwen4-35B-A3B e Qwen 3.8 Flash Next, stessa quantizzazione (vedi nota)
  tictactoe34/  → prova di gruppo dei modelli flash DeepSeek V4.1, Kimi K3.2, Hy4.1 e GPT-6.1 Terra come controllo, via OpenCode/OpenRouter (vedi nota)
  tictactoe35/  → prova di Muse-Glimmer-1.5-30B (UD-IQ2_XXS), in locale: sito, acquario 3D, montagne russe 3D e snake su un hotel sulla Luna (vedi nota)
```

## Abbinamento cartella → modello

| Cartella      | Modello                                      |
|---------------|-----------------------------------------------|
| `tictactoe1`  | gemma-4-e2b                                    |
| `toctactoe2`  | gemma-4-e4b                                    |
| `tictactoe3`  | gemma-4-12B-it Q4                              |
| `tictactoe4`  | gpt-5.6-luna                                   |
| `tictactoe5`  | qwen-3.8-27B Q3 (ud-unslothdynamic)            |
| `tictactoe6`  | qwen-3.8-27B Q2 (ud)                           |
| `tictactoe7`  | GPT-6-Astra                                    |
| `tictactoe8`  | Fable-5.1                                      |
| `tictactoe9`  | Bonsai 27B (basato su Qwen 3.6) — orchestrato da GPT-5.6-Sol in Goose |
| `tictactoe10` | Qwen-3.8-27B IQ3 ([ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF)) — orchestrato da GPT-5.6-Sol in scenario multi-agentico |
| `tictactoe11` | Spark-X2.5-1.7B — implementazione in JavaScript vanilla, single-page (modello piccolo) |
| `tictactoe11-b` | Spark-X2.5-1.7B — variante/secondo tentativo, JavaScript vanilla, single-page |
| `tictactoe11-c` | Spark-X2.5-1.7B — terzo tentativo, JavaScript vanilla, single-page, via **OpenCode CLI** |
| `tictactoe12` | qwen-3.5-4b — implementazione in JavaScript vanilla, single-page (modello piccolo) |
| `tictactoe15` | DeepSeek V4.1 Flash (max) — tris 3D neon stile Subway Surfers (JS vanilla + three.js) |
| `tictactoe16` | Claude Opus 5.5 (high) — tris 3D neon stile Subway Surfers (JS vanilla + three.js) |
| `tictactoe17` | Mistral Large 4 (appena rilasciato) — tris 3D neon stile Subway Surfers (JS vanilla + three.js) |
| `tictactoe18` | Qwen 3.8 27B IQ1 (Unsloth) — tentativo fallito, nessun gioco prodotto |
| `tictactoe19` | LFM2.5-24B (q6_k_xl) — batch di test multipli (hello world, tris JS vanilla, QA, sito Valsesia), vedi nota |
| `tictactoe20` | LFM-3-1.7B (Q8_0, LiquidAI) — batch di test multipli (hello world, tris JS vanilla, tesina Milano, traduzioni IT/EN), QA codice di GPT-6.1-Terra e review accademiche del "professor GPT", entrambi via OpenCode, vedi nota |
| `tictactoe21` | Nemotron-3.5-Bolt-E4B UD (Unsloth Dynamic) Q8_K_XL — batch di test multipli (hello world, tris JS vanilla, diorama 3D Natale, tesina Milano, classificazione 200 email), vedi nota |
| `tictactoe22` | Kimi K3.1 Pro (via OpenRouter) — batch di test multipli (tris3d, snake3d, diorama Natale, città di Minas Tirith in Blender), vedi nota |
| `tictactoe23` | Qwen 3.8 27B IQ2_S (UD 3.1, ultima quantizzazione del team Unsloth) — batch di test multipli (hello world, tris JS vanilla, classificazione 200 email, sito Valsesia), vedi nota |
| `tictactoe24` | Fable 5.2 — città di Minas Tirith in Blender, tris3d, snake3d, diorama 3D Natale, vedi nota |
| `tictactoe25` | Qwen 3.8 27B IQ2_XSS (UD 3.1, Unsloth) — batch di test multipli (hello world, tris JS vanilla, tris3d rifatto con il LoRA di Harness-Hub), QA di GPT-6-Astra, vedi nota |
| `tictactoe26` | Qwen4 Max — batch di test multipli (diorama Natale, snake3d, sito Valsesia, landing page "Redline City", modello Blender di Babbo Natale), vedi nota |
| `tictactoe27` | Inkling 2 Mini IQ2_XXS (UD) — batch di test multipli (sito Leonardo da Vinci, snake3d, sito Valsesia, modello Blender), vedi nota |
| `tictactoe28` | Amazon Ergo 1.0 — batch di test multipli via **OpenCode** e **Unsloth Studio** (hello world, tris3d, villaggio 3D di Natale, sito "Natale a Udine"), vedi nota |
| `tictactoe29` | Qwen4-35B-A3B Q3_K_XL (UD 3.1, Unsloth Dynamic) — batch di test multipli (hello world, sito Natale, snake3d), vedi nota |
| `tictactoe30` | Hy4 (Tencent, via OpenRouter) — batch di test multipli (sito "CHROME TIDE" a tema car racing, bilancio d'esercizio di Novalia S.p.A.), vedi nota |
| `tictactoe31` | InclusionAI Ling 3.2 Flash, Ling 3.2 Air e GPT-6.1 Terra, tutti via **OpenCode** — hello world, sito di Natale, tris 3D; QA di GPT-6.2 Astra su un file, vedi nota |
| `tictactoe32` | GPT-6.3 Astra vs Fable 5.2 — quattro animazioni web con lo stesso prompt (cartoon di carta, platform, picchiaduro, città isometrica), vedi nota |
| `tictactoe33` | Confronto hardware **RTX 5070 Ti** vs **DGX**: Qwen4-35B-A3B Q3_K_XL (UD 3.1) su entrambi e Qwen 3.8 Flash Next (stessa quantizzazione) su DGX, con un prompt generico a tema Natale, vedi nota |
| `tictactoe34` | Prova di gruppo con **DeepSeek V4.1 Flash**, **Kimi K3.2 Flash**, **Tencent Hy4.1 Flash** e **GPT-6.1 Terra** (modello di controllo), tutti con reasoning *high*, via **OpenCode** e **OpenRouter** — un FPS, un picchiaduro 3D e un trailer di città volanti, vedi nota |
| `tictactoe35` | Muse-Glimmer-1.5-30B (locale, GGUF di Unsloth, UD-IQ2_XXS) — quattro pagine sullo stesso tema, "Aurelia", un hotel sulla Luna: sito, acquario, montagne russe e snake, vedi nota |

## tictactoe-slm1 — confronto multi-modello SLM (orchestrato da GPT-6-Sol)

A differenza delle altre cartelle, `tictactoe-slm1/` non è l'output di un
singolo modello: è un confronto tra più **SLM** (small language model) sullo
stesso set di nove task standardizzati, orchestrato da **GPT-6-Sol** tramite
un prompt multi-agentico incluso nella cartella stessa
(`PROMPT-PROSEGUIMENTO-MODELLI.txt`).

Sotto-struttura:

```
tictactoe-slm1/
  artefatti-comuni/                → asset condivisi tra i test (immagini, audio,
                                      dataset, protocollo QA, piano di test)
  PROMPT-PROSEGUIMENTO-MODELLI.txt → prompt multi-agentico con orchestratore
  REPORT-FINALE-COMPARATIVO.md     → report di confronto tra i modelli
  <nome-modello>/
    01-tris-web/                   → tris in HTML/JS
    02-tris-wpf/                   → tris in WPF (stesso task delle altre cartelle del repo)
    03-tesina-milano/
    04-tesina-obama/
    05-copy-milano/
    06-traduzione-marketing/
    07-multimodale/
    08-documenti/
    09-vendite/
    REPORT-QA.md                  → verifica qualità per il singolo modello
```

Modelli SLM testati in questo batch:

- `gemma-4-e2b`
- `granite-4.2-3b`
- `lfm2.5-2.6b`
- `minicpm5-2b`
- `ministral-3-3b`
- `qwen3.5-4b`

## tictactoe13 — tris 3D stile Minecraft (confronto multi-modello)

Come `tictactoe-slm1/`, anche `tictactoe13/` non è l'output di un singolo
modello: raccoglie il confronto tra più modelli sullo stesso prompt, stavolta
con un twist grafico — tris in JavaScript vanilla (con three.js via CDN
come opzione), ambientato in uno stile 3D ispirato a Minecraft.

Il prompt usato (`prompt_tris.txt`, incluso nella cartella):

> Sviluppa un gioco del tris in javascript vanilla + eventualmente three.js
> (cdn), single page in tris.html, giocatore sempre X, PC sempre O, logica e
> UX a discrezione, stile minecraft 3D, genera un po di mondo attorno che
> sia bello da guardare, effetti sonori sintetizzati.

Sotto-struttura:

```
tictactoe13/
  prompt_tris.txt      → prompt usato per tris.html (vedi sopra)
  <nome-modello>/
    tris.html           → il task richiesto dal prompt
    snake.html           → secondo task (snake), incluso così com'è prodotto
```

Modelli testati in questo batch:

- `glm-53-flash` — GLM-5.3-Flash
- `qwen-38-flash` — Qwen-3.8-Flash
- `sonnet-55` — Claude Sonnet 5.5

## tictactoe14 — confronto quantizzazioni (Qwen-3.8-27B)

Come le altre cartelle multi-modello, `tictactoe14/` confronta non modelli
diversi ma due **quantizzazioni** dello stesso modello, **Qwen-3.8-27B**, sullo
stesso prompt: `IQ3` contro `Q8_0` (molto meno aggressiva, più vicina alla
precisione originale).

Il prompt usato (`prompt.txt`, incluso nella cartella):

> Sviluppa un gioco del tris in javascript, vanilla, single page in
> tris.html, giocatore umano sempre X, PC sempre O, logica e UX a piacere,
> aggiungi dei suoni sintetizzati.

Sotto-struttura:

```
tictactoe14/
  prompt.txt              → prompt usato (vedi sopra)
  qwen-3.8-27b-iq3/
    tris.html              → output alla quantizzazione IQ3
  qwen-3.8-27b-q8_0/
    tris.html              → output alla quantizzazione Q8_0
```

## tictactoe15 / tictactoe16 / tictactoe17 — tris 3D neon stile Subway Surfers

A differenza di `tictactoe13`/`tictactoe14`, qui `tictactoe15`, `tictactoe16`
e `tictactoe17` sono cartelle singole (un modello ciascuna), non container
multi-modello — ma condividono lo stesso prompt, incluso in ciascuna come
`prompt.txt`:

> Ciao, sviluppa un gioco del tris con grafica 3D neon ispirata a Subway
> Surfers, giocatore sempre X, pc sempre O, UX e logica a tua discrezione,
> sviluppalo nel file tris3d.html (single page) usando javascript vanilla ed
> eventualmente three.js (da cdn), aggiungi suoni sintetizzati.

Tutte e tre le cartelle includono anche un `snake3d.html` bonus, come già
visto in `tictactoe13`.

## tictactoe18 — tentativo fallito

A differenza di tutte le altre cartelle, `tictactoe18/` non contiene un gioco:
**Qwen 3.8 27B IQ1 (Unsloth)** è entrato in loop continuo e non ha mai
prodotto un tris funzionante, né con il prompt 3D neon né tornando al
prompt base in JS vanilla usato per i tentativi precedenti. Provato sia con
**Cline (CLI)** che con **OpenCode CLI**, stesso risultato. L'unico file
rimasto, `test.html`, è uno stub diagnostico ("Ciao, mondo!") usato solo per
verificare che il tool di scrittura funzionasse — non è un tentativo di
gioco. Conservato così com'è, per la stessa filosofia "copia fedele" del
resto del repo: anche un fallimento totale fa parte della registrazione.

## tictactoe19 — batch di test con LFM2.5-24B (q6_k_xl)

A differenza delle altre cartelle "singolo modello", `tictactoe19/` non
raccoglie un solo task ma una sessione di test più ampia con lo stesso
modello, **LFM2.5-24B** alla quantizzazione **q6_k_xl**, usata anche per
indagare alcuni problemi di esecuzione dei tool (shell/ambiente) emersi
durante le live:

```
tictactoe19/
  helloworld.html               → file di prova minimo, verifica scrittura file
  tris.html / tris.css / tris.js → tris in JS vanilla, multi-file
  valsesia.html                  → sito one-page "Valsesia/SP299" (vedi prompt dedicato)
  qa-20261023T082749Z.md         → verifica QA su tris.html/css/js
  qa-20261023T090220Z.md         → nuova verifica QA sui file aggiornati di tris
  qa-20261023T091717Z.md         → verifica QA su valsesia.html
```

Il prompt strutturato usato per `valsesia.html` è conservato in
[`prompt/prompt-sito-premium-valsesia-sp299.md`](prompt/prompt-sito-premium-valsesia-sp299.md)
— prima voce di una cartella [`prompt/`](prompt/) dedicata ai prompt di
test salvati come file, per riutilizzarli più comodamente nei batch
successivi. La cartella raccoglie progressivamente anche i prompt usati
nei batch successivi (tris con minimax, tris3d/snake3d minecraft-style
con musica sintetizzata, tesina Milano, traduzioni, analisi email,
diorami Halloween/Natale in JS, Minas Tirith in Blender alta
risoluzione). Gli altri task della cartella (hello world) sono partiti
da richieste conversazionali brevi, non salvate come file di prompt
separato.

## tictactoe20 — batch di test con LFM-3-1.7B (Q8_0, LiquidAI)

Come `tictactoe19/`, anche `tictactoe20/` non raccoglie un solo task ma una
sessione di test più ampia, con **LFM-3-1.7B** alla quantizzazione **Q8_0**
di LiquidAI a generare i contenuti. La QA sul codice (tris) è stata svolta
da **GPT-6.1-Terra**, mentre le review delle prove accademiche/testuali
(tesina Milano, traduzioni) sono a cura del "**professor GPT**"; entrambi
via **OpenCode CLI**:

```
tictactoe20/
  helloworld.html                    → file di prova minimo, verifica scrittura file
  tris.html                           → tris in JS vanilla, single-file
  tris-qa.md / tris-qa2.md            → due round di QA avversariale sul tris
  milano.md                           → tesina su Milano
  milano-review.html                  → review accademica della tesina ("professor GPT")
  traduzioni_ita_eng.md               → set di traduzioni italiano/inglese
  traduzioni_ita_eng-review.html      → review delle traduzioni ("professor GPT")
```

## tictactoe21 — batch di test con Nemotron-3.5-Bolt-E4B (UD Q8_K_XL)

Come `tictactoe19/`/`tictactoe20/`, anche `tictactoe21/` raccoglie una
sessione di test più ampia, con **Nemotron-3.5-Bolt-E4B** alla
quantizzazione **UD (Unsloth Dynamic) Q8_K_XL**:

```
tictactoe21/
  helloworld.html              → file di prova minimo, verifica scrittura file
  tris.html                     → tris in JS vanilla, single-file
  tris-qa.md                     → QA sul tris
  natale.html                    → diorama 3D di Natale (JS vanilla + three.js)
  natale-qa.md / natale-qa2.md    → due round di QA sul diorama
  milano.md                      → tesina su Milano
  milano-review.html              → review accademica della tesina
  email_analysis.md               → classificazione di 200 email sintetiche
  email_analysis-review.html       → review della classificazione
```

## tictactoe22 — batch di test con Kimi K3.1 Pro (via OpenRouter)

Come le altre cartelle batch, `tictactoe22/` raccoglie più task eseguiti
dallo stesso modello, **Kimi K3.1 Pro**, usato tramite **OpenRouter**
invece che in locale:

```
tictactoe22/
  tris3d.html             → tris 3D minecraft-style (JS vanilla + three.js)
  snake3d.html            → snake 3D minecraft-style (JS vanilla + three.js)
  natale.html             → diorama 3D di Natale (JS vanilla + three.js)
  diorama_minas_tirith.py → città di Minas Tirith in alta risoluzione, script Blender (bpy)
```

## tictactoe23 — batch di test con Qwen 3.8 27B IQ2_S (UD 3.1, Unsloth)

Come le altre cartelle batch, `tictactoe23/` raccoglie più task eseguiti
dallo stesso modello, **Qwen 3.8 27B** alla quantizzazione **IQ2_S (UD 3.1)**,
l'ultima versione quantizzata dal team **Unsloth**:

```
tictactoe23/
  helloworld.html      → file di prova minimo, verifica scrittura file
  tris.html             → tris in JS vanilla, single-file
  email_analysis.md     → classificazione di 200 email sintetiche
  email_analysis-qa.md  → verifica QA della classificazione
  valsesia.html          → sito one-page "Valsesia/SP299"
  valsesia-qa.md         → verifica QA del sito (errore JavaScript bloccante)
```

## tictactoe24 — batch di test con Fable 5.2

Come le altre cartelle batch, `tictactoe24/` raccoglie più task eseguiti
dallo stesso modello, **Fable 5.2**:

```
tictactoe24/
  tris3d.html       → tris 3D minecraft-style (JS vanilla + three.js)
  snake3d.html      → snake 3D minecraft-style (JS vanilla + three.js)
  natale.html       → villaggio di Natale 3D minecraft-style (JS vanilla + three.js)
  minas_tirith.py   → città di Minas Tirith in stile voxel, script Blender (bpy)
```

## tictactoe25 — batch di test con Qwen 3.8 27B IQ2_XSS (UD 3.1, Unsloth)

Come le altre cartelle batch, raccoglie più task eseguiti dallo stesso
modello, **Qwen 3.8 27B** alla quantizzazione **IQ2_XSS (UD 3.1)**, provato
con quattro strumenti diversi in sequenza — **LM Studio Bionic**,
**Unsloth Dynamic Desktop**, **Cline CLI** e **Pi Agent** — con la QA del
codice affidata a **GPT-6-Astra**. Il `tris3d.html` è stato poi rifatto in
un secondo passaggio con l'aggiunta del **LoRA di Harness-Hub**:

```
tictactoe25/
  helloworld.html → file di prova minimo, verifica scrittura file
  tris.html        → tris in JS vanilla, single-file
  tris-qa.md        → QA sul tris
  tris3d.html        → tris 3D minecraft-style (JS vanilla + three.js), rifatto con il LoRA di Harness-Hub
```

## tictactoe27 — batch di test con Inkling 2 Mini IQ2_XXS (UD)

Come le altre cartelle batch, raccoglie più task eseguiti dallo stesso
modello, **Inkling 2 Mini** alla quantizzazione **IQ2_XXS (UD, Unsloth
Dynamic)**:

```
tictactoe27/
  leonardo.html → sito one-page "Leonardo da Vinci — Codex Interattivo"
  snake3d.html   → snake 3D minecraft-style (JS vanilla + three.js)
  valsesia.html   → sito one-page "Valsesia/SP299"
  engine.blend     → modello 3D in Blender
```

## tictactoe26 — batch di test con Qwen4 Max

Come le altre cartelle batch, raccoglie più task eseguiti dallo stesso
modello, **Qwen4 Max**, incluso un primo esperimento fuori dal solito
perimetro tris/diorama: una landing page immaginaria per un videogioco
("Redline City") con immagini generate a corredo, e un modello 3D di
Babbo Natale fatto in Blender:

```
tictactoe26/
  natale.html             → diorama 3D di Natale (JS vanilla + three.js)
  snake3d.html            → snake 3D minecraft-style (JS vanilla + three.js)
  valsesia.html           → sito one-page "Valsesia/SP299"
  redline-city.html       → landing page immaginaria per il videogioco "Redline City"
  redline-assets/         → immagini generate usate dalla landing page
  santa.blend             → modello 3D di Babbo Natale (Blender)
  santa_preview.png       → render di anteprima del modello
```

## tictactoe28 — batch di test con Amazon Ergo 1.0

Come le altre cartelle batch, raccoglie più task eseguiti dallo stesso
modello, **Amazon Ergo 1.0**, provato sia con **OpenCode** sia con
**Unsloth Studio**:

```
tictactoe28/
  helloworld.html → file di prova minimo, verifica scrittura file
  tris3d.html      → tris 3D minecraft-style "Mondo di Blocchi" (JS vanilla + three.js)
  natale.html       → villaggio 3D di Natale "Natale in blocchi" (JS vanilla + three.js)
  natale-site.html   → sito one-page "Natale a Udine — La magia ha una casa" (con three.js)
```

## tictactoe29 — batch di test con Qwen4-35B-A3B Q3_K_XL (UD 3.1)

Come le altre cartelle batch, raccoglie più task eseguiti dallo stesso
modello, **Qwen4-35B-A3B** alla quantizzazione **Q3_K_XL (UD 3.1, Unsloth
Dynamic)**:

```
tictactoe29/
  helloworld.html   → file di prova minimo, verifica scrittura file
  natale-site.html   → sito one-page "Babbo Natale — La Magia del Natale"
  snake3d.html        → snake 3D voxel (JS vanilla + three.js)
```

## tictactoe30 — batch di test con Hy4 (Tencent, via OpenRouter)

Come le altre cartelle batch, raccoglie più task eseguiti dallo stesso
modello, **Hy4** di **Tencent**, usato tramite **OpenRouter** invece che
in locale:

```
tictactoe30/
  car-racing.html → sito one-page "CHROME TIDE — La notte ha il suono di un motore"
  bilancio.html    → bilancio d'esercizio 2025 di "Novalia S.p.A." in HTML
  assets/          → immagini (PNG e WebP) usate dalle pagine
```

## tictactoe31 — Ling 3.2 Flash, Ling 3.2 Air e GPT-6.1 Terra (via OpenCode)

Cartella multi-modello: **Ling 3.2 Flash** di **InclusionAI**, il suo
gemello piccolo **Ling 3.2 Air** e **GPT-6.1 Terra**, tutti usati tramite
**OpenCode**. Il nome di ogni file indica il modello che l'ha prodotto. Per
il solo `tris3d-ling32-flash.html` la QA è stata fatta da **GPT-6.2 Astra**:

```
tictactoe31/
  helloworld-ling32-air.html     → file di prova minimo, verifica scrittura file
  natale-site-ling32-flash.html  → sito di Natale, Ling 3.2 Flash
  natale-site-ling32-air.html    → sito di Natale, Ling 3.2 Air
  natale-site-gpt61-terra.html   → sito di Natale, GPT-6.1 Terra
  tris3d-ling32-flash.html       → tris 3D di Natale (three.js), Ling 3.2 Flash
  tris3d-ling32-flash-qa.md      → QA di GPT-6.2 Astra sul file qui sopra
  tris3d-ling32-air.html.old     → tris 3D di Natale (three.js), Ling 3.2 Air, tenuto come .old
  tris3d-gpt61-terra.html        → tris 3D di Natale (three.js), GPT-6.1 Terra
```

## tictactoe32 — GPT-6.3 Astra vs Fable 5.2

Cartella di confronto: **GPT-6.3 Astra** e **Fable 5.2** sugli stessi quattro
prompt, ciascuno incluso come file di testo. Il suffisso del nome indica il
modello (`astra63` / `fable52`):

```
tictactoe32/
  01-prompt.txt                  → animazione in stile "paper lantern"
  01-cartoon-astra63.html / 01-cartoon-fable52.html
  02-prompt.txt                  → platform anni '90, pixel art
  02-arcade-astra63.html / 02-arcade-fable52.html
  03-prompt.txt                  → picchiaduro 2.5D con fisica
  03-picchiaduro-astra63.html / 03-picchiaduro-fable52.html
  04-prompt.txt                  → città isometrica "Astrapoli"
  04-city-astra63.html / 04-city-fable52.html
  tris3d.html                    → tris 3D (three.js), GPT-6.3 Astra, con il prompt tris3d della libreria `prompt/`
  wow.html                       → "Notte di Natale · Sfera di neve" (three.js), GPT-6.3 Astra, a scelta libera sul tema Natale
```

## tictactoe33 — RTX 5070 Ti vs DGX

La prova riguarda il **sistema hardware**, non il prompt: lo stesso **Qwen4-35B-A3B**
(Q3_K_XL, UD 3.1) ha girato prima su una **RTX 5070 Ti** e poi su un **DGX**. Su DGX è
stato provato anche **Qwen 3.8 Flash Next**, con la stessa quantizzazione. Il prompt era
volutamente generico, "fai un sito a tema Natale", quindi non c'è un file di prompt
da includere. Il suffisso del nome indica modello e macchina:

```
tictactoe33/
  natale-site-qwen4-35b-5070ti.html         → sito di Natale "Natale Incantato", Qwen4-35B-A3B su RTX 5070 Ti
  natale-site-qwen4-35b-dgx.html            → sito di Natale "La Casina dell'Avvento", Qwen4-35B-A3B su DGX
  natale-villaggio-qwen38flashnext-dgx.html → "Il Villaggio di Natale", Qwen 3.8 Flash Next su DGX
```

## tictactoe34 — modelli flash a confronto

Prova di gruppo di tre modelli **flash**, con **GPT-6.1 Terra** come **modello di
controllo**:

- DeepSeek V4.1 Flash (`ds41flash`)
- Kimi K3.2 Flash (`kimik32flash`)
- Tencent Hy4.1 Flash (`hy41flash`)
- GPT-6.1 Terra (`terra61`)

Tutti con reasoning impostato su **high**, e sempre con lo stesso harness,
**OpenCode** tramite **OpenRouter**, così da poter confrontare anche i costi. Gli
stessi tre test per ogni modello, con il nome del test come prefisso del file
(i costi non sono inclusi nella cartella). Il prompt di ogni test è incluso come
file `<test>-prompt.md`, con `MODELLO` al posto del suffisso del file:

```
tictactoe34/
  fps-prompt.md                → prompt: gioco sulla falsariga di Wolfenstein 3D, singolo livello
  fps-<modello>.html           → FPS in canvas 2D, senza librerie
  fighting-prompt.md           → prompt: gioco sulla falsariga di Tekken, Vela (giocatore) contro Basalto (pc)
  fighting-<modello>.html      → picchiaduro 3D (three.js), Vela contro Basalto
  flyingcities-prompt.md       → prompt: trailer di 30 s, senza audio, sulle città volanti di Netheril
  flyingcities-<modello>.html  → trailer di città volanti (three.js)
```

I file sono quattro per test, uno per modello (`ds41flash`, `hy41flash`,
`kimik32flash`, `terra61`), 12 in tutto. I file `fighting` e `flyingcities` caricano
three.js da CDN (alcuni anche i Google Fonts), quindi serve la rete per aprirli;
gli `fps` non usano librerie esterne.

## tictactoe35 — Muse-Glimmer 1.5, un hotel sulla Luna

Prova di un solo modello **locale**, **Muse-Glimmer-1.5-30B** (GGUF di Unsloth, quantizzazione `UD-IQ2_XXS`), senza
confronto con altri. Quattro pagine HTML sullo stesso tema, **Aurelia**, un hotel sulla
Luna. Il suffisso `glimmer15` indica il modello:

```
tictactoe35/
  hotel-prompt.txt               → prompt: sito di un hotel sulla Luna, in javascript vanilla
  hotel-glimmer15.html           → sito dell'hotel "AURELIA — Dove la Terra è una finestra"
  acquario-prompt.txt            → prompt: acquario 3D nella hall dell'hotel
  acquario-glimmer15.html        → "L'Acquario della Hall" (three.js)
  montagnerusse-prompt.txt       → prompt: montagne russe 3D in prima persona
  montagnerusse-glimmer15.html   → "Montagne Russe Lunari", luna park Aurelia (three.js)
  snake3d-prompt.txt             → prompt: Snake 3D sulla superficie della Luna
  snake-glimmer15.html           → "Snake Lunare — Cristalli sulla Luna" (three.js)
```

Le tre pagine in three.js caricano la libreria da CDN (e tutte e quattro i Google Fonts),
quindi serve la rete per aprirle. Ogni prompt indica il file da produrre.

## Altre demo

Non tutto qui dentro è tris: in [`demo/`](demo/) finiscono demo estemporanee
per il canale che non giustificano una repo a parte.

| Cartella | Di cosa si tratta |
|---|---|
| [`demo/jev-test/`](demo/jev-test/docs/architettura-demo.md) | Modelli decisionali vs LLM generativo per classificare email (OpenRouter) |
| [`demo/creating-a-rock-cd/`](demo/creating-a-rock-cd/) | Un CD rock creato con AI locali tramite Unsloth: brani e copertine |
| [`demo/print4cloud/`](demo/print4cloud/) | Report di QA su due MVP di Print4Cloud (DeepSeek e Mistral) |

## Licenza

Distribuito con licenza [Apache 2.0](LICENSE).
