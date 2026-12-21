# AI-assisted-transcription-protocol
## Protocollo di trascrizione interpretativa AI-assistita
### AI-assisted interpretive transcription protocol

[![protocollo: v1.3](https://img.shields.io/badge/protocollo-v1.3-1f4e79)](protocollo/Protocollo_v1.3.md) [![Nota al testo: v1.0](https://img.shields.io/badge/Nota%20al%20testo-v1.0-2e6da4)](docs/Nota_al_testo.md) [![Prompt A: v1.9](https://img.shields.io/badge/Prompt%20A-v1.9-5b9bd5)](prompts/prompt-A-diplomatica.md) [![Prompt B: v2.6](https://img.shields.io/badge/Prompt%20B-v2.6-5b9bd5)](prompts/prompt-B-interpretativa.md)

---

## Indice

- [IT - Che cos'è](#it---che-cosè)
- [EN - What it is](#en---what-it-is)
- [Come funziona](#come-funziona)
- [Struttura / Layout](#struttura--layout)
- [Sorgenti e file generati](#sorgenti-e-file-generati)
- [La norma editoriale](#la-norma-editoriale)
- [Parametri dichiarati (a priori)](#parametri-dichiarati-a-priori)
- [Che cosa è stato misurato](#che-cosa-è-stato-misurato)
- [Dati](#dati)
- [Licenza / License](#licenza--license)

---

## IT - Che cos'è

Modello editoriale operativo per portare **su larga scala la trascrizione interpretativa** di manoscritti omogenei, mantenendo il controllo umano sulle decisioni normative. Un LLM opera come **acceleratore sotto supervisione**, non come decisore. Il protocollo distingue trascrizione **diplomatica (A)** e **interpretativa (B)**, registra ogni intervento in un **log** e ne astrae le **norme emergenti**.

Ciò che lo distingue da un'edizione digitale non è il testo, ma la **misura**: quanto intervento editoriale umano resta necessario, per classe di fenomeno, con il luogo di ciascun intervento. È la grandezza che i cataloghi di modelli non registrano, perché misurano l'errore della macchina e non il lavoro che resta all'uomo.

Perimetro sperimentale: **BCP 2 Qq A 31** (Biblioteca Comunale di Palermo), caso di applicazione principale e sede della formalizzazione delle norme; un corpus di testimoni esterni, eterogenei per mano e provenienza, come banco di trasferibilità.

## EN - What it is

An operational editorial model to make **interpretive transcription scalable** for homogeneous manuscript corpora, keeping human authority over normative decisions. An LLM acts as a **supervised accelerator**, not a decision-maker. The protocol separates **diplomatic (A)** and **interpretive (B)** transcription, logs every human intervention, and abstracts the **emerging norms**.

What sets it apart from a digital edition is not the text but the **measurement**: how much human editorial intervention is still required, by class of phenomenon, with the locus of each intervention.

## Come funziona

**L'edizione è la trascrizione interpretativa.** La diplomatica è un livello di servizio: non si pubblica, resta in archivio ed è la base su cui si verificano le trascrizioni. Si misura lo stesso, anzi si misura soprattutto lei, perché da una diplomatica pulita esce un'interpretativa più liscia: l'errore che non entra al livello A non va corretto al livello B.

### Un giro, su una carta

**1. Dall'immagine alle bozze.** La facciata va a cinque fonti sotto il Prompt A: Claude due volte e Gemini due volte in sessioni cieche, più una sessione a contesto esteso che conosce il protocollo e le unità precedenti. Cinque testi dello stesso originale.

**2. Collazione.** Le cinque bozze si confrontano fra loro e si tiene solo ciò su cui divergono. Ogni divergenza la decide l'editore sull'originale: nessuna lezione entra nel testo per voto, né perché i due modelli sono d'accordo, dato che due fonti possono sbagliare nella stessa direzione. Sul lotto 2, dieci facciate, le cinque passate del livello A divergono in 124 luoghi. Dopo la validazione il confronto fra le bozze e le carte dà 245 eventi, cioè 156 punti distinti, che finiscono nel log; al livello B le quattro passate cieche danno 118 eventi, 70 punti distinti, e il testo di riferimento è stato deciso sull'immagine in 21 luoghi.

**3. L'editore valida sull'originale.** È il passo che nessun programma fa. Da qui esce il testo attestato, che si scrive in un file per facciata, una riga per ogni riga del manoscritto:

```
carte/A31/001v.txt
────────────────────────────────────
si chiamò Giulia, e fù alleuata nel
tempo della sua fanciullezza con
...
come anche la Madre che si chiama=
ua Giouanna d'Afflitto, nel Battesimo
<richiamo: si>
```

L'`=` in fondo alla riga dice che la parola continua sotto. È il solo segno che serve: tutto il resto è ciò che sta sulla pagina.

**4. Da quel file esce tutto il resto.** `scripts/genera.py` e `genera_md.py` leggono la carta, il sistema abbreviativo e la struttura, e scrivono le due serializzazioni:

```
nel TEI    si chiamò Giulia, e fù alleuata nel<lb/>tempo della sua
           che si chiama<lb break="no"/>ua Giouanna d'Afflitto

nel .md    si chiamò Giulia, e fù alleuata nel / tempo della sua
           che si chiama/ua Giouanna d'Afflitto *<richiamo: si>*
```

Lo stesso `=` diventa `<lb break="no"/>` nel TEI e barra attaccata nel markdown. **Il testo esiste in un posto solo**, e le due forme non possono divergere perché nessuno le scrive a mano.

**5. La macchina controlla, e dice dove.** A ogni modifica delle sorgenti, `genera-edizione.yml` rigenera i due file, verifica che il TEI sia ben formato, poi li spoglia tutti e due della loro marcatura e confronta i testi parola per parola. Se la parola 412 non coincide, l'esecuzione fallisce scrivendo quale. In più `controlla_integrita.py` gira su ogni commit e segnala un documento che perde più di un terzo delle righe o un csv che cambia numero di colonne: serve contro il caricamento della copia sbagliata, che è già capitato tre volte.

**6. La diplomatica validata va al livello B.** Le nove classi della *Nota al testo* le applica `scripts/normalizza.py`, con il lessico del testimone (`norma/A31-lessico.json`) e le decisioni di lettura di `decisioni/A31/`; i luoghi che la norma non decide da sola tornano all'editore. Il Prompt B serve alle passate cieche che misurano i modelli al livello B e al primo lotto di un testimone nuovo, da cui il motore impara il lessico. L'edizione interpretativa deve coincidere, parola per parola e segno per segno, con il testo B convalidato dall'editore, e la generazione si ferma se non coincide.

**7. Ogni intervento finisce nel log**, con la carta, la riga, il tipo di errore, la forma proposta dalla macchina e la correzione umana. Fino al lotto 1 ci finiva **a mano**, ed era il punto più costoso del giro. Dal lotto 2 le righe le ricava `scripts/log_dal_diff.py` dal confronto fra le bozze conservate in `bozze/` e le carte validate, e l'editore convalida la classe proposta **per eccezioni** con `scripts/convalida.py`: verifica uno per uno i casi dubbi, le classi interpretative e un campione casuale delle classi meccaniche, e accetta in blocco il resto, dichiarandolo riga per riga.

**8. A chiusura di lotto si misura.** Densità di intervento per classe, confronto con la soglia, verdetto di stabilizzazione sulle dieci facciate. Da lì escono le norme emergenti e il profilo del testimone, che diventano il terzo input dei prompt del lotto successivo: **è questa freccia all'indietro che fa scendere il costo del lotto dopo.**

<details>
<summary>Vedi lo schema del giro</summary>

![Schema del flusso di lavoro attuale](docs/img/schema-oggi.png)

</details>

### Che cosa cambia nella fase 2

Quattro dei cambiamenti descritti qui sotto sono già in opera dal lotto 2: la bozza conservata, il log ricavato dal diff, il livello B generato dal normalizzatore, il TEI interpretativo con la forma vergata accanto a quella normalizzata. Restano da fare il modello addestrato e l'interfaccia.

**Le cinque bozze diventano una.** Un modello addestrato sulle trascrizioni già validate: deterministico, senza chiavi API, rieseguibile fra dieci anni. Le trascrizioni che l'editore valida oggi sono il suo materiale di addestramento, e si producono come scarto del lavoro ordinario.

**La bozza si conserva** in `bozze/`, invece di essere scartata. È il dato grezzo dell'esperimento: permette a un terzo di rifare la misura invece di crederci sulla parola.

**Il log si ricava dal diff** fra la bozza conservata e il testo validato. Ogni differenza è una riga, con il suo luogo: il passo 7 smette di costare tempo, e all'editore resta solo la ragione di una decisione, dove c'è una ragione.

**Anche il livello B esce dall'LLM.** Nella *Nota al testo* otto classi su nove sono sostituzioni con le loro liste d'eccezione, e i casi riservati all'editore sono marcatori riconoscibili (`// (c. ?)`, `[?]`, `[lettera incerta]`), non giudizi. Resta `N9`, la punteggiatura dove il segno decide il senso, che la norma riserva già all'editore. Il normalizzatore non sostituisce l'editore: sostituisce l'LLM fra la diplomatica validata e l'editore.

**L'edizione diventa un TEI solo, con la diplomatica dentro.** Ogni forma normalizzata porta accanto la forma vergata, in `choice` con `orig` e `reg`: chi legge vede il testo regolarizzato, chi studia la lingua della scrivente risale a ciò che sta sulla carta, e nessuna normalizzazione è irreversibile.

**Si entra dall'interfaccia.** Chi usa lo strumento carica l'immagine, e il caricamento avvia il giro; alla fine riceve la trascrizione **e il log della propria misura**. L'editore del disegno è lui: il passo umano non sparisce perché il manoscritto è di un altro, cambia solo chi lo compie.

<details>
<summary>Vedi lo schema della fase 2</summary>

![Schema del flusso di lavoro della fase 2](docs/img/schema-fase2.png)

</details>

## Struttura / Layout

```
.
├── protocollo/      documento del protocollo (v1.3)
├── prompts/         Prompt A v1.9 e Prompt B v2.6 (pronti-skill), licenza MIT
├── skills/          le skill, generate dai prompt
├── docs/            norma editoriale (Nota al testo), suo fondamento comparativo,
│                    parametri dichiarati a priori
├── profili/         profilo del testimone: abitudini della mano, terzo input dei prompt
├── schema/          data dictionary del log (campi + vocabolari controllati)
│
│   ── SORGENTI, si modificano a mano ──
├── carte/           il testo attestato, un file per facciata, una riga per riga
├── norma/           sistema abbreviativo, struttura, intestazioni dell'edizione
├── decisioni/       le decisioni editoriali: di regime (regime.json) e di lettura,
│                    ancorate a carta, riga e parola
│
│   ── GENERATI, non si modificano a mano ──
├── tei/             diplomatica (A), di servizio · interpretativa (B), l'edizione
├── data/trascrizioni/  testi di lettura ai due livelli (le note editoriali,
│                    A31_note-editoriali.md, si scrivono a mano)
├── ground-truth/    il testo validato riga per riga, esportato dalle carte
│
│   ── DATI DELLA MISURA ──
├── bozze/           le passate dei modelli, con provenienza e impronta (dal lotto 2)
├── log/             il log in csv per unità e i fogli di convalida; storico/ per
│                    il lotto 1 e l'unità 7 sotto Prompt A v1.7
│
├── scripts/         i generatori e gli strumenti di misura
├── tests/           i test degli script
├── .github/         l'automazione che li esegue a ogni modifica delle sorgenti
├── data/            registro xlsx del lotto 1 (fermo, fonte di log/A31/storico/),
│                    template vuoto, vocabolari e parametri (csv)
├── examples/        log di esempio con righe reali del pilota
├── Archive/         prima applicazione su A 31 (ago-set 2026)
├── CHANGELOG.md     storia delle versioni
└── LICENSE          licenza dei documenti e dello schema
```

Il repository distingue il **protocollo** dalla sua **prima applicazione**. Dentro `Archive/` stanno i dati prodotti su A 31 fra agosto e settembre 2026, 135 eventi di log, 368 occorrenze, 72 carte in TEI ai due livelli, conservati e citabili, ma non necessari a chi voglia riapplicare il metodo. Fuori da `Archive/` stanno metodo, norma, strumenti e vocabolari (l'insieme trasferibile a un altro testimone e a un altro ricercatore) **e** la **nuova applicazione**: lotto 1 sotto il protocollo v1.2, lotto 2 sotto la v1.3. Lotto 1 chiuso a **frontespizio-c. 5r**, lotto 2 a **c. 10r**: venti facciate ai due livelli.

> **Avvertenza sul livello B archiviato.** La trascrizione interpretativa `Archive/tei/A31_interpretativa.xml` è stata prodotta sotto un regime editoriale **superato**, anteriore alla [*Nota al testo*](docs/Nota_al_testo.md) 1.0, che non conosceva le classi N3 (*h* etimologica), N4 (nessi latinizzanti) e N5 (congiunzione `et`). È conservata come documento della prima applicazione e **non è conforme alla norma vigente**. La diplomatica `Archive/tei/A31_diplomatica.xml` non è interessata, perché il livello A non normalizza. Per la stessa ragione gli eventi di log archiviati non alimentano la misura della nuova applicazione: i contatori di densità ripartono da zero.

## Sorgenti e file generati

Il testo del testimone esiste in **un posto solo**: `carte/<testimone>/`, un file per facciata, una riga per ogni riga del manoscritto. Da lì, insieme a `norma/` e `decisioni/`, si generano il TEI e la trascrizione in markdown.

```
carte/ + norma/ + decisioni/  ──►  scripts/genera.py            ──►  tei/A31_diplomatica.xml
                              ──►  scripts/genera_md.py         ──►  data/trascrizioni/A31_diplomatica.md
                              ──►  scripts/genera_edizione.py   ──►  tei/A31_interpretativa.xml
                              ──►  scripts/genera_md_B.py       ──►  data/trascrizioni/A31_interpretativa.md
```

L'automazione in `.github/workflows/` controlla prima le sorgenti con `scripts/valida_sorgenti.py`, poi esegue i generatori a ogni modifica, verifica che il TEI sia ben formato e **controlla che il testo spogliato del TEI e del markdown coincida parola per parola**: se divergono, l'esecuzione fallisce e dice a quale parola. Al livello B controlla anche le due letture del TEI interpretativo, e che l'edizione coincida con il testo B convalidato, `carte/A31/livello-B/B-validato-20-facciate.md`.

**I file generati non si modificano a mano**, perché la prima rigenerazione li riscrive. Per cambiare il testo si cambia la carta in `carte/`, o al livello B una decisione di lettura in `decisioni/`; per cambiare la prosa delle intestazioni si cambiano `norma/A31-teiHeader.xml`, `norma/A31-md-testa.md` e, per il livello B, `norma/A31-teiHeader-B.xml` e `norma/A31-md-testa-B.md`.

## La norma editoriale

Il regime del livello B è fissato in [`docs/Nota_al_testo.md`](docs/Nota_al_testo.md): criterio-limite, nove classi di normalizzazione con il loro ordine di applicazione, forme che si conservano, casi riservati all'editore. I prompt ne sono la forma eseguibile; in caso di divergenza prevale la norma. Il fondamento comparativo dei criteri, rispetto ad altre edizioni digitali ad accesso aperto, è in [`docs/Ricognizione_normalizzazioni.md`](docs/Ricognizione_normalizzazioni.md).

Dal lotto 2 i prompt hanno un **terzo input**, [`profili/BCP-2-Qq-A-31.md`](profili/BCP-2-Qq-A-31.md): le abitudini di questa mano, con le loro attestazioni e i loro luoghi. Il profilo **allarga ciò che si accetta, non restringe ciò che si legge**, contiene soltanto lotti chiusi e sta fermo per tutta la durata del lotto: un profilo che crescesse con le unità che deve misurare proverebbe se stesso.

## Parametri dichiarati (a priori)

θ = 5 interventi / 1000 parole · N = 10 facciate consecutive · K = 3 ripetizioni (loop anti-RNG) · modelli: Gemini + Claude · protocollo **v1.3**.

Unità di lavorazione: l'immagine, cioè la coppia di facciate affacciate. Unità di misura: la facciata. Il **lotto** è di cinque unità digitali, cioè dieci facciate, cioè una finestra N. Dettagli in [`docs/PARAMETRI.md`](docs/PARAMETRI.md).

## Che cosa è stato misurato

**Lotto 1 chiuso il 2026-12-05**, frontespizio-c. 5r, dieci facciate ai due livelli.

| | parole | interventi su punti distinti | **D** | classi sopra θ |
|---|---|---|---|---|
| livello A | 969 | 68 | **70,2** | `maiuscola_minuscola_errata` 25,8 · `confusione_grafica` 12,4 · `accentazione_errata` 9,3 · `grafia_errata` 8,3 |
| livello B | 949 | 22 | **23,2** | `punteggiatura_errata` 7,4 |

**Verdetto di M4: nessuna classe stabilizzata, a nessuno dei due livelli.** È un intervento editoriale ogni 22 parole al livello A e ogni 63 al livello B.

Il risultato di metodo del lotto 1 è che **la variabile decisiva non è K**, il numero di ripetizioni, **ma l'indipendenza dei bias fra le fonti**: due passate dello stesso modello che coincidono valgono come una sola osservazione, e la collazione non può trovare gli errori su cui tutte le fonti sbagliano nella stessa direzione.

**Lotto 2 chiuso il 2026-12-21**, cc. 5v-10r, dieci facciate ai due livelli, come **lotto di ricalibrazione**: lo scioglimento fra parentesi tonde, presente in tutte e quattro le passate cieche del livello A su due modelli, è un intervento sistematico nuovo, e il confronto con il lotto 1 si fa per classe, escluso lo scioglimento. Il lotto è eseguito sotto Prompt A v1.9 e Prompt B v2.5, cambiati a lotto aperto e dichiarati come tali.

| | parole | fonti | **D** | per fonte |
|---|---|---|---|---|
| livello A | 1056 | Claude ×2, Gemini ×2, primaria | **147,7** | Gemini 76,7 · Claude 64,4 · primaria 38,8 |
| livello B, passate cieche | 1010 | Claude ×2, Gemini ×2 | **69,3** | Claude 61,4 · Gemini 8,9 |

**Verdetto di M4: al livello A tutte le classi sono ricorrenti; al livello B è ricorrente la sola `punteggiatura_errata`**, per le virgole di struttura che Claude aggiunge, e le altre classi sono stabilizzate per entrambi i modelli. I due D del livello A non si confrontano con il 70,2 del lotto 1, perché il lotto 2 somma tre fonti dove il lotto 1 ne aveva due; il confronto che regge è per modello. L'ipotesi dichiarata prima del lotto, che il profilo del testimone abbassi D nelle classi che copre, è confermata soltanto per le maiuscole di Claude, da 21,7 a 5,7. Accanto a D il lotto misura CER e WER: Gemini legge meglio di Claude per caratteri e per parole (CER 1,08% contro 1,16%) e lascia più lavoro all'editore. Il dettaglio, con le decisioni dell'editore sulla misura, è in [`docs/PARAMETRI.md`](docs/PARAMETRI.md), *Stato operativo*.

## Dati

Il log della prima applicazione è in `Archive/`, con le sue viste CSV. **Il log corrente della nuova applicazione sta nei csv di `log/A31/`**, uno per unità digitale al livello A e uno per lotto al livello B, accanto ai fogli della convalida per eccezioni. In `data/`, `LOG_editoriale_AI.xlsx` è **fermo al lotto 1**, con l'unità 7 sotto Prompt A v1.7: è il registro compilato a mano fino al 2026-12-11 e la fonte da cui `scripts/log_da_xlsx.py` rigenera e verifica `log/A31/storico/`, e per questo non si aggiorna. Accanto stanno il **template vuoto**, i vocabolari e i parametri (csv); per i parametri correnti fanno fede `data/PARAMETRI.csv` e `docs/PARAMETRI.md`; l'edizione TEI è in `tei/`; in `data/trascrizioni/` stanno i testi di lettura e `A31_note-editoriali.md`, che raccoglie provenienza, esiti validati, regime applicato, registro delle decisioni interpretative e confronto fra i modelli, tutto ciò che non appartiene al testo.

Le immagini dei manoscritti non sono versionate (diritti della biblioteca; vedi `.gitignore`).

## Licenza / License

**Doppia licenza**: documenti, schema e paper sotto **CC-BY-4.0**; i prompt in `prompts/` sotto **MIT** (vedi `prompts/LICENSE`). Dettagli in `LICENSE`.
