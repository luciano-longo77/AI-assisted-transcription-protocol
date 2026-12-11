# 1. Che cos'è l'intelligenza artificiale

**Durata**: 2 settimane, circa 6 ore

> **Domanda guida.** Di che cosa parliamo, esattamente, quando diciamo «intelligenza artificiale»? E che cosa fa, in concreto, la macchina nel protocollo di trascrizione di A 31?

## Obiettivi

Alla fine del modulo sai:

- distinguere un sistema che segue **regole scritte** da uno che **apprende dagli esempi**;
- collocare con precisione *machine learning*, *deep learning*, *modello generativo* e *LLM*;
- raccontare in dieci righe la storia che porta dai sistemi esperti al transformer;
- dire in quali punti della filiera editoriale di A 31 lavora una macchina e in quali una persona.

## Lezione

### Due modi di far fare a una macchina una cosa «intelligente»

Il primo modo è scrivere le regole. Chi conosce il dominio le formula, un programmatore le traduce in istruzioni, la macchina le esegue sempre nello stesso modo. È l'**AI simbolica**: i sistemi esperti degli anni Settanta e Ottanta, ma anche, in piccolo, una tabella di sostituzione che trasforma `-ij` finale in `-i`. Un sistema così è trasparente e prevedibile. Il suo limite è che sa fare solo quello che qualcuno ha previsto.

Il secondo modo è mostrare alla macchina molti esempi di ingresso e di uscita corretti e lasciarle trovare da sé la funzione che li collega. È il **machine learning**. Nessuno scrive la regola: la regola è nei numeri del modello, che si sono aggiustati durante l'addestramento. Un sistema così generalizza a casi mai visti, ma non sai mai fino in fondo *perché* risponde come risponde, e risponde in base a ciò che ha visto più spesso.

Il tuo progetto sta esattamente sul confine tra i due. La [*Nota al testo*](../../docs/Nota_al_testo.md) è un sistema di regole: nove classi, un ordine di applicazione, un criterio-limite che prevale su tutto. Il [Prompt B](../../prompts/prompt-B-interpretativa.md) traduce quelle regole in linguaggio naturale e le consegna a un sistema statistico. Quasi tutto ciò che il log registra nasce da questa traduzione: dove la regola è chiara il modello la esegue, dove la regola tace o si contraddice il modello torna a fare ciò che fa per natura, cioè scegliere la forma più probabile.

### I cerchi concentrici

Pensali come quattro cerchi uno dentro l'altro.

- **Intelligenza artificiale**: ogni tecnica che fa svolgere a una macchina compiti che riteniamo richiedano intelligenza. Include anche i sistemi a regole.
- **Machine learning**: il sottoinsieme che impara dai dati. Un classificatore che distingue lettere maiuscole e minuscole dopo aver visto migliaia di esempi è machine learning.
- **Deep learning**: il machine learning fatto con **reti neurali** a molti strati. Ogni strato trasforma i dati in una rappresentazione un po' più astratta: dai tratti di penna alle lettere, dalle lettere alle parole.
- **Modelli generativi e LLM**: reti che non si limitano a classificare ma *producono* nuovi dati (testo, immagini). Un *Large Language Model* è un modello generativo di testo addestrato su quantità enormi di scritti. I modelli che usi, Claude e Gemini, sono LLM **multimodali**: leggono anche immagini.

### Una storia in sette date

| anno | che cosa succede | perché ti riguarda |
|---|---|---|
| 1956 | Seminario di Dartmouth: nasce il nome *artificial intelligence* | l'idea iniziale è simbolica: ragionare con regole |
| anni '70-'80 | sistemi esperti | regole scritte a mano, fragili fuori dal loro dominio |
| anni '90-2000 | machine learning statistico; OCR commerciale | i primi testi a stampa digitalizzati in massa |
| 2012 | le reti profonde vincono nel riconoscimento di immagini | la visione artificiale diventa affidabile |
| 2016-2019 | progetto europeo READ e Transkribus | l'HTR dei manoscritti diventa uno strumento d'archivio |
| 2017 | articolo *Attention Is All You Need*: il **transformer** | l'architettura di tutti gli LLM attuali |
| 2022 → | LLM conversazionali, poi multimodali | un unico modello legge l'immagine e scrive il testo |

### Dove stava l'AI nelle DH prima degli LLM

OCR e HTR per passare dall'immagine al testo; stilometria per l'attribuzione (il *Delta* di Burrows è del 2002); riconoscimento di entità (persone, luoghi) nei testi storici; *topic modeling* sui grandi corpora. Tutte tecniche che fanno **una cosa sola**. La novità degli LLM è che un solo modello, istruito a parole, fa molte cose diverse. È anche il loro rischio: fa con la stessa sicurezza le cose che sa fare e quelle che non sa fare.

### I tre ruoli della macchina nel protocollo

Il protocollo assegna alla macchina due ruoli e gliene vieta un terzo.

1. **Lettore** (livello A): dall'immagine al testo diplomatico. Qui l'errore è oggettivo: sulla carta c'è scritto `segne` oppure no.
2. **Esecutore di norme** (livello B): dalla diplomatica validata al testo interpretativo, applicando le nove classi. Qui si parla di *intervento*, non di errore (garanzia V5).
3. **Decisore**: mai. Il principio del README, «un LLM opera come acceleratore sotto supervisione, non come decisore», è la scelta di metodo da cui discende tutto il resto: il log, la validazione sull'originale, i casi `non_delegabile`.

## Concetti chiave

`AI simbolica` · `machine learning` · `rete neurale` · `deep learning` · `modello generativo` · `LLM` · `multimodale` · `addestramento`

## Letture

- [Elements of AI](https://www.elementsofai.com/), corso gratuito dell'Università di Helsinki, disponibile anche in italiano. Fai i capitoli 1-3.
- Melanie Mitchell, *Artificial Intelligence: A Guide for Thinking Humans*, 2019. Capitoli 1-2: la storia raccontata bene, con attenzione ai limiti.
- Nel repository: [README](../../README.md) e [Protocollo v1.2](../../protocollo/Protocollo_v1.2.md), §§ 1-3.

## Esercizi su A 31

### Esercizio 1.1 — Regole o esempi?

**Materiale**: [*Nota al testo*](../../docs/Nota_al_testo.md), § 3, classi N2, N5, N6 e N8.

Per ciascuna delle quattro classi rispondi: potrebbe eseguirla un programma che fa sostituzioni meccaniche (cerca X, scrivi Y)? Se no, che cosa deve *sapere* chi la applica? Dai per ogni classe un esempio tratto dal frontespizio o da c. 1r.

<details>
<summary>Soluzione</summary>

- **N2** (u/v, i/j): solo in parte. `-ij` finale → `-i` è meccanico. Ma `u` → `v` solo quando ha valore consonantico: `uita` → *vita*, non `uirtù` → *virtv*. Serve sapere come si pronuncia la parola.
- **N5** (`et`): quasi meccanica. `et` + consonante → *e*, `et` + vocale → *ed*: «corretta et emendata» → *corretta ed emendata*. Basta guardare la lettera seguente. Attenzione però al latino, che non si normalizza.
- **N6** (accenti): no. `à` diventa *a* se è preposizione («à fondare», c. 1r), ma `hà` verbo diventa *ha*. Bisogna riconoscere la funzione grammaticale.
- **N8** (maiuscole): no, ed è la classe più lontana dalla meccanica. *Casa Professa* resta maiuscola perché è il nome proprio di un'istituzione individuata; *Monasterio* scende a minuscola. Serve conoscenza storica. Non a caso è la classe che il registro marca come *verifica documentaria*.

Ne segue una gerarchia di delegabilità: più una classe richiede conoscenza del mondo, meno è delegabile.
</details>

### Esercizio 1.2 — Disegna la filiera del frontespizio

**Materiale**: [note editoriali](../../data/trascrizioni/A31_note-editoriali.md), tabella «Esiti validati, unità per unità»; [TEI diplomatica](../../tei/A31_diplomatica.xml).

Disegna a mano la filiera che porta il frontespizio di A 31 dalla fotografia al file TEI. Per ogni passaggio segna chi lavora: un modello statistico, una regola scritta, una persona. Poi rispondi: in quale passaggio è stata letta la «‑a» di «da» rivergata su «‑i»?

<details>
<summary>Soluzione</summary>

Immagine → passata A di Claude e di Gemini (modello statistico, guidato dal Prompt A, che è una regola in linguaggio naturale) → confronto e validazione sull'originale (persona) → passata B (modello + Prompt B) → validazione (persona) → codifica TEI (persona) → log (persona).

La rivergatura di «da» non l'ha vista nessun modello. È entrata nel log come `A-005`, tipo `stratificazione_genetica`, con esito `non_delegabile`, e nel TEI come `<note type="genetica">`. È un fenomeno materiale che la fotografia mostra male e che il modello, addestrato a produrre testo pulito, non ha motivo di segnalare.
</details>

### Esercizio 1.3 — Il vocabolario del tuo log

**Materiale**: [data dictionary](../../schema/data-dictionary.md); `data/LISTE.csv`.

Il vocabolario `TIPO_ERRORE` ha 23 voci. Dividile in due gruppi: errori di **lettura**, che avvengono fra immagine e testo, ed errori di **norma**, che avvengono fra testo e testo. Quali voci stanno in entrambi i gruppi?

<details>
<summary>Soluzione indicativa</summary>

Lettura: `confusione_grafica`, `carattere_non_riconosciuto`, `illeggibile_non_segnalato`, `omissione_testo`, `duplicazione_testo`, `segmentazione_riga_errata`, `stratificazione_genetica`.
Norma: `normalizzazione_indebita`, `normalizzazione_mancata`, `latino_normalizzato_indebitamente`, `forma_lessicale_incoerente`.
In entrambi: `accentazione_errata`, `maiuscola_minuscola_errata`, `unione_separazione_errata`, `punteggiatura_errata`, gli scioglimenti di abbreviazione. Per esempio una maiuscola sbagliata al livello A è un errore di lettura, al livello B è un intervento di norma.
Questa doppia appartenenza è il motivo per cui la garanzia V5 chiama *errore* il primo caso e *intervento* il secondo.
</details>

## Autoverifica

<details><summary>Un correttore ortografico basato su un dizionario è machine learning?</summary>

No, se si limita a confrontare le parole con una lista: è un sistema a regole. Lo diventa se le correzioni che propone sono apprese da esempi di errori corretti.
</details>

<details><summary>Il Prompt B trasforma il modello in un sistema a regole?</summary>

No. Le istruzioni cambiano le probabilità delle risposte, ma non garantiscono che la regola venga eseguita. La prova sta nelle note editoriali: dove la norma tace o si contraddice, le passate divergono anche da sé stesse.
</details>

<details><summary>Perché, nel tuo protocollo, la macchina non deve mai essere «decisore»?</summary>

Perché decidere richiede di rispondere delle ragioni della scelta, e il modello non ha ragioni, ha probabilità. Inoltre le sue scelte sono sistematicamente spostate verso la lingua di oggi. La decisione resta all'editore e lascia traccia nel log.
</details>
