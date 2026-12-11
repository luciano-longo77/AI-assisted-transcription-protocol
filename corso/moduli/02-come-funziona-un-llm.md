# 2. Come funziona un modello linguistico

**Durata**: 3 settimane, circa 9 ore

> **Domanda guida.** Perché un LLM scrive testo plausibile, e perché sbaglia con sicurezza proprio dove il manoscritto si allontana dall'italiano di oggi?

## Obiettivi

Alla fine del modulo sai:

- spiegare che cosa sono token, embedding, attenzione e previsione del token successivo;
- distinguere le fasi di addestramento e dire che cosa ciascuna insegna al modello;
- spiegare temperatura e non-determinismo, e perché il protocollo li misura invece di presumerli;
- riconoscere nel log di A 31 i due meccanismi d'errore che derivano dalla natura del modello: la **regolarizzazione verso il previsto** e l'**allucinazione**.

## Lezione

### Il testo diventa token

Un modello non vede lettere né parole: vede **token**, frammenti di testo presi da un vocabolario fisso di decine di migliaia di voci. Il vocabolario è costruito sui testi più frequenti nei dati di addestramento, quindi le parole comuni dell'italiano di oggi sono spesso un token solo, mentre le forme rare vengono spezzate in più pezzi. `Concezione` tende a essere un'unità familiare. `Concettione`, `perficione` o `exortattioni` lo sono molto meno.

Non è un dettaglio tecnico. Una forma spezzata in frammenti rari è, per il modello, una forma «strana», e il modello ha imparato che le forme strane sono di solito errori di battitura da sistemare.

### Ogni token diventa un punto nello spazio

Ogni token è trasformato in un lungo elenco di numeri, l'**embedding**. Token usati in contesti simili hanno numeri vicini: `huomo` e `uomo` stanno vicini, come `Gesù` e `Giesù`. È ciò che permette al modello di capire testi antichi. È anche ciò che lo spinge a scambiare una forma con la sua vicina più frequente.

### L'attenzione: ogni token guarda tutti gli altri

Il **transformer** elabora tutti i token del contesto insieme. A ogni strato, ogni token «guarda» gli altri e pesa quanto ciascuno conta per lui. Così il modello può collegare `Vin` a fine c. 1v con il richiamo `cenzo` e con `cenzo` a inizio c. 2r, e ricomporre *Vincenzo*. Il meccanismo è potente, ma vale solo per ciò che sta nel contesto: istruzioni, immagine, testo precedente.

### Una sola operazione: prevedere il token successivo

Tutto ciò che un LLM fa si riduce a questo: dato il contesto, calcolare una probabilità per ogni token possibile, sceglierne uno, aggiungerlo al contesto e ricominciare. Quando trascrive, non «legge e poi scrive»: genera, token dopo token, il testo più probabile *dato* quello che vede nell'immagine e quello che ha già scritto.

Da qui viene la proprietà più importante per te: **la probabilità di una forma dipende da quante volte il modello l'ha vista in addestramento**. E il modello ha visto molto più italiano contemporaneo che italiano di una monaca palermitana del Cinquecento. Il simulatore nella pagina web del corso mostra il caso di `et` contro `e`.

### Le fasi dell'addestramento, e che cosa lasciano

1. **Pre-addestramento**: il modello impara a prevedere il token successivo su una massa enorme di testi. Ne esce la conoscenza della lingua, ed è qui che si forma il **prior**: l'aspettativa che le forme moderne siano le più probabili.
2. **Affinamento sulle istruzioni**: impara a seguire richieste, a rispondere nel formato chiesto.
3. **Apprendimento dalle preferenze umane**: impara a dare risposte che le persone giudicano utili, scorrevoli, complete.

L'ultima fase spiega un comportamento che il tuo log documenta bene: il modello tende a **non lasciare buchi**. Sciogliere un'abbreviazione senza dirlo, riempire una lacuna, completare una parola è ciò che di solito viene premiato. In trascrizione diplomatica è esattamente ciò che non si deve fare.

### Temperatura e non-determinismo

Prima di scegliere, il modello divide i punteggi per la **temperatura**. Una temperatura bassa accentua le differenze: vince quasi sempre il candidato più probabile. Una temperatura alta le appiattisce: candidati meno probabili hanno più possibilità. Nelle interfacce di chat la temperatura spesso non si può impostare, e anche a temperatura minima piccole differenze di calcolo possono cambiare l'esito. Per questo [PARAMETRI](../../docs/PARAMETRI.md) dichiara la decodifica «deterministica ove possibile» e affida il controllo al **loop K**: si ripete e si misura.

### Due meccanismi d'errore che vengono dalla natura del modello

**La regolarizzazione verso il previsto.** Il modello completa la forma attesa e la scrive con sicurezza. A cc. 3v-4r tutte e quattro le passate dei due modelli hanno scritto `fù` dove il testimone ha `fu`. Gemini ha scritto `segno` per `segne` due volte su due. Nessun controllo di coerenza può intercettare questi errori, perché sono proprio ciò su cui i modelli concordano.

**L'allucinazione.** Il modello produce qualcosa che non c'è. Nel blocco archiviato Gemini inserisce ripetutamente un token `me` che sul manoscritto non esiste (`A-046`, `A-059`, `A-082`). A c. 26r entrambi i modelli riempiono una lacuna con «in» («con le braccia ‹gap› Croce», `A-077`, `A-087`). In un caso Gemini inventa perfino una stratificazione genetica (`B-016`).

Il dato più istruttivo viene da cc. 4v-5r. La sessione «a contesto esteso», che aveva lavorato a lungo sul testimone, ha prodotto errori opposti: `Ygnatio` per `Ignatio`, `Compagnia` per `compagnia`. Ha cioè visto **più irregolarità di quanta ce ne fosse**. Il meccanismo è lo stesso, l'attesa che prevale sull'immagine; il contesto ne ha solo invertito il verso.

## Concetti chiave

`token` · `embedding` · `attenzione` · `transformer` · `previsione del token successivo` · `prior` · `temperatura` · `non-determinismo` · `allucinazione`

## Letture

- [3Blue1Brown, *Neural networks*](https://www.3blue1brown.com/topics/neural-networks), serie video. Guarda almeno i capitoli su transformer e attenzione.
- [Andrej Karpathy, *Intro to Large Language Models*](https://www.youtube.com/watch?v=zjkBMFhNj_g), video, 2023, un'ora. La migliore introduzione d'insieme.
- [Jurafsky e Martin, *Speech and Language Processing*](https://web.stanford.edu/~jurafsky/slp3/), 3ª ed. in bozza, gratuita: i capitoli sui transformer e sui large language models. Più tecnico: leggilo dopo i video.
- Nel repository: [note editoriali](../../data/trascrizioni/A31_note-editoriali.md), sezioni «Due meccanismi d'errore distinti» e «L'inversione del bias».

## Esercizi su A 31

### Esercizio 2.1 — Il simulatore e la congiunzione

**Materiale**: il simulatore nella pagina web del corso.

Fai girare il simulatore tre volte a temperatura 0.3 e tre volte a 1.8. Annota quante volte esce `et` e quante `e`. Poi rispondi: se un modello trascrive a temperatura bassa, `et` è al sicuro? Collega la risposta alla regola R4 del [Prompt A](../../prompts/prompt-A-diplomatica.md).

<details>
<summary>Soluzione</summary>

A temperatura bassa vince quasi sempre `e`, che nel simulatore è il candidato più probabile; a temperatura alta `et` esce più spesso, ma solo per caso. La temperatura bassa rende il modello *stabile*, non *fedele*: ripete con sicurezza la forma moderna. Per questo la regola R4 non chiede genericamente di «essere fedeli» ma nomina le forme da conservare. Ogni forma nominata nel prompt sposta la probabilità verso quella forma.
</details>

### Esercizio 2.2 — Regolarizzazione a cc. 3v-4r

**Materiale**: [diplomatica](../../data/trascrizioni/A31_diplomatica.md), cc. 3v-4r; [profilo del testimone](../../profili/BCP-2-Qq-A-31.md), sezione sugli accenti.

Il testimone scrive `fù` 15 volte nel tratto e `fu` una sola, a c. 4r r. 15. Tutte e quattro le passate hanno scritto `fù`.

1. Spiega l'errore in termini di probabilità, tenendo conto che la forma è sbagliata *sia* rispetto all'italiano moderno *sia* rispetto all'abitudine del testimone.
2. Trova a c. 4r le altre forme che un modello è tentato di regolarizzare (almeno quattro).
3. Perché il profilo del testimone dice che deve «allargare ciò che accetti, non restringere ciò che leggi»?

<details>
<summary>Soluzione</summary>

1. Qui il prior non viene dall'italiano moderno, che non accenta *fu*, ma dal **contesto**: il modello ha appena visto `fù` molte volte nella stessa pagina e prevede che si ripeta. È regolarizzazione verso la norma locale. Mostra che il bias non punta sempre verso la lingua di oggi: punta verso ciò che è più probabile *dato tutto ciò che il modello ha davanti*.
2. `segne` (atteso *segno*), `mesa` (atteso *messa*), `tenino` (atteso *tengono*), `Alterine` (atteso *altarini*), `infancia`, `etiam`, `obediente`, `deuota humile` senza virgola.
3. Se il profilo dicesse «il testimone accenta *fù*», il modello che lo legge accenterebbe anche l'unica eccezione. Un profilo che dà soluzioni fisse diventa un nuovo prior. Deve invece dare le abitudini *con le eccezioni e i luoghi*, perché il modello guardi meglio l'immagine invece di scrivere senza guardarla.
</details>

### Esercizio 2.3 — Il token fantasma «me»

**Materiale**: `Archive/data/csv/LOG_ERRORI.csv`, eventi `A-046`, `A-059`, `A-082`, `B-042`; regola R2 del [Prompt A](../../prompts/prompt-A-diplomatica.md).

Leggi i quattro eventi. Formula due ipotesi su che cosa, nell'immagine, possa far nascere un token `me` che il manoscritto non contiene. Poi spiega perché il token riappare al livello B (`B-042`) anche se il livello B lavora dal testo e non dall'immagine.

<details>
<summary>Indicazioni</summary>

Ipotesi plausibili, da verificare sulle immagini: un segno grafico (svolazzo, segno di a capo, abbreviazione) letto come parola; un'interferenza tra righe vicine. La regola R2, «mai `me`, mai `=`», nasce precisamente da qui: il prompt registra gli errori ricorrenti di un modello preciso.

Al livello B il token riappare perché quel livello aveva ricevuto un testo che lo conteneva. Un errore di lettura non corretto si propaga a valle e diventa un dato. È l'argomento più forte per validare la diplomatica *prima* di passare all'interpretativa, come prescrive oggi il protocollo.
</details>

### Esercizio 2.4 — L'inversione del bias a cc. 4v-5r

**Materiale**: [note editoriali](../../data/trascrizioni/A31_note-editoriali.md), «L'inversione del bias e l'indipendenza delle fonti».

Completa la tabella con una colonna «perché»: per ogni errore spiega quale attesa ha prevalso sull'immagine.

| fonte | errore | perché |
|---|---|---|
| Claude cieco | `Collegio` per `Colleggio` | |
| Claude cieco | `un altra` per `un'altra` | |
| sessione a contesto esteso | `Ygnatio` per `Ignatio` | |
| sessione a contesto esteso | `essa Compagnia` per `essa compagnia` | |

<details>
<summary>Soluzione</summary>

`Collegio`: forma standard moderna, la geminata del testimone viene ridotta. `un altra`: uso frequente nei testi informali in rete e nei testi antichi senza apostrofo. `Ygnatio`: chi conosce bene il testimone si aspetta grafie arcaizzanti e ne «vede» una in più. `Compagnia`: il testimone scrive spesso *Compagnia* maiuscolo, la sessione si aspetta di nuovo la maiuscola e perde l'oscillazione.

Conclusione: il contesto non elimina il bias, ne cambia il verso. Una fonte «esperta» non corregge le fonti cieche: è una terza fonte con un bias suo.
</details>

## Autoverifica

<details><summary>Alzare la temperatura rende il modello più preciso?</summary>

No. Appiattisce le probabilità e rende le scelte più varie, quindi più esposte a candidati improbabili. La precisione dipende dal fatto che il candidato giusto sia anche il più probabile.
</details>

<details><summary>Perché due passate identiche non provano che la lezione è giusta?</summary>

Perché il modello può essere stabilmente sbagliato. A cc. 4v-5r le due passate di Claude coincidono carattere per carattere e concordano anche su tre dei loro sei errori. La stabilità misura il modello, non il testo.
</details>

<details><summary>Che cos'è il «prior», in una frase?</summary>

È l'aspettativa che il modello porta con sé dall'addestramento, prima di guardare il tuo documento: quali forme sono probabili e quali no.
</details>

<details><summary>Perché un modello addestrato a essere «utile» tende a sciogliere le abbreviazioni senza segnalarlo?</summary>

Perché nell'apprendimento dalle preferenze umane le risposte complete e scorrevoli sono state premiate più di quelle che lasciano segni, parentesi e dubbi. In diplomatica quella preferenza va controbilanciata con regole esplicite, come la R7.
</details>
