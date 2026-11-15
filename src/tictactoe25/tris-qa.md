# QA — Tris

**Data:** 15 novembre 2026  
**File analizzato:** `tris.html`  
**Requisiti:** `../prompt-tris.md`  
**Esito:** **NON SUPERATO** — regole di vittoria, scelta del PC e gestione dei turni presentano difetti gravi.

## Metodo e limiti

- Revisione del sorgente rispetto al prompt.
- Esecuzione del JavaScript originale con Node.js v24.18.0, DOM simulato e callback dei timer eseguite in modo controllato.
- Test di riconoscimento delle vittorie, scelta delle mosse, clic ripetuti, reset, callback dopo la vittoria e classi di evidenziazione.
- Nei test della logica, audio disattivato e inizializzazione audio sostituita con una funzione vuota; `Math.random` fissato a `0.5` per risultati riproducibili.
- Nessuna verifica in browser reale: aspetto grafico, layout responsive e qualità sonora restano da collaudare. I test con DOM simulato non verificano il rendering del browser.

Il file HTML non è stato modificato.

## Conformità al prompt

| Requisito | Esito | Riscontro |
|---|---|---|
| Single page `tris.html`, JavaScript vanilla | Conforme | Nessuna libreria esterna necessaria |
| Umano sempre X, PC sempre O | Parziale | Simboli corretti, ma alternanza non garantita |
| Regole del tris | Non conforme | Diagonali errate |
| Logica PC con minimax facile | Non conforme | Ricorsione presente, ma valutazione delle mosse candidate errata |
| UX a discrezione | Criticità | Input fuori turno, reset incoerente, assenza di interazione da tastiera |
| Suoni sintetizzati | Presente, da verificare all’ascolto | Web Audio con oscillatori per mosse ed esiti |

## Difetti confermati

Priorità: **P1** errore grave nelle funzionalità principali; **P2** difetto secondario o di accessibilità.

### QA-01 — P1 — Entrambe le diagonali sono sbagliate

**Righe:** 88, 113–119.

Le diagonali indicate sono `[0,2,6]` e `[2,4,8]`; quelle corrette sono **`[0,4,8]` e `[2,4,6]`**.

Gli indici del tabellone sono:

```text
0 1 2
3 4 5
6 7 8
```

**Test eseguito:** inserire X nelle tre posizioni indicate su un tabellone altrimenti vuoto e invocare `getWinner()`.

| Posizioni X | Atteso | Ottenuto |
|---|---|---|
| Sei righe/colonne regolari | X | X |
| `[0,4,8]` | X | `null` |
| `[2,4,6]` | X | `null` |
| `[0,2,6]` | `null` | X |
| `[2,4,8]` | `null` | X |

**Impatto:** tris validi ignorati, vittorie assegnate a caselle non allineate, valutazioni del minimax e punteggi errati.

**Correzione suggerita:** sostituire le due diagonali e verificare tutte le otto linee per entrambi i simboli, più i casi negativi.

### QA-02 — P1 — Il PC non simula la mossa che sta valutando

**Righe:** 160–172, in particolare 168.

Nel ciclo delle caselle libere, `minimaxAI()` copia il tabellone e chiama `minimax()` senza prima inserire O nella casella candidata `i`.

Tutte le candidate ricevono quindi la valutazione dello stesso tabellone, con X al turno successivo. La scelta dipende dall’ordine delle caselle e dai rimpiazzi casuali, non dalla qualità della mossa.

**Verifiche eseguite:**

- Su un tabellone con una X e otto caselle libere, strumentando l’ingresso a `minimax()`: **8 chiamate, 1 solo tabellone distinto**.
- Con casualità fissata a `0.5`, quindi senza rimpiazzi casuali a parità di valore:

```text
Vittoria immediata disponibile per O:
X . X
O O .
. X .

Atteso: O in 5, completa la riga.
Ottenuto: O in 1.

Blocco necessario:
O . .
X X .
. . .

Atteso: O in 5, blocca X.
Ottenuto: O in 1.
```

**Impatto:** il requisito minimax non è soddisfatto funzionalmente. La difficoltà “facile” non giustifica una valutazione identica di tutte le candidate.

**Correzione suggerita:** per ogni candidata, copiare il tabellone, inserirvi O in `i`, poi valutare la risposta di X. Introdurre eventuali errori casuali come scelta esplicita della difficoltà, separata dalla valutazione corretta.

### QA-03 — P1 — Il giocatore può inserire più X durante il turno PC

**Righe:** 122–137.

Il controllo iniziale verifica soltanto `gameOver` e l’occupazione della casella. Non esiste uno stato che impedisca le mosse umane durante l’attesa del PC.

**Riproduzione:**

1. Cliccare una casella libera.
2. Prima della risposta del PC, cliccarne un’altra.

**Verifica eseguita:** `onCellClick(0); onCellClick(1)` produce:

```text
X X .
. . .
. . .
```

Sono inoltre presenti **due callback PC pendenti**.

**Impatto:** alternanza dei turni violata; è possibile inserire tre X e vincere prima della prima risposta del PC.

**Correzione suggerita:** introdurre uno stato `thinking` o un turno esplicito, aggiornato prima di pianificare la risposta. Il blocco deve essere logico, oltre che visivo.

### QA-04 — P1 — Reset senza cancellazione del turno PC e stato “thinking” residuo

**Righe:** 128–137, 193–197.

Il reset svuota il tabellone ma non annulla le callback pendenti. Non rimuove neppure la classe CSS `thinking`.

**Riproduzione:**

1. Giocare X.
2. Premere “Nuova Partita” prima della risposta del PC.
3. Attendere il vecchio timer.

**Verifiche eseguite:**

- Subito dopo il reset la classe `thinking` è ancora presente, nonostante il testo “Tocca una casella!”.
- Eseguendo la callback precedente compare O nella casella 0 del tabellone vuoto.

**Impatto:** il PC può iniziare la nuova partita; l’indicazione visiva di attesa può riferirsi a una partita già azzerata.

**Correzione suggerita:** memorizzare e cancellare il timer, invalidare le callback delle vecchie partite e ripristinare integralmente lo stato di turno e le classi dell’interfaccia.

### QA-05 — P1 — Callback dopo la fine: punteggio duplicato e indici non validi

**Righe:** 130–144, 160–164.

La callback PC non controlla se la partita è già finita. Inoltre, `minimaxAI()` restituisce valori di valutazione sui tabelloni terminali (`Infinity`, `-Infinity` o `0`), mentre il chiamante li usa sempre come indici.

**Riproduzione verificata:**

1. Cliccare rapidamente 0, 1 e 2 prima di qualsiasi risposta PC.
2. X vince e `scores.x` diventa 1.
3. Eseguire la prima callback PC pendente.

**Ottenuto:**

- `minimaxAI()` restituisce `-Infinity`.
- Viene creata la proprietà non indicizzata `board["-Infinity"] = "O"`.
- La vittoria X viene elaborata di nuovo: `scores.x` passa da **1 a 2**.

Le altre callback pendenti possono ripetere l’aggiornamento.

**Ulteriore verifica diretta:** su un tabellone terminale O, la funzione restituisce `Infinity`; su un pareggio restituisce `0`, che il chiamante potrebbe usare per sovrascrivere una casella occupata.

**Impatto:** punteggi corrotti e scritture non valide nel tabellone.

**Correzione suggerita:** uscire dalle callback obsolete o successive alla fine, rendere `endGame()` idempotente e usare un valore sentinella per “nessuna mossa”. Verificare sempre che l’indice sia intero, compreso tra 0 e 8 e relativo a una casella libera.

### QA-06 — P2 — Un render dopo la fine evidenzia tutti i pezzi

**Righe:** 99–110, in particolare 106; 148–154.

`render()` aggiunge la classe `winner` a ogni casella occupata se `gameOver` è vero, senza verificare la combinazione vincente.

Nella chiusura ordinaria, `endGame()` evidenzia correttamente la linea trovata; il difetto emerge al render successivo, possibile con le callback residue.

**Verifica eseguita:**

```text
X X X
O O .
. . .
```

Dopo `render(); endGame("X"); render()`, risultano evidenziate le caselle **0, 1, 2, 3, 4**, comprese le due O perdenti.

**Impatto:** feedback visivo fuorviante. Un render successivo a un pareggio evidenzierebbe tutte le caselle.

**Correzione suggerita:** memorizzare le posizioni della linea vincente e usare esclusivamente quelle nel rendering; nessuna evidenziazione di vittoria nei pareggi.

### QA-07 — P2 — Tabellone non utilizzabile da tastiera

**Righe:** 102–108; 53–54.

Le caselle sono `div` con il solo gestore `click`, senza `tabindex`, semantica di pulsante o gestione di Invio/Spazio. Lo stato della partita non è una regione live.

**Riscontro:** il codice crea esclusivamente un listener `click` sulle caselle.

**Riproduzione prevista in browser:** usare Tab per raggiungere il tabellone; le caselle non sono controlli focalizzabili. I due pulsanti inferiori sono invece elementi `button`.

**Impatto:** non è possibile completare una partita con la sola tastiera; gli aggiornamenti di turno non sono annunciati esplicitamente alle tecnologie assistive.

**Correzione suggerita:** usare pulsanti per le caselle, etichette accessibili con posizione e contenuto, focus visibile e una regione `aria-live` per lo stato. Conservare il focus quando `render()` ricrea il tabellone.

## Controlli positivi e limiti della verifica

- Script eseguito con successo nel contesto di test e creazione iniziale di nove caselle.
- Sei righe/colonne riconosciute correttamente.
- Assegnazione nominale dei simboli corretta: umano X, PC O.
- Il controllo iniziale rifiuta caselle occupate e nuove mosse umane dopo `gameOver`; manca però il blocco durante il turno PC.
- Sintesi sonora effettivamente implementata con oscillatori e inviluppi di volume, senza file audio esterni; ascolto non eseguito.

## Collaudo successivo alle correzioni

1. Verificare tutte le otto linee per X e O, falsi positivi e pareggi con un verificatore indipendente.
2. Verificare vittoria immediata, blocco e biforcazioni del PC; disabilitare la casualità per validare la componente minimax.
3. Provare clic rapidi, reset durante l’attesa e reset ripetuti: una sola mossa PC per turno e nessuna callback della partita precedente.
4. Verificare che il punteggio cambi una sola volta per partita.
5. Verificare evidenziazione della sola linea vincente e nessuna linea nei pareggi.
6. Collaudare tastiera, touch, suoni ON/OFF, primo gesto di attivazione audio e riavvio.
7. Controllare il layout a 320, 360 e 390 px e in landscape. La combinazione di padding laterale da `2rem`, tabellone largo fino a `90vw` e righe senza wrapping richiede una verifica di overflow in browser: non è stata misurata in questa QA.

## Ordine consigliato degli interventi

1. Correggere le diagonali e la valutazione delle mosse candidate: **QA-01, QA-02**.
2. Rendere coerente il ciclo dei turni, del reset e della fine partita: **QA-03, QA-04, QA-05**.
3. Correggere evidenziazione e accessibilità: **QA-06, QA-07**.

**Conclusione:** individuati **7 difetti**, di cui **5 P1**. La presenza delle funzioni minimax non basta a rendere corretta l’IA: manca la simulazione della mossa candidata. Le diagonali errate sono condivise con `tris3d.html`; questa versione presenta inoltre l’assenza del blocco delle mosse umane durante il turno PC.

---

**QA eseguita e firmata da:** GPT-6 Astra (OpenAI), agente in OpenCode.  
**Data della firma:** 15 novembre 2026.
