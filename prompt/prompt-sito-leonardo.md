# Prompt: sito interattivo "Leonardo da Vinci" (benchmark modelli locali)

Copia tutto quello che sta sotto la riga e incollalo nel modello.

---

Sei uno sviluppatore front-end creativo di alto livello. Crea un sito web **one-page**, moderno, animato e interattivo, dedicato a **Leonardo da Vinci**. Lo stile è quello di un'interfaccia da videogioco / "sistema operativo" (boot da terminale, HUD con numeri e coordinate, glitch, sezioni numerate), ma reinterpretato in chiave rinascimentale: al posto di un telefono futuristico c'è un **Uomo Vitruviano interattivo**, e al posto dei neon c'è un mondo di pergamena, inchiostro e metallo antico.

## Consegna tecnica (vincolante)
- **Un solo file `index.html`** con CSS e JavaScript inline. Nessun build, nessun npm, nessuna immagine esterna.
- JavaScript vanilla. Sono ammesse solo queste librerie da CDN (versione fissata): `https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js` e `.../ScrollTrigger.min.js`. Three.js è facoltativo (vedi bonus). Se una libreria non serve, non includerla.
- Tutta la grafica è **SVG inline, CSS e canvas 2D**: disegni, ingranaggi, macchine, uomo vitruviano, texture. Niente immagini binarie.
- Font da Google Fonts: **Cinzel** (titoli), **IM Fell English** o **Cormorant Garamond** (testo), **JetBrains Mono** (HUD e log). Fallback `serif` / `monospace`.
- Testi in **italiano**. Responsive (mobile e desktop). Rispetta `prefers-reduced-motion`. Contrasto leggibile, focus visibile sui pulsanti.
- Rispondi con **solo il codice completo** del file, in un unico blocco. Niente spiegazioni, niente placeholder tipo "// qui il resto", niente TODO. Il file deve funzionare aprendolo con doppio clic.

## Palette (terra, ma viva)
Il riferimento è il colore della punta d'argento di Leonardo dopo secoli: l'argento ossidato che vira al bruno caldo. Non fare un marrone spento: deve avere contrasto e carattere.
- Sfondo scuro: `#1a110a` (bruno inchiostro), `#120b06`
- Pergamena: `#f1e0bd`, `#d9bf8a`
- Argento ossidato / seppia: `#8a6a43`, `#b38a52`
- Terra di Siena bruciata: `#a2481f`
- Ocra dorata (accento principale): `#e8a21c`
- Rosso sanguigna (accento forte, per glitch ed errori): `#c8321e`
- Verderame (accento freddo, per gli stati "OK"): `#3fae95`
Definiscili come variabili CSS in `:root` e usali ovunque.

## Concept e sezioni
Menu fisso con sette voci numerate, scroll fluido tra le ancore:
1. **Intro** — schermata di caricamento con righe tipo terminale, scritte in parte in **scrittura speculare** (come i taccuini di Leonardo):
   `> avvio codex_os v1452`, `> accordo il liuto ........ OK`, `> mescolo i pigmenti ..... OK`, `> calibro le proporzioni .. 100%`.
   Contatore `INTRO 000%` che sale fino a 100, coordinate `X 0.00 Y 0.00 Z 0.00` che cambiano col mouse, pulsante `AUDIO ON/OFF`, invito `SCORRI` animato. Poi il titolo grande "LEONARDO DA VINCI — pittore, ingegnere, anatomista, inventore" con effetto glitch/ink-bleed.
2. **Cosa faceva** (invenzioni e discipline) — carte che si rivelano allo scroll: Pittura, Anatomia, Ingegneria, Idraulica, Volo, Architettura, Musica. Ogni carta ha un piccolo disegno SVG animato (ingranaggio che gira, ala dell'ornitottero che batte, onda d'acqua, ecc.).
3. **Competenze** — barre/anelli a stile "skill tree" da RPG (Osservazione, Sperimentazione, Disegno, Matematica, Curiosità…) con valori che si riempiono allo scroll, più un riquadro "⚠ Avvertenze" ironico (es. "Lascia le opere incompiute. Scrive al contrario.").
4. **Opere** — griglia di 4–6 opere (Gioconda, Ultima Cena, Dama con l'ermellino, Uomo Vitruviano, Codice Atlantico, Annunciazione) disegnate come **schizzi SVG stilizzati** in stile punta d'argento, con tilt 3D al passaggio del mouse e scheda di dettaglio (anno, tecnica, curiosità) al click.
5. **Taccuini** (al posto di "Social") — elenco di link/schede verso i luoghi e i codici (Codice Atlantico, Codice Leicester, Vinci, Amboise…) con hover animato. Link a `#`.
6. **Manifesto** — citazione grande che appare parola per parola allo scroll, ad es. "La semplicità è la suprema sofisticazione" e "Studia prima la scienza, poi segui la pratica che nasce da essa".
7. **Contatti** — **form a 3 step** (Chi sei / Il progetto / Come ti ricontatto) intitolato "Scrivi alla bottega", con validazione e una conferma finale animata (non serve backend: mostra solo il messaggio di invio). Pulsante "Chatta con me" a `#`.
Footer: "TORNA SU ↑", "Privacy e cookie" (`#`).

## Il pezzo forte: Uomo Vitruviano interattivo
Al posto del "telefono" dell'originale, nella sezione intro e in una sezione fissa laterale/di sfondo c'è un grande **Uomo Vitruviano in SVG**, dentro cerchio e quadrato.
- Braccia e gambe nelle due posizioni (4 + 4 pose) si **interpolano** seguendo il mouse (o l'inclinazione del telefono con `deviceorientation`, se disponibile).
- Durante lo scroll il disegno si **traccia da solo** (`stroke-dashoffset`) e poi si riempie con una texture a tratteggio.
- Cerchio e quadrato ruotano lentamente; compaiono righe di quota e misure (`1/8 dell'altezza`, `4 palmi = 1 piede`…) che cambiano in tempo reale.
- Click sull'uomo: attiva "modalità anatomia" (sovrappone scheletro/linee muscolari) o "modalità macchina" (compaiono ingranaggi attorno).

## Effetti e interazioni (devono esserci tutti)
- **Cursore personalizzato** a forma di punta d'argento / penna, che lascia una scia d'inchiostro breve su un canvas 2D.
- **Sfondo vivo**: canvas 2D con carta/pergamena granulosa, schizzi di macchine volanti e ingranaggi che si muovono con leggero parallax rispetto al mouse.
- **Glitch / ink-bleed** sui titoli (keyframes CSS: sdoppiamento, tremolio, colore rosso sanguigna) e `neon-flicker` ridotto sul logo.
- **Transizioni di sezione**: dissolvenza con effetto "pagina di taccuino che si gira" (clip-path o mask).
- **Rivelazioni allo scroll** con GSAP ScrollTrigger (o IntersectionObserver se non usi GSAP).
- **Ticker orizzontale** in basso con frasi di Leonardo che scorrono all'infinito.
- **Audio** generato con Web Audio API (nessun file): un breve pizzico di corda tipo liuto per click e hover, e un drone leggero di sottofondo. Parte **solo dopo un click** sul pulsante AUDIO, spento di default.
- **Indicatore di avanzamento** a lato (anello o barra) che mostra la sezione corrente e la percentuale di scroll.
- Piccoli dettagli da "videogioco": notifica "LIVELLO SUPERATO" quando scopri una sezione, contatore di "curiosità sbloccate", easter egg (digitare `vinci` fa volare un'ornitottero attraverso lo schermo).

## Bonus (solo se riesci a farlo senza rompere il resto)
- Sfondo 3D con Three.js (r128 da cdnjs): ingranaggi in wireframe color ocra che ruotano con parallax. Se non lo fai, resta sul canvas 2D.
- Modalità "specchio": un pulsante che riflette l'intero sito in orizzontale, in omaggio alla scrittura speculare.

## Qualità attesa
Il risultato deve sembrare un sito premiato, non un template: spaziature generose, gerarchia tipografica chiara, animazioni fluide a 60 fps, zero errori in console. Prima di consegnare, ricontrolla mentalmente che tutti i tag siano chiusi, che ogni funzione chiamata esista e che gli ID usati dal JS siano presenti nell'HTML.
