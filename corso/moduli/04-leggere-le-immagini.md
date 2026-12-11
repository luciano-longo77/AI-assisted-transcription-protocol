# 4. Leggere le immagini: OCR, HTR, modelli multimodali

**Durata**: 2 settimane, circa 6 ore

> **Domanda guida.** Che cosa succede fra la fotografia della carta e il testo, e perché un modello che «legge bene» può comunque sbagliare nei punti che contano di più per il filologo?

## Obiettivi

Alla fine del modulo sai:

- descrivere le fasi di un sistema OCR o HTR e i loro errori tipici;
- spiegare in che cosa un modello multimodale differisce da un HTR dedicato;
- classificare gli errori di lettura del tuo log per meccanismo;
- distinguere l'**oscillazione paleografica**, che si segnala da sé, dalla **regolarizzazione**, che passa in silenzio.

## Lezione

### OCR e HTR

L'**OCR** riconosce caratteri a stampa: forme regolari, ripetute, ben separate. L'**HTR** (*Handwritten Text Recognition*) affronta la scrittura a mano, dove la stessa lettera cambia forma secondo le vicine, le parole si legano e la mano varia da carta a carta. Un sistema HTR lavora di solito in tre fasi:

1. **analisi del layout**: individua le regioni di testo, poi le righe, tracciando una *baseline* sotto ciascuna;
2. **riconoscimento**: per ogni riga una rete neurale produce la sequenza di caratteri più probabile;
3. **post-elaborazione**: eventuale modello linguistico, dizionari, regole.

I modelli HTR migliori sono **addestrati su una mano o su un gruppo di mani simili**, a partire da qualche decina di pagine trascritte a mano (la *ground truth*). Su una mano nota possono scendere a pochi errori ogni cento caratteri. Su una mano nuova peggiorano molto.

### Il modello multimodale

Claude e Gemini non sono HTR. Sono modelli linguistici che ricevono anche l'immagine. Guardano l'intera carta e **generano** il testo con lo stesso meccanismo di sempre: token dopo token, scegliendo il più probabile dato ciò che vedono *e* ciò che sanno della lingua. Il vantaggio è grande: riconoscono abbreviazioni, struttura, contesto, senza addestramento sulla mano. Il prezzo è altrettanto grande: il loro modello della lingua pesa sulla lettura molto più che in un HTR.

Il [Protocollo](../../protocollo/Protocollo_v1.2.md), § 7, colloca i due strumenti a livelli diversi: «se l'HTR risponde alla domanda *che cosa è scritto*, il modello editoriale AI-assistito risponde alla domanda *come deve essere scritto*». Nel tuo pilota il modello multimodale fa anche il lavoro dell'HTR, al livello A. È lì che si concentrano i suoi errori.

### Gli errori di lettura nel tuo log

Nei 135 eventi della prima applicazione (`Archive/data/csv/LOG_ERRORI.csv`) il tipo più frequente è `confusione_grafica` (38 eventi), seguito da `normalizzazione_indebita` (24). Ecco i meccanismi, con i tuoi esempi.

| meccanismo | esempi | carta |
|---|---|---|
| **confusione fra lettere simili** | `Biata` per *Riata* (A-004); `Iesu` per il nome sacro, con la G letta come I (A-003); `Aglata` per *Agliata* | frontespizio; c. 16r |
| **iniziale instabile del nome raro** | *Riglione* letto `Righione`, `Biglione`, «Origlione», sei varianti in tutto | c. 4r e successive |
| **scioglimento non richiesto** | Gemini scioglie `d(i)` dove *di* è scritto per esteso, circa 35 volte (A-019); `D(i)o` per *Dio* (A-047) | cc. 1v-11r |
| **scioglimento sbagliato** | `P(at)re` per `P(ad)re` (A-009) | frontespizio |
| **omissione** | `osserua za` senza titulus (A-026); `e ben` per *se ben* (A-024); `dede` per *diede* (A-032) | cc. 3r-6r |
| **lacuna riempita** | «con le braccia **in** Croce» dove c'è una lacuna (A-077, A-087) | c. 26r |
| **fenomeno materiale non visto** | la `-a` di «da» rivergata su `-i` (A-005); la cifra `4` di 1534 su un `9` (A-007) | frontespizio; c. 1r |
| **riga o carta perse** | la parola ripresa a inizio carta non resa (A-056, A-057); intere carte saltate (B-047) | cc. 14v-22r |

### Due famiglie di errore, due strategie

Le [note editoriali](../../data/trascrizioni/A31_note-editoriali.md) distinguono con precisione:

- **l'oscillazione paleografica** si vede: l'iniziale di *Riglione* cambia a ogni passata e chiunque si insospettisce. Confrontare più passate la fa emergere;
- **la regolarizzazione verso il previsto** non si vede: `fù` per `fu` lo fanno tutte e quattro le passate. Confrontare le passate non serve, perché concordano sull'errore.

La prima si combatte con la ripetizione e il confronto fra modelli. La seconda solo con l'**originale**, e con regole che nominano le forme a rischio.

### Che cosa il modello non vede

Una fotografia appiattisce l'inchiostro. Rivergature, cambi d'inchiostro, rasure, correzioni sovrascritte sono quasi sempre invisibili al modello. In più, il modello non ha alcun incentivo a segnalarle: produrre testo pulito è ciò che ha imparato a fare. Per questo il Prompt B le dichiara **non delegabili** (§ 6, punto 2), e per questo la riga «1534» di c. 1r porta una `<note type="genetica">` scritta dall'editore.

## Concetti chiave

`OCR` · `HTR` · `analisi del layout` · `baseline` · `ground truth` · `multimodale` · `oscillazione paleografica` · `regolarizzazione` · `fenomeno genetico`

## Letture

- [Transkribus](https://www.transkribus.org/): documentazione e modelli pubblici. Prova un modello per l'italiano del Cinque-Seicento, se disponibile.
- [eScriptorium](https://escriptorium.inria.fr/) e il motore Kraken: l'alternativa aperta, molto usata nelle edizioni digitali.
- Muehlberger e altri, *Transforming scholarship in the archives through handwritten text recognition: Transkribus as a case study*, «Journal of Documentation», 75/5, 2019.
- Nel repository: [Protocollo v1.2](../../protocollo/Protocollo_v1.2.md), § 7; [profilo del testimone](../../profili/BCP-2-Qq-A-31.md), sezioni sul sistema abbreviativo e sul richiamo.

## Esercizi su A 31

### Esercizio 4.1 — Il catalogo delle varianti di *Riglione*

**Materiale**: `Archive/data/csv/LOG_ERRORI.csv` (cerca `iglione`); `Archive/data/csv/LOOP_K.csv`; c. 1r r. 7 e c. 4r r. 1 della [diplomatica](../../data/trascrizioni/A31_diplomatica.md).

Raccogli tutte le forme con cui i modelli hanno reso il toponimo. Per ciascuna indica modello, carta e se l'errore era stabile nel loop. Poi rispondi: perché proprio l'iniziale? E perché una variante, «Origlione», è un errore di natura diversa dalle altre?

<details>
<summary>Soluzione</summary>

Si trovano almeno `Righione` (Claude, c. 16r, stabile 3/3), `Biglione` (Gemini, cc. 9v-10r, stabile), «Origlione» (A-017). L'iniziale è il punto più fragile perché le maiuscole di una mano corsiva sono le lettere più variabili, e per un nome raro il modello non ha un prior che lo aiuti.

«Origlione» è diverso: non è un errore di lettura ma un'**identificazione**. Il monastero è noto come San Giovanni dell'Origlione, e il modello ha sostituito la forma vergata con quella che conosce. È un errore *per eccesso di sapere*, ed è all'origine della seconda metà della R7: nessuna identificazione storica va introdotta a testo. L'identificazione resta all'apparato, dove il registro N8 la marca «verifica documentaria».
</details>

### Esercizio 4.2 — 1534: la cifra corretta

**Materiale**: c. 1r r. 13, immagine se la hai; [TEI diplomatica](../../tei/A31_diplomatica.xml), la `note type="genetica"` dopo «1534»; evento `A-007`.

Nessun modello ha segnalato che il `4` corregge un `9`.

1. Scrivi la porzione di Prompt A che *avrebbe dovuto* farlo segnalare. Esiste?
2. Perché il modello, anche vedendo qualcosa, tenderebbe a non dirlo?
3. Che cosa cambierebbe nel testo critico se la correzione fosse sfuggita anche all'editore?

<details>
<summary>Soluzione</summary>

1. Esiste: il § 6 del Prompt A chiede di mantenere «cancellature, ripetizioni, ripensamenti o riscritture evidenti» con i segni `‹canc. X›Y`. La parola chiave è *evidenti*: una rivergatura sottile su una fotografia non lo è.
2. Perché l'output pulito è quello che ha imparato a preferire, e perché segnalare richiede di essere sicuri che ci sia qualcosa, mentre il modello è sicuro soprattutto della forma più probabile.
3. La data di nascita della protagonista. Un 1539 al posto di 1534 sposta tutta la cronologia della *Vita*. È l'esempio più netto di perché la validazione sull'originale non è delegabile.
</details>

### Esercizio 4.3 — La lacuna riempita di c. 26r

**Materiale**: eventi `A-077`, `A-087`, `B-046`; [Prompt A](../../prompts/prompt-A-diplomatica.md), § 5.

Entrambi i modelli scrivono «con le braccia **in** Croce» dove il manoscritto ha una lacuna.

1. Spiega con il meccanismo del modulo 2 perché proprio «in».
2. Come si codifica correttamente il punto in TEI?
3. Perché questo errore è più pericoloso di un errore di lettura qualsiasi?

<details>
<summary>Soluzione</summary>

1. «Con le braccia in croce» è una locuzione fissa: dato il contesto, «in» ha una probabilità altissima. Il modello non vede la lacuna, vede una frase che conosce.
2. Con un `<gap reason="illegible"/>` (o `reason="damage"` se è un guasto del supporto), eventualmente con `@extent` e `@unit` se si stima l'estensione. Non con `<supplied>`, che sarebbe un'integrazione dell'editore.
3. Perché è plausibile. Un errore di lettura produce spesso una forma strana che attira l'occhio; un'integrazione produce la forma che il lettore si aspetta, e il lettore non la controlla.
</details>

### Esercizio 4.4 — HTR contro modello multimodale sulla stessa carta

**Materiale**: l'immagine di cc. 3v-4r; Transkribus o eScriptorium; un modello multimodale con il Prompt A v1.7.

Fai trascrivere le stesse 36 righe ai due sistemi. Confronta i risultati con la diplomatica validata usando lo strumento CER del corso. Classifica ogni errore nelle due famiglie, *oscillazione* e *regolarizzazione*.

<details>
<summary>Che cosa aspettarsi</summary>

Ci si può aspettare che l'HTR, senza un modello linguistico forte, faccia più errori di lettura «grezzi» (lettere sbagliate, parole spezzate male) e meno regolarizzazioni: tende a scrivere `segne` perché vede `segne`. Il modello multimodale tende a fare il contrario. Se l'esperimento conferma questa ipotesi, è un argomento per una filiera ibrida: HTR per il livello A, modello linguistico per il livello B. È anche la verifica della garanzia V4 (baseline) del protocollo.
</details>

## Autoverifica

<details><summary>Perché un HTR addestrato su una mano non funziona bene su un'altra?</summary>

Perché ha imparato le forme di lettera di quella mano. Una mano nuova presenta forme che il modello non ha visto, e il riconoscimento cala.
</details>

<details><summary>Qual è la differenza fra un errore che si segnala da sé e uno silenzioso?</summary>

Il primo cambia da passata a passata, quindi il confronto lo rivela. Il secondo è identico in tutte le passate, perché nasce dal prior condiviso: solo l'originale lo rivela.
</details>

<details><summary>Perché «Origlione» è un errore anche se il monastero si chiamava davvero così?</summary>

Perché la diplomatica registra ciò che è scritto, non ciò che il referente è. L'identificazione è una conoscenza dell'editore e va in apparato, dichiarata e verificabile.
</details>
