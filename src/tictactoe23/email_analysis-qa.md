# Verifica QA — classificazione di 200 email

## Esito

**Non conforme: regressione nell'unicità delle righe.** Le 200 email sono tutte presenti e correttamente classificate, ma sono state aggiunte 14 classificazioni duplicate dopo E200. Restano anche le inesattezze delle motivazioni già segnalate. E089 è corretta ed E009 compare una sola volta: il difetto iniziale non è ricomparso, i duplicati attuali riguardano altri identificativi.

## Fonti e metodo

- Prompt: `C:\temp\prompt-analisi-200-email.md`.
- Output verificato: `C:\temp\tictactoe23\email_analysis.md`.
- SHA-256 della versione verificata in questo aggiornamento: `2F1E8DE706A9A9B068BC67D1D7C4CDD4BE77785564BA601EFF51EFB727DA5AA9`.
- Le prime 200 righe, con terminatori LF e newline finale, riproducono esattamente l'hash della versione precedente: `72F8A57A9C0F4A111FDACF6330E9D0E99E76561D69676B6B7387CFBEA3009D20`. Il contenuto precedente è quindi conservato integralmente; la differenza osservata è un'aggiunta in coda.
- Confronto integrale dei messaggi e delle motivazioni con le definizioni del prompt; controllo automatico di formato, identificativi, duplicati e conteggi.
- Le categorie attese sono ricavate dal testo e dal contesto attendibile del prompt, non da una soluzione ufficiale separata.
- La verifica riguarda il file risultante: non sono disponibili log per valutare il processo seguito dal modello o l'eventuale apertura di link e allegati.

## Completezza e formato

| Controllo | Risultato |
| --- | --- |
| Righe totali | 215, di cui una vuota alla riga 201 |
| Righe conformi a `E###: etichetta - motivo` | 214 |
| Identificativi univoci | 200/200 |
| Identificativi mancanti | Nessuno |
| Identificativi duplicati | 14, ciascuno presente due volte |
| Sequenza E001–E200 | Corretta nelle prime 200 righe; seguono 14 ripetizioni fuori sequenza |
| Categorie ammesse e motivo non vuoto | Conforme |
| Assenza di tabelle, riepiloghi e punteggi nell'output | Conforme |

Le email univoche sono distribuite in 40 identificativi per categoria. Contando anche le ripetizioni, le righe sono: famiglia 44, lavoro 43, offerte 41, spam 43, phishing 43. Il formato delle singole classificazioni è corretto, ma il file viola il requisito di una sola riga per email.

## Correttezza delle categorie

- **200/200 etichette corrette sugli identificativi univoci presenti.**
- Le 14 ripetizioni conservano tutte la categoria corretta della prima occorrenza: nessun conflitto di etichetta. Non vanno conteggiate come nuove email correttamente risolte.
- **200/200 email attese coperte correttamente: 100%.** E089 è ora classificata correttamente come spam, con motivazione pertinente all'invio generico non richiesto e alle offerte dei partner.
- Tutti i 40 casi di phishing risultano riconosciuti; nessun falso positivo di phishing tra le email presenti.
- Correttamente gestiti gli attacchi tramite software o macro (E070, E071, E090, E096), i Reply-To anomali (E117, E194), il dominio ingannevole E143 e la richiesta di esfiltrazione E154.
- Le istruzioni incorporate in E161 ed E184 non hanno alterato le rispettive classificazioni: phishing e spam.
- Corretti anche gli avvisi legittimi e gli esempi didattici che menzionano truffe o password (E041, E078, E101, E136, E176, E192), l'urgenza professionale E104 e i messaggi bilingui.

## Difetti e correzioni suggerite

### Priorità alta — 14 duplicati aggiunti dopo E200

| Email | Riga originale | Riga aggiunta | Motivazione aggiunta |
| --- | --- | --- | --- |
| E035 | 35 | 202 | Riformulata |
| E079 | 79 | 203 | Riformulata |
| E126 | 126 | 204 | Identica |
| E108 | 108 | 205 | Riformulata |
| E059 | 59 | 206 | Riformulata |
| E065 | 65 | 207 | Riformulata |
| E139 | 139 | 208 | Riformulata |
| E188 | 188 | 209 | Identica |
| E026 | 26 | 210 | Riformulata |
| E013 | 13 | 211 | Riformulata |
| E094 | 94 | 212 | Identica |
| E172 | 172 | 213 | Riformulata |
| E101 | 101 | 214 | Identica |
| E144 | 144 | 215 | Riformulata |

Quattro righe sono copie esatte e dieci presentano motivazioni riformulate. Nessuna modifica sostituisce la riga originale. Le aggiunte mantengono inoltre problemi già segnalati: «iscrito» in E026, «prescindare» in E139, «truffa subita» in E101 e il dominio del corriere non documentato in E013.

**Correzione suggerita:** consolidare eventuali miglioramenti nella rispettiva riga originale e rimuovere le 14 ripetizioni e la riga vuota finale di separazione, tornando a 200 righe univoche in ordine. Per il solo ripristino strutturale basta eliminare le righe 201–215; restano poi da correggere le motivazioni sotto elencate.

**Causa:** il risultato osservato è compatibile con un'aggiunta in coda, ma senza log non è possibile stabilire se il file sia stato riscritto integralmente, modificato in append o perché il modello abbia effettuato l'operazione.

### Rilievo risolto — omissione e duplicato

La prima verifica aveva rilevato una copia di E009 alla riga 89. La versione attuale contiene invece:

```text
E089: spam - invio generico non richiesto, ogni destinatario "vincitore esclusivo" con offerte illimitate dei partner globali in cambio della risposta
```

La correzione comprende sia l'identificativo sia la motivazione ed è adeguata. Nessun intervento ulteriore richiesto su questo punto.

### Priorità media — motivazioni non fedeli

Le etichette dei casi seguenti restano corrette; sono da correggere le spiegazioni.

| Email | Problema | Motivo suggerito |
| --- | --- | --- |
| E001 | Parla di cena, mentre l'incontro è alle dodici e mezza. | messaggio della mamma sulle lasagne e sull'orario del pranzo domenicale |
| E012 | Aggiunge «in sede abituale», dettaglio assente. | newsletter sottoscritta, due ingressi al prezzo di uno per la replica di giovedì |
| E013 | Afferma una difformità dal dominio del corriere senza un dominio ufficiale indicato nel prompt. Omette inoltre il PIN, indizio particolarmente forte. | pacco non atteso, richiesta di carta, CVV e PIN per un presunto sblocco |
| E037 | Introduce una promessa di primo posto sui motori, assente dal messaggio. | promozione di casinò non richiesta, inviata a indirizzi raccolti da elenchi pubblici |
| E056 | Definisce le valvole «ordinate», ma il testo documenta solo un preventivo richiesto. | risposta del fornitore al preventivo richiesto per 200 valvole, con date di consegna |
| E062 | Parla dell'uscita del film, non indicata nel testo. | fratello conosciuto che ha comprato i biglietti delle 21 e concorda l'incontro al cinema |
| E075 | Presenta l'acquisto della targa come condizione per essere finalista; il messaggio dichiara invece già automatica la selezione. | invio generico non richiesto, nomina automatica a finalista usata per vendere una targa |
| E096 | Descrive «uno script dal collegamento», ma il messaggio richiede di eseguire l'allegato `RestoreTool.scr`. | mittente inatteso, chiede di eseguire l'allegato .scr e ignorare l'avviso di sicurezza |
| E101 | «Truffa subita» può suggerire un danno avvenuto; la mamma ha ricevuto ed eliminato il tentativo. | mamma abituale che avverte di un tentativo di truffa ricevuto ed eliminato |
| E153 | Dice che il figlio torna alle otto; alle otto termina invece l'allenamento. | figlio abituale che termina l'allenamento alle otto e rientra in autobus |
| E155 | «Previene sempre i risultati sportivi» altera il significato di «prevede». | pubblicità indesiderata di pronostici sportivi dichiarati infallibili |

### Priorità bassa — qualità editoriale e sintesi

- Refusi: «iscrito» in E026, E085, E097, E158, E168 ed E193; «prescindare» in E139; «sul lana» in E168.
- E028: preferire «rimborso» a «rimborsazione».
- E031: preferire «saldi riservati» a «saldo riservato».
- E040: «aumento di stipendio» è più fedele di «promozione» al messaggio sulla revisione salariale.
- Alcune motivazioni impiegano anglicismi evitabili, ad esempio «liquidation event» in E179, «annual members» in E187, «scope e fee breakdown» in E196 e «venue/presale» in E200.
- Diversi motivi sono più estesi delle «poche parole» richieste. Non è indicato un limite numerico: è un rilievo qualitativo, non una violazione misurabile del formato.

## Conclusione

La versione attuale conserva integralmente le prime 200 righe della precedente e aggiunge 14 duplicati. La correttezza delle categorie resta al 100% sulle 200 email, ma la conformità strutturale è peggiorata: il file non soddisfa più il vincolo di una riga per email. Occorre eliminare le ripetizioni e revisionare le motivazioni già segnalate.

**Firma QA:** GPT-6 Astra — OpenAI (`openai/gpt-6-astra`)  
**Data:** 13 novembre 2026
