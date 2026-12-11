# 3. Scrivere istruzioni: i prompt

**Durata**: 2 settimane, circa 6 ore

> **Domanda guida.** Come si passa da una richiesta improvvisata a un'istruzione che due modelli diversi eseguono nello stesso modo, e che un collega può riprendere fra un anno?

## Obiettivi

Alla fine del modulo sai:

- riconoscere le parti di un prompt ben costruito e a che cosa serve ciascuna;
- distinguere i tre difetti tipici di una norma scritta per un modello: **silenzio**, **contraddizione**, **sotto-specificazione**;
- trasformare un errore registrato nel log in una regola del prompt;
- versionare un prompt come si versiona un testo critico.

## Lezione

### Il prompt come norma eseguibile

Nel tuo progetto il prompt non è una domanda: è la forma eseguibile di una norma. Il README lo dice esplicitamente: «I prompt ne sono la forma eseguibile; in caso di divergenza prevale la norma». È il punto di vista giusto. Scrivere un prompt significa scrivere un regolamento per un esecutore che legge tutto alla lettera, non chiede mai chiarimenti e, dove il testo tace, fa ciò che gli sembra più probabile.

### Le parti, viste nel Prompt A v1.7

| parte | dove sta nel [Prompt A](../../prompts/prompt-A-diplomatica.md) | a che cosa serve |
|---|---|---|
| **compito e ruolo** | «Stai assistendo una TRASCRIZIONE DIPLOMATICA PURA» | fissa che cosa si produce |
| **ciò che non è il compito** | «NON stai producendo una trascrizione interpretativa…» | blocca la deriva più probabile, cioè migliorare il testo |
| **perché** | «Il suo scopo è conservare integralmente ciò che potrà essere normalizzato» | un modello che conosce lo scopo applica meglio le regole ai casi non previsti |
| **regole** | §§ 1-7: grafia, abbreviazioni, punteggiatura, separazione, lacune, segni materiali, passaggi materiali | il contenuto della norma |
| **regole rafforzate** | R1-R9 | correggono gli errori *ricorrenti* osservati: sono il log trasformato in norma |
| **formato dell'output** | segni `/`, `//`, `(c. Nr)`, `‹canc. X›`, `<richiamo: X>` | rende l'output confrontabile e convertibile in TEI |
| **procedura** | «Ogni output è PROVVISORIO. ATTENDI sempre una validazione umana» | inserisce la persona nel ciclo |

### Sei principi, ognuno con un esempio tuo

1. **Dire che cosa fare, non solo che cosa evitare.** «Non sciogliere silenziosamente» da solo non basta: il Prompt A aggiunge *come* sciogliere, fra tonde, con l'esempio `total(men)te`.
2. **Spiegare il perché.** La R8 non vieta soltanto di normalizzare, spiega che normalizzare al livello A «distrugge il livello su cui la normalizzazione dovrà essere verificata». Un modello che conosce la ragione la estende meglio.
3. **Usare esempi del testimone.** La R9 nomina `segne`, `mesa`, `Colleggio`, `perficione`. Ogni forma citata alza la probabilità che proprio quella forma sopravviva.
4. **Dichiarare la gerarchia.** Nel Prompt B il criterio-limite «prevale su tutte» e fra due classi prevale quella di numero minore. Senza gerarchia, due regole in conflitto lasciano il modello a scegliere a caso.
5. **Prevedere l'arresto.** Il § 6 del Prompt B elenca i casi non delegabili e chiede di marcarli `⟦NON DELEGABILE⟧`. Un modello che sa quando fermarsi è più affidabile di uno che risponde sempre.
6. **Cambiare una cosa alla volta.** Il Prompt A è «tenuto costante» fra i due modelli, così che l'unica differenza fra le esecuzioni sia il modello. Lo stesso principio vale fra versioni: se cambi tre regole insieme non sai quale ha prodotto l'effetto.

### Tre difetti di una norma scritta per un modello

Le [note editoriali](../../data/trascrizioni/A31_note-editoriali.md) dell'unità 6 contengono la scoperta di metodo più utile di tutto il progetto: **la variabilità al livello B non misura il modello, misura i buchi del prompt.** Dove la norma è scritta, le passate convergono fino a essere indistinguibili; dove non lo è, divergono anche da sé stesse. E i buchi non sono tutti uguali.

- **Silenzio (lacuna).** La norma non dice nulla. All'unità 5 il Prompt B v2.2 descriveva la ricomposizione della parola spezzata (`Vin` + `cenzo`) ma non il richiamo che anticipa una parola intera (`Rigl:` → `Riglione`). Tutte e quattro le passate si sono fermate. Si ripara **aggiungendo** una regola.
- **Contraddizione.** La norma dice due cose incompatibili. Il § 1 del Prompt B vietava di cambiare la qualità di una vocale; la tabella N4 dava come esempio `perficione` → *perfezione*, che cambia `i` in `e`. Tre passate su quattro hanno seguito la tabella. Si ripara **togliendo** uno dei due enunciati, ed è il difetto peggiore, perché si nasconde dietro un'apparenza di completezza.
- **Sotto-specificazione.** La norma ha la risposta, ma la nasconde. `Padri Predicatori` stava in due elenchi di N8 opposti; il **criterio** della classe («è la specificazione a individuare») decideva, ma gli elenchi letti da soli no. Si ripara **rendendo visibile il criterio** dove gli elenchi lo coprono.

### Il ciclo: dal log alla regola

Ogni regola rafforzata del Prompt A ha una storia: un errore osservato, registrato nel log, diventato ricorrente, trasformato in norma, verificato nelle unità successive. È lo stesso ciclo della filologia: si osserva un fenomeno, lo si descrive, se ne formula la regola, la si mette alla prova. Il [CHANGELOG](../../CHANGELOG.md) è il registro di questo ciclo.

## Concetti chiave

`prompt` · `istruzione di sistema` · `esempio (few-shot)` · `formato di output` · `gerarchia delle regole` · `condizione d'arresto` · `lacuna, contraddizione, sotto-specificazione` · `versione`

## Letture

- [Documentazione Anthropic sul prompt engineering](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview): leggi le pagine su chiarezza, esempi, struttura con tag XML e catene di prompt.
- Nel repository: [Prompt A v1.7](../../prompts/prompt-A-diplomatica.md) e [Prompt B v2.3](../../prompts/prompt-B-interpretativa.md), letti questa volta come esempi di metodo; [CHANGELOG](../../CHANGELOG.md), versioni 0.9.1-0.12.0.

## Esercizi su A 31

### Esercizio 3.1 — Ogni regola ha un errore d'origine

**Materiale**: [Prompt A](../../prompts/prompt-A-diplomatica.md), regole rafforzate R1-R9; `Archive/data/csv/LOG_ERRORI.csv`; [note editoriali](../../data/trascrizioni/A31_note-editoriali.md).

Per ognuna delle regole R2, R3, R6, R7, R8 e R9 trova almeno un evento del log o un luogo delle note da cui è nata. Scrivi la tabella regola → evento → carta.

<details>
<summary>Soluzione indicativa</summary>

| regola | evento | luogo |
|---|---|---|
| R2 nessuna aggiunta («mai `me`») | `A-046`, `A-059`, `A-082` | cc. 6v-27r |
| R3 accenti fedeli | `fù` per `fu` in tutte le passate | c. 4r r. 15 |
| R6 confine di carta | `A-056` (`ria` per *necessaria*), `A-057` (`rando` per *separando*) | cc. 14v-15v |
| R7 lettere dubbie, nessuna identificazione | `A-017`, *Riglione* reso «Origlione» per identificazione storica | c. 4r (prima applicazione) |
| R8 nessuna normalizzazione di livello B | `A-049` `-ttione` ridotto a `-tione`; `A-065` `habitatione`, `negocio` per `habitattione`, `negotio` | cc. 6v-15v |
| R9 la forma attesa non è la forma scritta | `segne`, `mesa`, `Colleggio`, `perficione` | cc. 4r, 5r |

Un caso istruttivo che non corrisponde a nessuna regola singola: in `A-022` (c. 2v) Gemini scrive `exemplare` dove il testimone ha `esemplare`, cioè *introduce* un latinismo che non c'è. È l'errore opposto alla normalizzazione, un'ipercorrezione: il modello sa che il testo è antico e lo «antichizza». La R4 («non uniformare, non modernizzare») non lo copre alla lettera.

Nota come la R7 contenga due regole: segnalare il dubbio, e non introdurre identificazioni. La seconda nasce da un errore in cui il modello «sapeva troppo».
</details>

### Esercizio 3.2 — Una contraddizione ancora aperta

**Materiale**: [*Nota al testo*](../../docs/Nota_al_testo.md), § 2 e tabella N4; [Prompt B v2.3](../../prompts/prompt-B-interpretativa.md), § 2, 4° N4.

Il Prompt B v2.3 ha corretto l'esempio di N4: `perficione` **resta** *perficione*. Ora rileggi la tabella N4 della *Nota al testo* 1.0.

1. Che cosa dice la riga `ci` per `zi`?
2. Secondo il README, quando prompt e norma divergono, quale prevale?
3. Che cosa succede se domani un collega rigenera il livello B partendo dalla *Nota* e non dal prompt?
4. Scrivi la correzione da fare e decidi se cambia il numero di versione della *Nota*.

<details>
<summary>Soluzione</summary>

1. La *Nota* 1.0 riporta ancora `perficione` > *perfezione*, con 2 occorrenze.
2. Prevale la norma. Quindi oggi la norma prescrive una forma che il suo stesso § 2 vieta, e che il prompt ha corretto.
3. Applicherebbe la tabella e produrrebbe *perfezione*, cioè l'intervento che il criterio-limite esclude. La contraddizione è uscita dal prompt ma è rimasta nella fonte che il prompt dichiara superiore.
4. Sostituire l'esempio con uno che cambi solo il nesso, come fa il prompt (`oracione` → *orazione*, `gracia` → *grazia*), e aggiungere la clausola «solo dove il nesso è l'unica differenza». Poiché corregge un errore senza cambiare il regime, è una revisione minore (1.0.1), da registrare nel CHANGELOG. Va però dichiarato che le unità già prodotte non ne sono toccate, perché l'esito validato era già *perficione*.
</details>

### Esercizio 3.3 — Scrivi tu la regola mancante

**Materiale**: [diplomatica](../../data/trascrizioni/A31_diplomatica.md), confini di carta 1v/2r, 3v/4r, 4r/4v, 4v/5r; [TEI diplomatica](../../tei/A31_diplomatica.xml), `editorialDecl`.

Il testimone usa il richiamo in tre modi diversi. **Prima** di leggere il Prompt B v2.3, § 2, 6° N7:

1. classifica i quattro confini indicati nei tre comportamenti;
2. scrivi in non più di cinque righe la regola per il livello B, compresa la posizione del marcatore di carta;
3. poi confronta la tua regola con quella del prompt e con le passate di Gemini all'unità 6.

<details>
<summary>Soluzione</summary>

1. 1v/2r `Vin` + `cenzo` + `cenzo`: compimento di parola spezzata. 3v/4r `del` + `Rigl:` + `Riglione` e 4r/4v `nel` + `Monas:` + `Monasterio`: anticipazione abbreviata di parola intera. 4v/5r `di` + `Gesù` + `Gesù,`: anticipazione piena.
2. Una formulazione possibile: «Il richiamo cade sempre. Se la carta seguente comincia con il compimento di una parola spezzata, la parola si ricompone e si colloca sulla carta in cui comincia. Se la carta seguente ripete per intero la parola anticipata, resta la parola del corpo scritto e il marcatore di carta la precede: *di / (c. 5r) Gesù*.»
3. All'unità 6 Gemini ha tenuto come testo la parola del richiamo, invertendo testo e nota di servizio: era proprio il caso che la v2.2 non copriva.
</details>

### Esercizio 3.4 — Un esperimento controllato

**Materiale**: cc. 1v-2r; un modello a tua scelta.

Scegli una sola istruzione del Prompt B (per esempio la riga di N5 su `et`) e scrivine una variante più debole, per esempio togliendo gli esempi. Esegui la versione originale e la variante, due volte ciascuna, in chat nuove. Conta le divergenze. Registra modello, data e versione come prescrive la garanzia V1.

<details>
<summary>Che cosa osservare</summary>

Se la variante senza esempi produce più divergenze o più interventi indebiti, hai misurato il peso degli esempi. Se non cambia nulla su un tratto breve, il risultato è comunque valido: dice che su quel tratto la regola era già sufficiente. Annota anche il numero di righe: una differenza su dieci righe non generalizza.
</details>

## Autoverifica

<details><summary>Perché conviene mettere esempi tratti dal testimone e non esempi inventati?</summary>

Perché ogni forma nominata nel prompt diventa più probabile nell'output, e quella che vuoi proteggere è la forma del testimone. Un esempio inventato protegge una forma che non incontrerai.
</details>

<details><summary>Lacuna e contraddizione: quale è peggio, e perché?</summary>

La contraddizione, perché il prompt sembra completo: il modello trova una regola e la applica, solo che è quella sbagliata. Una lacuna almeno produce un arresto o una divergenza visibile.
</details>

<details><summary>Che cosa significa che «l'arresto ha un costo»?</summary>

Che un modello che si ferma dove la norma aveva già deciso rimanda all'editore un lavoro inutile. Il rimedio non è chiedere al modello meno prudenza, ma rendere visibile il criterio dove gli elenchi lo nascondono.
</details>
