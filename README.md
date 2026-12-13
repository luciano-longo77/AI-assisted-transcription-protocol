# AI-assisted-transcription-protocol
## Protocollo di trascrizione interpretativa AI-assistita
### AI-assisted interpretive transcription protocol

[![protocollo: v1.3](https://img.shields.io/badge/protocollo-v1.3-1f4e79)](protocollo/Protocollo_v1.3.md) [![Nota al testo: v1.0](https://img.shields.io/badge/Nota%20al%20testo-v1.0-2e6da4)](docs/Nota_al_testo.md) [![Prompt A: v1.8](https://img.shields.io/badge/Prompt%20A-v1.8-5b9bd5)](prompts/prompt-A-diplomatica.md) [![Prompt B: v2.4](https://img.shields.io/badge/Prompt%20B-v2.4-5b9bd5)](prompts/prompt-B-interpretativa.md)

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

Modello editoriale operativo per rendere **scalabile la trascrizione interpretativa** di manoscritti omogenei, mantenendo il controllo umano sulle decisioni normative. Un LLM opera come **acceleratore sotto supervisione**, non come decisore. Il protocollo distingue trascrizione **diplomatica (A)** e **interpretativa (B)**, registra ogni intervento in un **log** e ne astrae le **norme emergenti**.

Ciò che lo distingue da un'edizione digitale non è il testo, ma la **misura**: quanto intervento editoriale umano resta necessario, per classe di fenomeno, con il luogo di ciascun intervento. È la grandezza che i cataloghi di modelli non registrano, perché misurano l'errore della macchina e non il lavoro che resta all'uomo.

Perimetro sperimentale: **BCP 2 Qq A 31** (Biblioteca Comunale di Palermo), caso di applicazione principale e sede della formalizzazione delle norme; un corpus di testimoni esterni, eterogenei per mano e provenienza, come banco di trasferibilità.

## EN - What it is

An operational editorial model to make **interpretive transcription scalable** for homogeneous manuscript corpora, keeping human authority over normative decisions. An LLM acts as a **supervised accelerator**, not a decision-maker. The protocol separates **diplomatic (A)** and **interpretive (B)** transcription, logs every human intervention, and abstracts the **emerging norms**.

What sets it apart from a digital edition is not the text but the **measurement**: how much human editorial intervention is still required, by class of phenomenon, with the locus of each intervention.

## Come funziona

**L'edizione è la trascrizione interpretativa.** La diplomatica è un livello di servizio: non si pubblica, resta in archivio ed è la base su cui si verificano le trascrizioni. Si misura lo stesso, anzi si misura soprattutto lei, perché **da una diplomatica pulita esce un'interpretativa più liscia**: l'errore che non entra al livello A non va corretto al livello B.

Nei due schemi, **i riquadri azzurri a bordo pieno sono programmi che esistono**, quelli **tratteggiati sono da costruire**, gli esagoni arancioni sono i passi umani, e il riquadro viola è ciò che si pubblica. Niente è nascosto dietro una freccia: ogni verifica automatica porta il nome del file che la esegue.

Ogni schema compare due volte: come **immagine**, che si adatta alla pagina e si ingrandisce con un clic, e come **codice Mermaid** dentro una riga pieghevole, perché è quella la forma che si versiona e si corregge. Le immagini in `docs/img/` si rigenerano da quel codice.

### Oggi

![Schema del flusso di lavoro attuale](docs/img/schema-oggi.png)

<details>
<summary>Apri lo schema in Mermaid, per modificarlo</summary>

```mermaid
flowchart TD
    IMG([immagine della facciata]) --> FONTI

    FONTI["<b>cinque bozze del livello A</b><br/>Prompt A v1.8 · Claude ×2 e Gemini ×2 ciechi<br/>+ sessione primaria a contesto esteso"]
    FONTI --> COLL["<b>collazione</b> · apparato delle sole divergenze"]
    COLL --> EDA

    EDA{{"<b>EDITORE</b> · livello A · validazione sull'originale"}}
    EDA -->|il testo attestato| SORG
    EDA -->|gli interventi, a mano| LOG
    EDA ==>|la diplomatica validata| PB

    PB["<b>livello B</b> · Prompt B v2.4 · due fonti"] ==> EDB
    EDB{{"<b>EDITORE</b> · livello B · applicazione della Nota al testo"}}
    EDB -->|gli interventi, a mano| LOG
    EDB ==> EDIZ

    subgraph SERV ["livello di servizio"]
        SORG["<b>sorgenti</b> · carte · norma · decisioni"]
        SORG --> G1["scripts/genera.py · genera_md.py"]
        G1 --> DIPL["<b>diplomatica</b> · TEI e markdown<br/><i>archivio e base di verifica</i>"]
        DIPL -.-> V1["genera-edizione.yml<br/><i>riscontro parola per parola</i>"]
        V1 -.->|se divergono, fallisce| SORG
    end

    EDIZ[["<b>EDIZIONE</b> · trascrizione interpretativa<br/>tei/A31_interpretativa.xml<br/><i>è questa che si pubblica</i>"]]

    subgraph PROTO ["si misura"]
        LOG[("<b>log</b> · ogni intervento col suo luogo")]
        LOG --> MIS["<b>misura</b> · D per classe · θ · finestra N · M4<br/><i>a mano</i>"]
        MIS --> STR["<b>a chiusura di lotto</b><br/>norme emergenti · profilo del testimone"]
    end

    STR ==>|terzo input dei prompt| FONTI
    DIPL -.->|serve a verificare la trascrizione| EDIZ

    VIG["<b>controllo di integrità</b> · controlla_integrita.py<br/><i>su ogni commit</i>"]

    classDef umano fill:#fde8c7,stroke:#b5651d,stroke-width:3px
    classDef auto fill:#e8f0fe,stroke:#4a76c4
    classDef prog fill:#dce9fb,stroke:#2d5aa0,stroke-width:2px
    classDef dato fill:#eef3e2,stroke:#6b8e3e
    classDef ai fill:#fdf3e0,stroke:#d2a24c
    classDef ediz fill:#f3e8f7,stroke:#8e5aa8,stroke-width:4px
    class EDA,EDB umano
    class SORG,DIPL auto
    class G1,V1,VIG prog
    class LOG,MIS,STR dato
    class FONTI,COLL,PB ai
    class EDIZ ediz
```

</details>

**Due passi sono umani, e sono gli stessi a ogni facciata:** la validazione del livello A sull'originale e l'applicazione della *Nota al testo* al livello B.

Il testo attestato entra nelle sorgenti, da cui `genera.py` e `genera_md.py` producono la diplomatica; `genera-edizione.yml` verifica che il TEI sia ben formato e che il testo spogliato dei due file coincida parola per parola, e **fallisce indicando la parola** se divergono. Gli interventi entrano nel log, e oggi ci entrano **a mano**: è il punto più costoso del giro.

Fuori dal flusso, `controlla_integrita.py` gira su ogni commit e segnala un documento che perde gran parte del contenuto o un csv che cambia forma.

Dalla misura, a chiusura di lotto, escono le norme emergenti e il profilo del testimone, che diventano il terzo input dei prompt del lotto successivo. **È la freccia spessa**, ed è l'unica ragione per cui il metodo scala.

### Fase 2, prima del rilascio

![Schema del flusso di lavoro della fase 2](docs/img/schema-fase2.png)

<details>
<summary>Apri lo schema in Mermaid, per modificarlo</summary>

```mermaid
flowchart TD
    IMG([chi usa lo strumento]) --> WEB
    WEB["<b>interfaccia web</b><br/>si carica l'immagine, e il caricamento avvia il giro"]
    WEB --> MOD

    MOD["<b>modello addestrato</b> · una fonte sola, deterministica<br/><i>niente chiavi API, niente servizi</i>"]
    MOD --> GRD["<b>guardie</b> · scripts/guardie.py"]
    GRD --> BOZ["<b>bozza conservata</b> in bozze/<br/><i>dato grezzo dell'esperimento</i>"]
    BOZ --> EDA

    EDA{{"<b>EDITORE</b> · livello A · corregge la carta"}}
    EDA -->|il testo attestato| SORG
    EDA -.->|bozza contro testo validato| DIFF["<b>scripts/log_dal_diff.py</b>"]
    DIFF --> LOG

    SORG ==> NORM["<b>normalizzatore N1-N9</b> · scripts/normalizza.py<br/>regole in ordine fisso, deterministiche<br/><i>segnala i casi riservati, non li decide</i>"]
    NORM ==> EDB{{"<b>EDITORE</b> · livello B"}}
    EDB ==> EDIZ

    subgraph SERV ["livello di servizio"]
        SORG["<b>sorgenti</b> · carte · norma · decisioni"]
        SORG --> G1["scripts/genera.py · genera_md.py"]
        G1 --> DIPL["<b>diplomatica</b> · archivio e base di verifica"]
        DIPL -.-> V1["genera-edizione.yml<br/><i>riscontro parola per parola</i>"]
        V1 -.->|se divergono, fallisce| SORG
    end

    EDIZ[["<b>EDIZIONE</b> · TEI interpretativo<br/><b>con la diplomatica dentro</b>: choice · orig · reg<br/><i>ogni normalizzazione dichiarata e reversibile</i>"]]

    subgraph PROTO ["si misura · automatico"]
        LOG[("<b>log</b>")] --> MIS["<b>scripts/metriche.py</b> · D · θ · finestra N · M4"]
    end

    SORG --> GT["<b>scripts/ground_truth.py</b> · righe allineate all'immagine"]
    GT --> CHIUSURA
    MIS --> CHIUSURA["<b>a chiusura di lotto</b><br/>norme e profilo · guardie rifatte · modello riaddestrato"]
    CHIUSURA ==>|il lotto successivo costa meno| MOD

    EDIZ ==>|restituisce la trascrizione| WEB
    MIS ==>|e il log della misura| WEB
    EDIZ --> PUB["<b>rilascio</b> · quattro oggetti con DOI<br/>corpus · modello · protocollo · software"]

    VIG["<b>controllo di integrità</b> · controlla_integrita.py"]

    classDef umano fill:#fde8c7,stroke:#b5651d,stroke-width:3px
    classDef auto fill:#e8f0fe,stroke:#4a76c4
    classDef prog fill:#dce9fb,stroke:#2d5aa0,stroke-width:2px
    classDef daFare fill:#f4f7fc,stroke:#2d5aa0,stroke-width:2px,stroke-dasharray:7 4
    classDef dato fill:#eef3e2,stroke:#6b8e3e
    classDef ai fill:#fdf9f0,stroke:#d2a24c,stroke-width:2px,stroke-dasharray:7 4
    classDef ediz fill:#f3e8f7,stroke:#8e5aa8,stroke-width:4px
    class EDA,EDB umano
    class SORG,DIPL auto
    class G1,V1,VIG,GRD prog
    class NORM,DIFF,MIS,GT,WEB daFare
    class LOG,CHIUSURA dato
    class MOD,BOZ ai
    class EDIZ,PUB ediz
```

</details>


**L'edizione diventa un TEI solo, con la diplomatica dentro.** Ogni forma normalizzata porta accanto la forma vergata, in `choice` con `orig` e `reg`: chi legge vede il testo regolarizzato, chi verifica risale a ciò che sta sulla carta, e nessuna normalizzazione è irreversibile. È la ragione per cui il livello A, che non si pubblica, va comunque codificato bene: finisce dentro quello che si pubblica.

Cambiano quattro cose, e il passo umano non è fra queste.

**Il trascrittore diventa un modello addestrato** sulle trascrizioni già validate: una fonte sola invece di cinque, deterministica, senza chiavi API.

**La bozza si conserva** in `bozze/`. È il dato grezzo dell'esperimento, quello che permette a un terzo di rifare la misura invece di crederci sulla parola.

**Il log si ricava dal diff** fra la bozza conservata e il testo validato, e la misura diventa un programma.

**Anche il livello B esce dall'LLM.** Nella *Nota al testo* otto classi su nove sono sostituzioni con le loro liste d'eccezione, e i casi riservati all'editore sono marcatori riconoscibili (`// (c. ?)`, `[?]`, `[lettera incerta]`), non giudizi. Resta `N9`, la punteggiatura dove il segno decide il senso, che la norma riserva già all'editore. Il normalizzatore **non sostituisce l'editore**: sostituisce l'LLM fra la diplomatica validata e l'editore.

Al rilascio **l'LLM non c'è più da nessuna parte**: un modello di pesi, un motore di regole, due controlli automatici.

**L'interfaccia non è l'uscita, è la porta.** Chi usa lo strumento non clona niente: carica l'immagine, e **il caricamento stesso avvia il giro**. Alla fine è sempre l'interfaccia che restituisce, e restituisce due cose, la trascrizione **e il log della misura**. Non solo un testo: il testo e quanto fidarsene.

Nel disegno l'editore è chi sta usando lo strumento. Il passo umano non sparisce perché il manoscritto è di un altro: cambia solo chi lo compie.

## Struttura / Layout

```
.
├── protocollo/      documento del protocollo (v1.3)
├── prompts/         Prompt A v1.8 e Prompt B v2.4 (pronti-skill), licenza MIT
├── docs/            norma editoriale (Nota al testo), suo fondamento comparativo,
│                    parametri dichiarati a priori
├── profili/         profilo del testimone: abitudini della mano, terzo input dei prompt
├── schema/          data dictionary del log (campi + vocabolari controllati)
│
│   ── SORGENTI, si modificano a mano ──
├── carte/           il testo attestato, un file per facciata, una riga per riga
├── norma/           sistema abbreviativo, struttura, intestazioni dell'edizione
├── decisioni/       le decisioni editoriali, ancorate a carta e riga
│
│   ── GENERATI, non si modificano a mano ──
├── tei/             diplomatica (A), di servizio · interpretativa (B), l'edizione
├── data/trascrizioni/  testi di lettura ai due livelli e note editoriali
│
├── scripts/         i generatori
├── .github/         l'automazione che li esegue a ogni modifica delle sorgenti
├── data/            log (xlsx popolato) + template vuoto, vocabolari e parametri (csv)
├── examples/        log di esempio con righe reali del pilota
├── Archive/         prima applicazione su A 31 (ago-set 2026)
├── CHANGELOG.md     storia delle versioni
└── LICENSE          licenza dei documenti e dello schema
```

Il repository distingue il **protocollo** dalla sua **prima applicazione**. Dentro `Archive/` stanno i dati prodotti su A 31 fra agosto e settembre 2026, 135 eventi di log, 368 occorrenze, 72 carte in TEI ai due livelli, conservati e citabili, ma non necessari a chi voglia riapplicare il metodo. Fuori da `Archive/` stanno metodo, norma, strumenti e vocabolari (l'insieme trasferibile a un altro testimone e a un altro ricercatore) **e** la **nuova applicazione**: lotto 1 sotto il protocollo v1.2, lotto 2 sotto la v1.3. Lotto 1 chiuso a **frontespizio-c. 5r**, dieci facciate ai due livelli.

> **Avvertenza sul livello B archiviato.** La trascrizione interpretativa `Archive/tei/A31_interpretativa.xml` è stata prodotta sotto un regime editoriale **superato**, anteriore alla [*Nota al testo*](docs/Nota_al_testo.md) 1.0, che non conosceva le classi N3 (*h* etimologica), N4 (nessi latinizzanti) e N5 (congiunzione `et`). È conservata come documento della prima applicazione e **non è conforme alla norma vigente**. La diplomatica `Archive/tei/A31_diplomatica.xml` non è interessata, perché il livello A non normalizza. Per la stessa ragione gli eventi di log archiviati non alimentano la misura della nuova applicazione: i contatori di densità ripartono da zero.

## Sorgenti e file generati

Il testo del testimone esiste in **un posto solo**: `carte/<testimone>/`, un file per facciata, una riga per ogni riga del manoscritto. Da lì, insieme a `norma/` e `decisioni/`, si generano il TEI e la trascrizione in markdown.

```
carte/ + norma/ + decisioni/  ──►  scripts/genera.py     ──►  tei/A31_diplomatica.xml
                              ──►  scripts/genera_md.py  ──►  data/trascrizioni/A31_diplomatica.md
```

L'automazione in `.github/workflows/` esegue i generatori a ogni modifica delle sorgenti, verifica che il TEI sia ben formato e **controlla che il testo spogliato dei due file coincida parola per parola**: se divergono, l'esecuzione fallisce e dice a quale parola.

**I file generati non si modificano a mano**, perché la prima rigenerazione li riscrive. Per cambiare il testo si cambia la carta in `carte/`; per cambiare la prosa delle intestazioni si cambiano `norma/A31-teiHeader.xml` e `norma/A31-md-testa.md`.

## La norma editoriale

Il regime del livello B è fissato in [`docs/Nota_al_testo.md`](docs/Nota_al_testo.md): criterio-limite, nove classi di normalizzazione con il loro ordine di applicazione, forme che si conservano, casi riservati all'editore. I prompt ne sono la forma eseguibile; in caso di divergenza prevale la norma. Il fondamento comparativo dei criteri, rispetto ad altre edizioni digitali ad accesso aperto, è in [`docs/Ricognizione_normalizzazioni.md`](docs/Ricognizione_normalizzazioni.md).

Dal lotto 2 i prompt hanno un **terzo input**, [`profili/BCP-2-Qq-A-31.md`](profili/BCP-2-Qq-A-31.md): le abitudini di questa mano, con le loro attestazioni e i loro luoghi. Il profilo **allarga ciò che si accetta, non restringe ciò che si legge**, contiene soltanto lotti chiusi e sta fermo per tutta la durata del lotto: un profilo che crescesse con le unità che deve misurare proverebbe se stesso.

## Parametri dichiarati (a priori)

θ = 5 interventi / 1000 parole · N = 10 facciate consecutive · K = 3 ripetizioni (loop anti-RNG) · modelli: Gemini + Claude · protocollo **v1.2**.

Unità di lavorazione: l'immagine, cioè la coppia di facciate affacciate. Unità di misura: la facciata. Il **lotto** è di cinque unità digitali, cioè dieci facciate, cioè una finestra N. Dettagli in [`docs/PARAMETRI.md`](docs/PARAMETRI.md).

## Che cosa è stato misurato

**Lotto 1 chiuso il 2026-12-05**, frontespizio-c. 5r, dieci facciate ai due livelli.

| | parole | interventi su punti distinti | **D** | classi sopra θ |
|---|---|---|---|---|
| livello A | 969 | 68 | **70,2** | `maiuscola_minuscola_errata` 25,8 · `confusione_grafica` 12,4 · `accentazione_errata` 9,3 · `grafia_errata` 8,3 |
| livello B | 949 | 22 | **23,2** | `punteggiatura_errata` 7,4 |

**Verdetto di M4: nessuna classe stabilizzata, a nessuno dei due livelli.** È un intervento editoriale ogni 22 parole al livello A e ogni 63 al livello B.

Il risultato di metodo del lotto 1 è che **la variabile decisiva non è K**, il numero di ripetizioni, **ma l'indipendenza dei bias fra le fonti**: due passate dello stesso modello che coincidono valgono come una sola osservazione, e la collazione non può trovare gli errori su cui tutte le fonti sbagliano nella stessa direzione.

Il lotto 2 è aperto e verifica un'ipotesi dichiarata prima dell'esecuzione: che il profilo del testimone abbassi D nelle classi che copre.

## Dati

Il log della prima applicazione è in `Archive/`, con le sue viste CSV. In `data/` stanno il **log della nuova applicazione** (`LOG_editoriale_AI.xlsx`, popolato ai due livelli) accanto al **template vuoto**, ai vocabolari e ai parametri (csv); l'edizione TEI è in `tei/`; in `data/trascrizioni/` stanno i testi di lettura e `A31_note-editoriali.md`, che raccoglie provenienza, esiti validati, regime applicato, registro delle decisioni interpretative e confronto fra i modelli, tutto ciò che non appartiene al testo.

Le immagini dei manoscritti non sono versionate (diritti della biblioteca; vedi `.gitignore`).

## Licenza / License

**Doppia licenza**: documenti, schema e paper sotto **CC-BY-4.0**; i prompt in `prompts/` sotto **MIT** (vedi `prompts/LICENSE`). Dettagli in `LICENSE`.
