# AI-assisted-transcription-protocol
## Protocollo di trascrizione interpretativa AI-assistita
### AI-assisted interpretive transcription protocol

[![protocollo: v1.2](https://img.shields.io/badge/protocollo-v1.2-1f4e79)](protocollo/Protocollo_v1.2.md) [![Nota al testo: v1.0](https://img.shields.io/badge/Nota%20al%20testo-v1.0-2e6da4)](docs/Nota_al_testo.md) [![Prompt A: v1.5](https://img.shields.io/badge/Prompt%20A-v1.5-5b9bd5)](prompts/prompt-A-diplomatica.md) [![Prompt B: v2.2](https://img.shields.io/badge/Prompt%20B-v2.2-5b9bd5)](prompts/prompt-B-interpretativa.md)

---

## Indice

- [IT - Che cos'è](#it---che-cosè)
- [EN - What it is](#en---what-it-is)
- [Struttura / Layout](#struttura--layout)
- [La norma editoriale](#la-norma-editoriale)
- [Parametri dichiarati (a priori)](#parametri-dichiarati-a-priori)
- [Dati](#dati)
- [Licenza / License](#licenza--license)

---

## IT - Che cos'è

Modello editoriale operativo per rendere **scalabile la trascrizione interpretativa** di manoscritti omogenei, mantenendo il controllo umano sulle decisioni normative. Un LLM opera come **acceleratore sotto supervisione**, non come decisore. Il protocollo distingue trascrizione **diplomatica (A)** e **interpretativa (B)**, registra ogni intervento in un **log** e ne astrae le **norme emergenti**.

Perimetro sperimentale: **BCP 2 Qq A 31** (Biblioteca Comunale di Palermo), caso di applicazione principale e sede della formalizzazione delle norme; **BCP 3 Qq B 49** come banco di trasferibilità, in fase successiva.

## EN - What it is

An operational editorial model to make **interpretive transcription scalable** for homogeneous manuscript corpora, keeping human authority over normative decisions. An LLM acts as a **supervised accelerator**, not a decision-maker. The protocol separates **diplomatic (A)** and **interpretive (B)** transcription, logs every human intervention, and abstracts the **emerging norms**.

## Struttura / Layout

```
.
├── protocollo/      documento del protocollo (v1.2)
├── prompts/         Prompt A v1.5 e Prompt B v2.2 (pronti-skill) — licenza MIT
├── docs/            norma editoriale (Nota al testo), suo fondamento comparativo,
│                    parametri dichiarati a priori
├── schema/          data dictionary del log (campi + vocabolari controllati)
├── tei/             edizione TEI della nuova applicazione: diplomatica (A) e
│                    interpretativa (B), frontespizio–c. 3r
├── data/            log della nuova applicazione (xlsx popolato) + template vuoto,
│                    vocabolari e parametri (csv); trascrizioni/ (testi di lettura
│                    e note editoriali, md)
├── examples/        log di esempio con righe reali del pilota
├── strumenti/       mani-inchiostri/: distinzione automatica di mani e inchiostri
│                    sulle riproduzioni (proposte da validare)
├── Archive/         prima applicazione su A 31 (ago–set 2026): log popolato,
│                    trascrizioni TEI, viste CSV, automazione, metadati di deposito
├── CHANGELOG.md     storia delle versioni
└── LICENSE          licenza dei documenti e dello schema
```

Il repository distingue il **protocollo** dalla sua **prima applicazione**. Dentro `Archive/` stanno i dati prodotti su A 31 fra agosto e settembre 2026 — 135 eventi di log, 368 occorrenze, 72 carte in TEI ai due livelli — conservati e citabili, ma non necessari a chi voglia riapplicare il metodo. Fuori da `Archive/` stanno metodo, norma, strumenti e vocabolari (l'insieme trasferibile a un altro testimone e a un altro ricercatore) **e** la **nuova applicazione** in corso sotto il protocollo v1.2: `tei/`, `data/LOG_editoriale_AI.xlsx`, `data/trascrizioni/` — frontespizio–c. 3r ai due livelli, pilota a K = 2.

> **Avvertenza sul livello B archiviato.** La trascrizione interpretativa `Archive/tei/A31_interpretativa.xml` è stata prodotta sotto un regime editoriale **superato**, anteriore alla [*Nota al testo*](docs/Nota_al_testo.md) 1.0, che non conosceva le classi N3 (*h* etimologica), N4 (nessi latinizzanti) e N5 (congiunzione `et`). È conservata come documento della prima applicazione e **non è conforme alla norma vigente**: va rifatta sotto il regime corrente. La diplomatica `Archive/tei/A31_diplomatica.xml` non è interessata, perché il livello A non normalizza. Per la stessa ragione gli eventi di log archiviati non alimentano la misura della nuova applicazione: i contatori di densità ripartono da zero. La **rifazione è avviata**: `tei/A31_interpretativa.xml` (frontespizio–c. 3r) è prodotta sotto la *Nota al testo* 1.0.

## La norma editoriale

Il regime del livello B è fissato in [`docs/Nota_al_testo.md`](docs/Nota_al_testo.md): criterio-limite, nove classi di normalizzazione con il loro ordine di applicazione, forme che si conservano, casi riservati all'editore. I prompt ne sono la forma eseguibile; in caso di divergenza prevale la norma. Il fondamento comparativo dei criteri, rispetto ad altre edizioni digitali ad accesso aperto, è in [`docs/Ricognizione_normalizzazioni.md`](docs/Ricognizione_normalizzazioni.md).

## Parametri dichiarati (a priori)

θ = 5 interventi / 1000 parole · N = 10 facciate consecutive · K = 3 ripetizioni (loop anti-RNG) · modelli: Gemini + Claude · protocollo **v1.2**.

Unità di lavorazione: l'immagine, cioè la coppia di facciate affacciate. Unità di misura: la facciata. Dettagli in [`docs/PARAMETRI.md`](docs/PARAMETRI.md).

## Dati

Il log della prima applicazione è in `Archive/`, con le sue viste CSV. In `data/` stanno ora il **log della nuova applicazione** (`LOG_editoriale_AI.xlsx`, popolato: livelli A e B del frontespizio–c. 3r) accanto al **template vuoto**, ai vocabolari e ai parametri (csv); l'edizione TEI è in `tei/`; in `data/trascrizioni/` stanno i testi di lettura ai due livelli e il file `A31_note-editoriali.md`, che raccoglie provenienza, esiti validati, regime applicato, registro delle decisioni interpretative e confronto fra i modelli — tutto ciò che non appartiene al testo. Le immagini dei manoscritti non sono versionate (diritti della biblioteca; vedi `.gitignore`).

## Licenza / License

**Doppia licenza**: documenti, schema e paper sotto **CC-BY-4.0**; i prompt in `prompts/` sotto **MIT** (vedi `prompts/LICENSE`). Dettagli in `LICENSE`.
