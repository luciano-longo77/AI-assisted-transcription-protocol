# 7. Agenti, strumenti e riproducibilità

**Durata**: 2 settimane, circa 7 ore

> **Domanda guida.** Come si costruisce un flusso di lavoro che un altro ricercatore possa ripetere, sapendo che il modello di domani non sarà quello di oggi?

## Obiettivi

Alla fine del modulo sai:

- spiegare che cosa distingue un **agente** da una chat;
- usare skill e sotto-agenti per eseguire passate indipendenti;
- usare git per tenere la storia di prompt, norme e dati;
- scrivere una dichiarazione d'ambiente completa (garanzia V1) e riconoscere quando le dichiarazioni del progetto non coincidono fra loro.

## Lezione

### Dalla chat all'agente

In una chat il modello riceve un messaggio e risponde. Un **agente** è un modello che lavora in un ciclo: riceve un compito, decide un'azione, usa uno **strumento** (leggere un file, eseguire un comando, cercare), guarda il risultato, decide l'azione successiva, finché il compito è finito. Claude Code, con cui è stato costruito questo corso, è un agente: legge il tuo repository, esegue script, scrive file, fa commit.

Per un progetto come il tuo l'agente cambia la scala del lavoro. Le operazioni ripetitive (confrontare quattro passate riga per riga, contare divergenze, compilare il log, convertire in TEI, controllare i richiami) si possono descrivere una volta ed eseguire sempre allo stesso modo.

### Skill: il metodo diventa eseguibile

Una **skill** è un pacchetto di istruzioni, ed eventualmente di script, che l'agente carica quando il compito lo richiede. Le tue `trascrizione-diplomatica` e `trascrizione-interpretativa` incapsulano il Prompt A e il Prompt B. Il vantaggio è la costanza: lo stesso testo di istruzioni a ogni esecuzione, con la sua versione. Il rischio è la deriva: se la skill e il file del prompt nel repository divergono, non sai più quale norma hai applicato.

### Sotto-agenti e indipendenza

[PARAMETRI](../../docs/PARAMETRI.md) dichiara che le passate di Claude sono state eseguite «in contesti indipendenti (sub-agenti)». È la scelta giusta: un sotto-agente parte con un contesto pulito e non vede le passate precedenti, quindi non le copia. Ma il modulo 5 ha mostrato il limite: due passate dello stesso modello in contesti indipendenti restano *una sola osservazione ripetuta*, perché il prior è lo stesso. L'indipendenza dei contesti è necessaria, non sufficiente.

### Git: la storia come fonte

Git registra ogni modifica di ogni file con data, autore e messaggio. Per un progetto filologico è una fonte: dice *quando* una norma è cambiata e *perché*. Tre pratiche contano più delle altre:

1. **commit piccoli con messaggi che spiegano il perché** («R6: confine di carta, dopo A-056 e A-057»), non il che cosa («Update file»);
2. un **CHANGELOG** curato a mano, come il tuo, che collega versioni e ragioni;
3. **tag** sulle versioni rilasciate e un **DOI** (per esempio con Zenodo) per citarle.

La storia di questo repository mostra molti commit con messaggi generici prodotti dall'interfaccia web («Add files via upload», «Update prompt-B-interpretativa.md»). Il CHANGELOG compensa, ma la storia dei file da sola non basta a ricostruire le ragioni.

### Il modello cambia sotto i tuoi piedi

Le [note editoriali](../../data/trascrizioni/A31_note-editoriali.md) dichiarano che le unità 1-4 sono state eseguite con Claude Opus 4.8 e le unità 5-6 con Claude Opus 5. I fornitori aggiornano e ritirano i modelli; un nome commerciale può indicare versioni diverse nel tempo. Conseguenze:

- la versione esatta e la data vanno registrate per ogni esecuzione (V1);
- un cambio di modello è una **variabile** dell'esperimento, come un cambio di prompt: va dichiarato e, se possibile, se ne misura l'effetto su un tratto di controllo;
- la riproducibilità piena (stesso input, stesso output) non è garantita. Si garantisce invece la **ripetibilità del metodo**: un altro ricercatore, con le stesse norme e il suo modello, può ripetere la procedura e confrontare i risultati.

### FAIR

Il protocollo dichiara l'adesione ai principi **FAIR**: dati *Findable* (identificatori persistenti, metadati), *Accessible* (protocolli aperti), *Interoperable* (formati standard come TEI e CSV), *Reusable* (licenze chiare, provenienza documentata). Il tuo repository ha già licenza, CITATION.cff, schema del log e vocabolari controllati. Il punto debole tipico è la coerenza delle dichiarazioni nel tempo.

## Concetti chiave

`agente` · `strumento` · `skill` · `sotto-agente` · `contesto indipendente` · `commit` · `CHANGELOG` · `tag e DOI` · `dichiarazione d'ambiente` · `ripetibilità del metodo` · `FAIR`

## Letture

- [Software Carpentry, *Version control with Git*](https://swcarpentry.github.io/git-novice/): lezione gratuita, pensata per ricercatori.
- [Documentazione di Claude Code](https://code.claude.com/docs): panoramica, skill e sotto-agenti.
- Nel repository: [CHANGELOG](../../CHANGELOG.md); [PARAMETRI](../../docs/PARAMETRI.md), «Regola di modifica»; [Protocollo](../../protocollo/Protocollo_v1.2.md), «Riproducibilità (FAIR)»; `Archive/CITATION.cff`.

## Esercizi su A 31

### Esercizio 7.1 — Le versioni dichiarate non coincidono

**Materiale**: [README](../../README.md) (i badge in alto); [Prompt A](../../prompts/prompt-A-diplomatica.md) e [Prompt B](../../prompts/prompt-B-interpretativa.md) (prima riga); [PARAMETRI.csv](../../data/PARAMETRI.csv), riga «Skill (correnti nel repo)»; [profilo del testimone](../../profili/BCP-2-Qq-A-31.md), intestazione.

Raccogli in una tabella la versione corrente di Prompt A e Prompt B dichiarata da ciascun documento. Che cosa trovi? Scrivi la correzione, e una regola che impedisca il ripetersi del problema.

<details>
<summary>Soluzione</summary>

Al momento della stesura del corso: i badge del README dicono Prompt A v1.5 e Prompt B v2.2; i file dei prompt sono v1.7 e v2.3; `PARAMETRI.csv` indica come correnti A v1.5 e B v2.2; il profilo del testimone cita A v1.6 e B v2.3. Quattro documenti, tre combinazioni diverse.

Nessuno di questi è un errore sul testo, ma un lettore esterno non sa quale norma sia in vigore. Correzione: allineare README, PARAMETRI e profilo a A v1.7 e B v2.3, distinguendo sempre la versione *corrente* da quella *con cui è stato prodotto ciascun tratto* (che le note editoriali già registrano bene).

Regola di prevenzione: la versione si scrive in un posto solo (per esempio la prima riga del prompt), e gli altri documenti la richiamano. Oppure un controllo automatico (esercizio 7.4) che confronti le versioni a ogni commit.
</details>

### Esercizio 7.2 — Ricostruisci la storia del Prompt B

**Materiale**: [CHANGELOG](../../CHANGELOG.md), versioni 0.9.0-0.12.0; `git log --follow prompts/prompt-B-interpretativa.md`.

Per ogni passaggio di versione del Prompt B (v2.1 → v2.2 → v2.3) indica: data, unità che l'ha provocato, difetto riparato (lacuna, contraddizione o sotto-specificazione), effetto sul regime editoriale. Poi valuta: i messaggi di commit bastano da soli a ricostruire questa storia?

<details>
<summary>Soluzione indicativa</summary>

- **v2.1 → v2.2**: dopo le unità 1-4 (dicembre 2026); difetto: lacuna sul trattamento del richiamo al livello B; regime invariato (*Nota* 1.0), contatori non azzerati.
- **v2.2 → v2.3**: dopo l'unità 6; tre difetti: la contraddizione su `perficione` (§ 1 contro tabella N4), la sotto-specificazione di `Padri Predicatori` (N8), la lacuna sulla parola scritta due volte (N7). Aggiunta la verifica della gerarchia prima dell'arresto (§ 6).

Le date e i dettagli vanno verificati sul CHANGELOG. I messaggi di commit da soli non bastano: molti sono generici. Il CHANGELOG è la vera fonte.
</details>

### Esercizio 7.3 — Il cambio di modello fra unità 4 e 5

**Materiale**: [note editoriali](../../data/trascrizioni/A31_note-editoriali.md), «Provenienza e versioni»; [PARAMETRI](../../docs/PARAMETRI.md).

Fra l'unità 4 e l'unità 5 cambiano insieme tre cose: il modello Claude (Opus 4.8 → Opus 5), le versioni dei prompt (A v1.4 → v1.5, B v2.1 → v2.2) e la modalità delle passate (sotto-agenti → chat indipendenti).

1. Perché questo complica il confronto delle densità prima e dopo?
2. Le note dicono che i contatori non si azzerano perché la *Nota al testo* non è cambiata. È sufficiente?
3. Scrivi la dichiarazione V1 per l'unità 5, completa.
4. Proponi un esperimento minimo per separare l'effetto del modello da quello del prompt.

<details>
<summary>Soluzione</summary>

1. Se la densità cambia, non sai se è merito del modello, del prompt o della modalità: tre variabili cambiate insieme sono confuse.
2. È sufficiente per la comparabilità *normativa* (gli interventi si misurano contro la stessa norma), non per quella *sperimentale*. Va dichiarato come limite.
3. Per esempio: «Unità 5, cc. 3v-4r. Livello A: Prompt A v1.5; Claude Opus 5 e Gemini Hydrogen Thinking; K = 2 per modello, in chat indipendenti; temperatura non impostabile dall'interfaccia; sessioni del 2026-12-04. Livello B: Prompt B v2.2, *Nota al testo* 1.0, stesse condizioni.»
4. Rieseguire una sola unità già validata (per esempio c. 1r) con il nuovo modello e il vecchio prompt, e con il vecchio modello, se ancora disponibile, e il nuovo prompt. Bastano poche righe per vedere se l'effetto è grande.
</details>

### Esercizio 7.4 — Progetta l'automazione del confronto

**Materiale**: le passate grezze di un'unità; [`strumenti/cer.py`](../strumenti/cer.py); un agente come Claude Code.

Scrivi la specifica, in italiano e senza codice, di un'automazione che:

1. riceve le K passate di due modelli per un'unità;
2. le allinea riga per riga con la diplomatica validata;
3. produce per ogni riga: unanime sì/no, quale passata ha ragione, tipo di divergenza;
4. scrive un CSV con le colonne del foglio `LOG_ERRORI` già compilate dove possibile, lasciando vuote quelle che richiedono l'editore.

Poi, se vuoi, chiedi a un agente di implementarla e leggi il codice prima di usarlo.

<details>
<summary>Indicazioni</summary>

La decisione chiave è che cosa l'automazione **non** compila: `CORREZIONE_UMANA`, `DECISIONE_EDITORIALE` ed `ESITO` restano all'editore. L'automazione prepara il lavoro, non lo conclude: è lo stesso principio del protocollo applicato agli strumenti. `cer.py` fornisce già il confronto riga per riga; manca la classificazione, che può essere proposta dal modello e confermata da te.
</details>

## Autoverifica

<details><summary>Perché lo stesso prompt può dare risultati diversi in due giorni diversi?</summary>

Perché il modello può essere stato aggiornato e perché la generazione ha una componente non deterministica. Per questo si registrano modello, versione, data e parametri.
</details>

<details><summary>Che cosa garantisce un sotto-agente rispetto a una seconda domanda nella stessa chat?</summary>

Che la seconda passata non veda la prima e non la copi. Non garantisce che i due errori siano indipendenti, perché il modello resta lo stesso.
</details>

<details><summary>Riproducibilità e ripetibilità: qual è la differenza che conta qui?</summary>

Riprodurre è ottenere lo stesso output dallo stesso input: con modelli che cambiano non è garantito. Ripetere il metodo è applicare la stessa procedura e confrontare i risultati: è ciò che il protocollo rende possibile.
</details>
