# QA — Tris 3D

**Data:** 15 novembre 2026  
**File analizzato:** `tris3d.html`  
**Requisiti:** `../prompt-tris3d.md`  
**Esito:** **NON SUPERATO** — difetti bloccanti nella rappresentazione 3D e difetti gravi nelle regole e nelle interazioni.

## Metodo e limiti

- Revisione del sorgente rispetto al prompt.
- Esecuzione con Node.js v24.18.0 e la stessa versione di Three.js usata dal gioco: `0.160.0`, scaricata dal CDN indicato nel file.
- Esecuzione del modulo con DOM, renderer, temporizzatori e input simulati; ispezione delle geometrie con Three.js reale.
- Test diretti di riconoscimento delle vittorie, minimax, trascinamento, callback dopo il reset e confetti.
- Non è stato eseguito un browser con rendering WebGL reale: aspetto visivo, resa sonora e layout responsive non sono stati verificati direttamente. Gli impatti grafici sotto descritti derivano dai difetti strutturali confermati.
- Segnalazione dell’utente durante la QA: **«vedo tutto nero o quasi»**. È coerente con i problemi QA-01, QA-02 e QA-03.

Il file HTML non è stato modificato.

## Conformità al prompt

| Requisito | Esito | Riscontro |
|---|---|---|
| Single page `tris3d.html`, JavaScript vanilla, eventuale Three.js CDN | Conforme | Struttura e dipendenza corrette |
| Giocatore X, PC O | Parziale | Assegnazione corretta; il reset può far giocare O fuori turno |
| Regole del tris | Non conforme | Entrambe le diagonali errate |
| PC con minimax facile | Parziale | Minimax presente, con 18% di mosse casuali; valuta regole di vittoria errate |
| Stile Minecraft 3D e mondo piacevole | Non conforme | Mondo generato, ma geometrie e sfondo difettosi |
| Scena ruotabile con trascinamento | Non conforme | I delta del movimento sono sempre zero |
| Effetti sonori sintetizzati | Parziale | Sintesi presente; effetto di atterraggio irraggiungibile |
| Musica sintetizzata | Presente, da collaudare all’ascolto | Sequencer Web Audio implementato |

## Difetti

Priorità: **P0** blocco della funzionalità principale; **P1** errore grave; **P2** difetto funzionale o visivo secondario; **P3** rifinitura.

### QA-01 — P0 — Attributi delle geometrie con `itemSize` errato

**Righe:** 140–144, 170–173.

`Float32BufferAttribute` riceve come secondo argomento `P.length/3`, anziché `3`. Lo stesso errore riguarda i colori e l’acqua.

**Verifica eseguita:**

| Geometria | `position.itemSize` ottenuto | `position.count` ottenuto | Valori corretti |
|---|---:|---:|---|
| Terreno | 331776 | 3 | itemSize 3, count 331776 |
| Piattaforma | 5184 | 3 | itemSize 3, count 5184 |

**Impatto:** i buffer di terreno, piattaforma e vegetazione non descrivono vertici validi per il rendering. Il problema può compromettere anche il calcolo dei volumi di delimitazione; le dimensioni indicate non sono valide per normali attributi WebGL. È il principale blocco grafico rilevato.

**Correzione suggerita:** usare `new THREE.Float32BufferAttribute(array, 3)` per posizioni e colori, compresa l’acqua; verificare che gli attributi abbiano conteggi coerenti.

**Accettazione:** nessun errore WebGL relativo agli attributi; mondo e piattaforma visibili; `itemSize === 3` e `count === array.length / 3`.

### QA-02 — P1 — Normali mancanti e facce dei cubi orientate male

**Righe:** 123–145, 167, 212–217, 262.

Le geometrie costruite da `buildMesh()` non hanno l’attributo `normal`, pur utilizzando `MeshLambertMaterial`. Inoltre, l’ordine dei vertici produce due facce invertite.

**Verifica eseguita:** prodotto vettoriale del primo triangolo di ogni faccia:

- Superiore: `(0, -1, 0)`, atteso `(0, 1, 0)`.
- Inferiore: `(0, -1, 0)`, corretto.
- Destra: `(1, 0, 0)`, corretto.
- Sinistra: `(1, 0, 0)`, atteso `(-1, 0, 0)`.
- Fronte e retro: orientamento corretto.

**Impatto:** dopo la correzione di QA-01, le superfici superiori e sinistre restano soggette a eliminazione delle facce posteriori; l’illuminazione non ha normali geometriche corrette.

**Correzione suggerita:** invertire il winding delle due facce e chiamare `computeVertexNormals()` dopo la costruzione degli attributi. Usare materiali a doppia faccia non risolve il problema delle normali.

### QA-03 — P1 — Il cielo rimane nero perché il canvas non viene dipinto

**Righe:** 105–108.

Vengono creati un gradiente e i relativi colori, ma mancano l’assegnazione a `fillStyle` e la chiamata a `fillRect`. La `CanvasTexture` riceve quindi un canvas trasparente non dipinto.

**Riproduzione:** aprire la pagina e osservare lo sfondo; nel sorgente non esiste alcuna operazione di disegno sul canvas del cielo.

**Atteso:** gradiente azzurro.  
**Impatto:** il gradiente previsto non esiste nella texture; contribuisce al sintomo di scena nera segnalato dall’utente.

**Correzione suggerita:** conservare il contesto 2D, impostare `ctx.fillStyle = gradient` e riempire l’intero canvas prima di creare la texture.

### QA-04 — P1 — Diagonali sbagliate: vittorie ignorate e falsi tris

**Righe:** 297, 314–345, 594–603.

Le diagonali definite sono `[0,2,6]` e `[2,4,8]`. Quelle corrette sono **`[0,4,8]` e `[2,4,6]`**.

**Test eseguito:** costruire un tabellone vuoto, inserire X nelle tre posizioni indicate e chiamare `getWinner()`.

| Posizioni X | Atteso | Ottenuto |
|---|---|---|
| Sei righe/colonne regolari | X | X |
| `[0,4,8]` | X | `null` |
| `[2,4,6]` | X | `null` |
| `[0,2,6]` | `null` | X |
| `[2,4,8]` | `null` | X |

**Impatto:** risultati e punteggi errati; il minimax cerca di vincere e difendersi su combinazioni sbagliate.

Un’ulteriore esplorazione con `Math.random = () => 0.5`, quindi senza il ramo casuale del 18%, ha prodotto 667 partite terminali e 9 vittorie X secondo le regole attualmente implementate. Tale risultato non certifica la correttezza del minimax sul tris standard: va rieseguito dopo la correzione delle diagonali.

### QA-05 — P1 — Drag senza rotazione e con mosse involontarie

**Righe:** 545–563, 574–580.

`p.x` e `p.y` sono aggiornati prima di calcolare `dx` e `dy`: i delta sono sempre zero. Anche `total` confronta il punto con le coordinate appena aggiornate, quindi `movedFar` non diventa vero.

**Verifica eseguita:** pointerdown a `(100,100)`, pointermove a `(180,160)`.

- Orbita prima e dopo: `theta = -0.55`, `phi = 1.02`.
- `movedFar`: `false`, nonostante lo spostamento.
- Rilascio entro 400 ms, simulando il picking sulla casella centrale: viene inserita X.

**Impatto:** il requisito di rotazione manuale non funziona; un trascinamento breve può giocare una mossa indesiderata.

**Correzione suggerita:** calcolare i delta prima di aggiornare il punto precedente; memorizzare separatamente le coordinate iniziali per distinguere clic e drag.

### QA-06 — P1 — Il reset non annulla il turno PC pendente

**Righe:** 494–501, 598–606.

Il timeout del PC non viene salvato né cancellato. La callback non controlla che la partita sia ancora la stessa.

**Riproduzione:**

1. Giocare una X.
2. Premere “Nuova Partita” prima di 550–900 ms.
3. Attendere la callback precedente.

**Verifica eseguita:** dopo `newGame()` il tabellone era vuoto; eseguendo la callback pendente è comparsa una O senza alcuna X.

**Impatto:** O può iniziare la nuova partita; giocando subito una nuova X possono coesistere più callback, alterando l’alternanza dei turni.

**Correzione suggerita:** cancellare il timeout al reset e proteggere la callback tramite un identificativo di partita.

### QA-07 — P2 — Colori dei fiori non numerici

**Righe:** 206–209, 132–136.

`cols` contiene array `[r,g,b]`, mentre `pushBox()` legge oggetti con proprietà `.r`, `.g`, `.b`.

**Verifica eseguita:** i primi tre elementi di `flC` sono `undefined`; convertiti in `Float32Array` diventano `NaN`.

**Impatto:** colori dei fiori non validi, anche dopo la correzione degli attributi.

**Correzione suggerita:** convertire il colore con `col(...c)` oppure uniformare il formato dei colori.

### QA-08 — P2 — Confetti con colore di pareggio invalido e aggiornamento incompleto

**Righe:** 369, 374–397.

Tre problemi distinti:

1. `Color.lerp()` accetta `(color, alpha)`, ma riceve due colori e un numero. Nel pareggio il secondo colore viene trattato come coefficiente: le componenti risultano `NaN`. Usare `lerpColors(a, b, alpha)` oppure `a.clone().lerp(b, alpha)`.
2. Dopo `setMatrixAt()` manca `confetti.instanceMatrix.needsUpdate = true`. Il test rileva `version === 0` dopo l’aggiornamento: le trasformazioni successive non vengono segnalate per il caricamento sulla GPU.
3. Le particelle vengono nascoste a 1,6 secondi, proprio quando dovrebbe iniziare la riduzione prevista fino a 2,1 secondi.

**Verifica eseguita:** `spawnConfetti("draw")` produce componenti colore `NaN`; dopo un aggiornamento complessivo di 1,61 secondi `visible` è già `false` e `count` è zero.

### QA-09 — P2 — Pezzi parzialmente incassati nelle piastrelle

**Righe:** 252, 279, 661.

La posizione finale del centro dei cubi è `0.95`, uguale alla superficie superiore della piastrella. I cubi hanno altezza `0.95`.

**Verifica geometrica:** fondo del cubo `0.475`, superficie della piastrella `0.95`. Metà del cubo si trova sotto la superficie.

**Correzione suggerita:** aggiungere metà altezza del cubo alla posizione finale e usare la stessa quota per l’animazione.

### QA-10 — P2 — Hover del mouse irraggiungibile nell’uso normale

**Righe:** 545–547, 564–565.

Senza un pulsante premuto il puntatore non è nella mappa `pointers`, quindi il gestore esce prima del picking.

**Verifica eseguita:** evento `pointermove` senza pointerdown; chiamate a `setPlateHover`: **0**.

**Impatto:** non vengono mostrati il normale feedback di evidenziazione delle caselle e il cursore previsto.

**Correzione suggerita:** gestire l’hover anche senza un’interazione attiva.

### QA-11 — P2 — Evidenziazione della combinazione vincente non implementata

**Righe:** 485–489, 350–355, 669–672.

Il ramo di vittoria contiene un placeholder: cerca un pezzo senza utilizzarlo. Inoltre, `p.g.userData.idx` non viene assegnato e `winMats` non viene popolato.

**Verifica eseguita:** dopo una vittoria X e `endGame("X")`, `winMats.length === 0`.

**Impatto:** nessuna pulsazione della combinazione vincente, pur essendo prevista dal codice. È una funzionalità interna incompleta, non un requisito esplicito del prompt.

### QA-12 — P3 — Suono di atterraggio mai eseguito

**Righe:** 658–665.

Il ramo `else if (p.t === 0.9)` è irraggiungibile: `0.9` soddisfa già `p.t < 1`, quindi viene gestito dal ramo precedente.

**Correzione suggerita:** rilevare il passaggio da un valore inferiore a 1 al completamento, emettendo il suono una sola volta.

### QA-13 — P3 — Acqua prevista ma mai generata

**Righe:** 77–89, 165, 170–173, 653–654.

Il rumore e la sua interpolazione producono altezze non negative. Il limite inferiore `-2.5` non introduce altezze negative: il ramo `h < 0` non viene raggiunto.

**Verifica eseguita sull’intero terreno:** `wP.length === 0`.

**Impatto:** l’acqua e il relativo scintillio non possono apparire. Non è un requisito esplicito del prompt, ma codice scenografico attualmente inefficace.

**Correzione suggerita:** se si desiderano laghi, introdurre un livello del mare o traslare verso il basso il rumore.

## Controlli ancora da eseguire in browser

Dopo le correzioni strutturali:

- Apertura con console WebGL pulita e verifica della scena iniziale, in particolare del nero segnalato.
- Rotazione in entrambe le direzioni, zoom, clic dopo drag e pinch su touch.
- Partite complete con vittorie su tutte le otto linee, sconfitte, pareggi e reset ripetuti durante il turno PC.
- Verifica indipendente del minimax con casualità disabilitata e successiva prova della modalità facile.
- Ascolto di musica e SFX, primo gesto di attivazione, interruttori ON/OFF e ritorno da scheda in background.
- Controllo del layout a 360/390 px e in landscape: titolo, stato e punteggio sono posizionati nella stessa fascia superiore, con rischio di sovrapposizione da verificare.
- Verifica visiva di caduta dei pezzi, fiori, confetti e combinazione vincente.

## Ordine consigliato degli interventi

1. **Ripristinare la scena:** QA-01, QA-02, QA-03, QA-07.
2. **Ripristinare regole e interazioni:** QA-04, QA-05, QA-06.
3. **Completare il feedback:** QA-08, QA-09, QA-10, QA-11.
4. **Rifinire audio e ambiente:** QA-12, QA-13.

**Conclusione:** la segnalazione di scena nera ha riscontri concreti nel codice. Il gioco richiede inoltre correzioni alle regole del tris, al drag e alla gestione asincrona dei turni prima di poter superare la QA.

---

**QA eseguita e firmata da:** GPT-6 Astra (OpenAI), agente in OpenCode.  
**Data della firma:** 15 novembre 2026.
