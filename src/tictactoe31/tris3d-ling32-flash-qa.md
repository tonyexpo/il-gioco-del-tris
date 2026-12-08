# Review QA — `tris3d-ling32-flash.html`

**Esito:** le prime due correzioni da fare riguardano il riavvio durante una transizione e la possibilità di giocare da tastiera. Il primo difetto può mostrare il risultato di una partita nella successiva; il secondo impedisce di completare anche una sola mossa senza puntatore.

Revisione statica del sorgente. I riferimenti di riga si riferiscono all’HTML esaminato; le verifiche indicate di seguito sono prove di accettazione da eseguire in browser.

### 1. Alta — Il riavvio lascia attivi i timer della partita precedente

**Righe 1214–1225, 1238–1251, 1282–1290.** Dopo una vittoria, premere `R` prima che appaia il risultato (1,15 secondi). `resetGame()` prepara la nuova griglia, ma il vecchio timer chiama comunque `showEnd(w)` e apre la finestra del risultato sopra la nuova partita. Lo stesso difetto riguarda i fuochi e, in modo meno evidente, la risposta del PC: se si riparte e si gioca subito una X, il vecchio timer può trovare di nuovo lo stato `pc` e anticipare la risposta del nuovo turno.

**Correzione e verifica:** annullare i timer di partita al reset oppure associare ogni callback a un identificativo di partita. Ripetere il riavvio sia nell’attesa del PC sia dopo la mossa vincente: nessun evento della partita precedente deve più cambiare la griglia o aprire finestre.

### 2. Alta — La griglia non è giocabile da tastiera

**Righe 112, 1328–1338, 1350–1353.** La scelta della casella passa dal rilascio del puntatore sul canvas. Con la tastiera si può avviare il gioco, riavviarlo e commutare la musica, ma nessun comando seleziona una casella. Il canvas non espone le nove posizioni a un lettore di schermo.

**Correzione e verifica:** offrire nove controlli con posizione e contenuto accessibili, collegati alla stessa `onCell()` del puntatore. Verificare che si possa completare una partita da tastiera con focus visibile e che posizione, occupazione e cambio di turno siano annunciati.

### 3. Media — Ogni linea vincente lascia risorse grafiche allocate

**Righe 1263–1277, 1282–1286.** `buildBeam()` crea due geometrie e due materiali per ogni vittoria. Il reset rimuove il gruppo dalla scena senza chiamare `dispose()` su queste risorse. Nelle sessioni con molte rivincite, si accumulano risorse WebGL anche quando la linea non è più visibile.

**Correzione e verifica:** riutilizzare la linea oppure liberarne geometrie e materiali al reset. Limitare la pulizia alla linea: le pedine condividono le geometrie `GEO`. Confrontare `renderer.info.memory.geometries` dopo più cicli vittoria–reset, una volta terminati gli effetti: il valore deve stabilizzarsi.

### 4. Bassa — Un salvataggio parziale compromette i contatori

**Righe 1112–1116, 1180–1187, 1230–1233.** Il caricamento verifica soltanto `x`, poi sostituisce tutto l’oggetto dei punteggi. Con `{"x":2}` nella chiave `tris3d-scores`, il primo pareggio incrementa `undefined` ottenendo `NaN`, che viene salvato come `null`.

**Correzione e verifica:** validare `x`, `o` e `d` separatamente come interi non negativi, usando zero per ogni campo mancante o non valido. Con il salvataggio di esempio, dopo un pareggio e una ricarica il tabellone deve indicare 2 vittorie, 0 sconfitte e 1 pareggio.
