# 8. Limiti, etica e metodo

**Durata**: 1 settimana, circa 4 ore

> **Domanda guida.** Che cosa resta, e deve restare, una decisione dello studioso? E che cosa devi dichiarare a chi legge la tua edizione?

## Obiettivi

Alla fine del modulo sai:

- riconoscere il **bias** di un modello come problema epistemico, non solo tecnico;
- valutare le questioni di diritti e di riservatezza legate a immagini e dati;
- scrivere una dichiarazione d'uso dell'AI precisa e verificabile;
- collocare il tuo lavoro nel quadro europeo, il Regolamento sull'intelligenza artificiale e le norme d'integrità della ricerca.

## Lezione

### Il bias come problema di conoscenza

Nei moduli precedenti il bias è apparso come tendenza statistica: il modello preferisce le forme dell'italiano di oggi. Qui conviene vederne la conseguenza. La *Nota al testo*, § 2, ricorda che per una scrivente di area semicolta «gli scarti dalla norma sono spie per valutare le competenze linguistiche di chi scrive, e normalizzare le cancella». Un modello che regolarizza in silenzio (`segne` → *segno*, `mesa` → *messa*, `tenino` → *tengono*) non commette solo un errore di trascrizione: **cancella prove** sulla cultura scritta di una monaca del Cinquecento. Il bias del modello coincide con la direzione in cui la storia della lingua ha già marginalizzato queste scritture.

Per questo il tuo protocollo separa i livelli. Il livello A conserva tutto e il livello B normalizza solo la veste grafica, dichiarando ciò che perde. Il conflitto, dice la *Nota*, «non è risolto, è spostato», e spostarlo dichiarandolo è una scelta onesta.

### Diritti, immagini, riservatezza

Tre domande da porsi prima di mandare un'immagine a un modello in rete:

1. **Le condizioni della biblioteca.** Le riproduzioni dei beni culturali pubblici sono regolate in Italia dal Codice dei beni culturali (artt. 107-108) e dal regolamento della biblioteca. Verifica che cosa consente la Biblioteca comunale di Palermo sull'uso delle immagini e sulla loro pubblicazione, e dichiaralo.
2. **Le condizioni del servizio.** Leggi se il fornitore usa i dati caricati per addestrare i modelli e se puoi disattivarlo. Per un manoscritto del Cinquecento il problema è di diritti più che di riservatezza; per carteggi recenti o documenti con dati personali diventa centrale.
3. **La licenza dell'output.** La tua edizione è CC BY 4.0. Il testo prodotto da un modello e poi validato da te è tuo lavoro editoriale; il contributo del modello va dichiarato, non nascosto.

### Dichiarare l'uso

Una dichiarazione utile non dice «è stata usata l'AI». Dice:

- **che cosa** ha fatto la macchina: bozze diplomatiche dall'immagine, bozze interpretative dalla diplomatica validata;
- **con che cosa**: modelli e versioni, prompt e versioni, date, parametri (V1);
- **che cosa** ha fatto l'editore: validazione sull'originale di ogni lezione, decisioni normative, apparato, identificazioni;
- **come si verifica**: dove sono il log, le passate, le norme.

Le norme europee d'integrità della ricerca (ALLEA, revisione 2023) chiedono di dichiarare l'uso di strumenti di AI e mantengono la responsabilità del contenuto in capo al ricercatore. Il tuo protocollo ha già tutti gli elementi: si tratta di riunirli in un testo breve per il lettore.

### Il quadro europeo

Il Regolamento (UE) 2024/1689 sull'intelligenza artificiale pone gli obblighi più pesanti sui **fornitori** di modelli e sui sistemi ad alto rischio. L'uso di un modello per trascrivere manoscritti in un progetto di ricerca non rientra fra gli usi ad alto rischio. Leggi comunque l'articolo 50, sugli obblighi di trasparenza per i contenuti generati, e l'articolo 2, sull'ambito di applicazione, comprese le eccezioni per la ricerca scientifica: ti servono per scrivere con cognizione di causa la sezione etica di un progetto europeo come AURORA.

### Il confine del metodo

La garanzia V6 tratta la **non-delegabilità come esito valido**: i casi in cui la macchina si ferma non sono fallimenti ma «risultati positivi che mappano il confine del metodo». È forse l'idea più originale del protocollo. Nel log della prima applicazione gli 8 eventi `non_delegabile` sono quasi tutti fenomeni genetici (rivergature, cancellature) o letture incerte: il confine passa esattamente dove serve l'occhio sull'originale e la competenza paleografica. Un metodo che sa dire dove smette di funzionare è più affidabile di uno che funziona sempre.

## Concetti chiave

`bias` · `spia linguistica` · `diritti di riproduzione` · `dati di addestramento` · `dichiarazione d'uso` · `responsabilità` · `AI Act` · `integrità della ricerca` · `non-delegabilità`

## Letture

- [Regolamento (UE) 2024/1689 sull'intelligenza artificiale](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), artt. 2 e 50.
- [ALLEA, *The European Code of Conduct for Research Integrity*](https://allea.org/code-of-conduct/), revisione 2023.
- Bender e altri, *On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?*, FAccT 2021.
- Nel repository: [*Nota al testo*](../../docs/Nota_al_testo.md), §§ 2, 4, 9, 10; [Protocollo](../../protocollo/Protocollo_v1.2.md), «Garanzie».

## Esercizi su A 31

### Esercizio 8.1 — Le spie che sopravvivono e quelle che no

**Materiale**: [diplomatica](../../data/trascrizioni/A31_diplomatica.md) e [interpretativa](../../data/trascrizioni/A31_interpretativa.md), cc. 1r-5r; [*Nota al testo*](../../docs/Nota_al_testo.md), §§ 3-4.

Trova almeno sei tratti linguistici della scrivente che sopravvivono **solo** al livello A e sei che sopravvivono **anche** al livello B. Per ciascuno indica la carta. Poi rispondi: un linguista che usasse solo il livello B, che cosa non potrebbe studiare?

<details>
<summary>Soluzione</summary>

Solo al livello A: la *h* etimologica (`hauea`, `hebbe`, `humiltà`); i nessi latinizzanti (`Concettione`, `oratione`, `offitio`, `exortattioni`); `et` per la congiunzione; u/v (`uita`, `Giouanna`); gli accenti grafici del testimone (`fù`, `à`, `dà`, l'oscillazione `fu`/`fù`); le maiuscole reverenziali (`La`, `Lei`); la punteggiatura originale; la divisione di riga.

Anche al livello B: `segne` (c. 4r), `mesa` (c. 4r), `tenino` (c. 4r), `doppo` (c. 3r), `dui` (c. 2r), `delli` (c. 1r), `avea` accanto ad *aveva*, `monasterio`, `offizio`, `etiam`, `infancia`, `instituto`, `concurso`, `perficione`, l'oscillazione `Giesù`/`Gesù`, `Immaculata`, `colleggio`, `aggiutare`.

Con il solo livello B non si studiano la grafia, il sistema abbreviativo, l'interpunzione, l'uso della maiuscola come segno di rispetto: cioè proprio gli indizi della formazione scrittoria della monaca. Per questo il livello A è pubblicato accanto e non sotto.
</details>

### Esercizio 8.2 — Scrivi la dichiarazione d'uso dell'AI

**Materiale**: [note editoriali](../../data/trascrizioni/A31_note-editoriali.md), «Provenienza e versioni»; [PARAMETRI](../../docs/PARAMETRI.md); [Protocollo](../../protocollo/Protocollo_v1.2.md).

Scrivi la dichiarazione da inserire nella *Nota al testo* dell'edizione di A 31, in non più di 200 parole. Deve contenere le quattro informazioni della lezione.

<details>
<summary>Un modello di partenza</summary>

> **Uso di modelli di intelligenza artificiale.** Le bozze delle trascrizioni sono state prodotte con due modelli linguistici multimodali, Claude (Anthropic; Opus 4.8 per frontespizio–c. 3r, Opus 5 per cc. 3v–5r) e Gemini (Google; Hydrogen Thinking), secondo il protocollo di trascrizione AI-assistita v1.2: livello diplomatico dall'immagine con il Prompt A (v1.4–v1.5), livello interpretativo dalla diplomatica validata con il Prompt B (v2.1–v2.2), due passate indipendenti per modello. Ogni lezione è stata verificata dall'editore sull'originale; nessuna lezione è stata accolta per accordo fra i modelli. Le decisioni normative, le identificazioni, l'apparato e la codifica TEI sono dell'editore. Ogni intervento sulle bozze è registrato nel log editoriale, pubblicato con le passate, i prompt e i parametri nel repository [identificatore].

Adatta versioni e date al tratto che pubblichi, e verifica che coincidano con PARAMETRI (esercizio 7.1).
</details>

### Esercizio 8.3 — La mappa dei non delegabili

**Materiale**: `Archive/data/csv/LOG_ERRORI.csv`, eventi con `ESITO = non_delegabile`; [Prompt B](../../prompts/prompt-B-interpretativa.md), § 6.

Elenca gli otto eventi non delegabili della prima applicazione. Per ciascuno scrivi quale conoscenza o quale accesso mancava al modello (l'originale fisico, la paleografia, la storia locale, la logica della norma). Poi rispondi: il confine fra delegabile e non delegabile è fisso, o si sposta con il progredire del progetto?

<details>
<summary>Soluzione</summary>

Gli eventi sono `A-005`, `A-006`, `A-007`, `A-042`, `B-016`, `A-077`, `A-078`, `B-047`. Quasi tutti richiedono l'**originale fisico** (rivergature, cancellature, inchiostri diversi: A-005, A-007, A-042, A-078) o la **lettura paleografica** di un punto incerto (A-006, `15` o `13`; A-077, la lacuna). `B-016` è un caso inverso, un falso non delegabile: il modello inventa una crux genetica. `B-047` è un'omissione di carte per un problema di input.

Il confine si sposta in una direzione sola per i casi di norma: ogni lacuna o contraddizione chiusa nel prompt toglie casi al non delegabile (lo mostra la storia del Prompt B). Non si sposta per i casi materiali: nessun miglioramento del prompt dà al modello l'accesso all'inchiostro. Questa asimmetria è un risultato del progetto, da scrivere nell'articolo.
</details>

## Autoverifica

<details><summary>Il principio «acceleratore sotto supervisione, non decisore» dove diventa concreto?</summary>

Nel log, dove ogni intervento umano è registrato, nella validazione sull'originale di ogni lezione e nella marca `non_delegabile`. Le norme emergono dalle decisioni dell'editore, non dalle proposte del modello.
</details>

<details><summary>Perché dire «è stata usata l'AI» non basta?</summary>

Perché non permette al lettore di valutare né di verificare. Servono che cosa ha fatto la macchina, con quali strumenti e versioni, che cosa ha deciso l'editore, e dove sono i dati.
</details>

<details><summary>In che senso il bias del modello è un problema di conoscenza?</summary>

Perché cancella, in modo sistematico e silenzioso, proprio le tracce che permettono di studiare chi scriveva fuori dalla norma. Non è solo un errore da correggere: è una distorsione con una direzione precisa.
</details>
