# Corso di AI per le Digital Humanities, da zero

Corso personale in otto moduli e un progetto finale per strutturare le conoscenze sull'intelligenza artificiale, costruito su questo repository: ogni lezione parte dai concetti e arriva al lavoro sul testimone **BCP 2 Qq A 31**, con esercizi su carte precise, sul log editoriale, sui prompt e sulla codifica TEI.

## Dove si legge

- **Corso web personale (privato):** <https://claude.ai/artifact/5T5gUQ2JAX8nUK5FBB5rFa>
  Lezioni, esercizi con soluzioni nascoste, avanzamento da spuntare, simulatore di un modello linguistico, calcolatore di CER e WER.
- **Dal disco:** apri [`index.html`](index.html) nel browser. È un file unico e funziona anche senza rete, tranne i font.
- **Su GitHub:** i moduli in [`moduli/`](moduli/) si leggono direttamente, con i link ai file del repository.

L'avanzamento spuntato nella pagina resta nel browser in cui lo segni: non passa fra dispositivi né fra la versione su claude.ai e quella aperta dal disco.

## Programma

| | modulo | durata | esercizi su A 31 |
|---|---|---|---|
| 1 | [Che cos'è l'intelligenza artificiale](moduli/01-che-cos-e-l-ai.md) | 2 settimane | classi N2, N5, N6, N8 come regole o come giudizio; filiera del frontespizio; vocabolario del log |
| 2 | [Come funziona un modello linguistico](moduli/02-come-funziona-un-llm.md) | 3 settimane | `et`/`e` nel simulatore; `fu`/`fù` a c. 4r; il token fantasma `me`; l'inversione del bias a cc. 4v-5r |
| 3 | [Scrivere istruzioni: i prompt](moduli/03-scrivere-istruzioni.md) | 2 settimane | regole R2-R9 e i loro errori d'origine; `perficione` fra *Nota* e Prompt B; i richiami di cc. 1v-5r |
| 4 | [Leggere le immagini: OCR, HTR, modelli multimodali](moduli/04-leggere-le-immagini.md) | 2 settimane | le varianti di *Riglione*; «1534» a c. 1r; la lacuna di c. 26r; HTR contro LLM su cc. 3v-4r |
| 5 | [Misurare: valutazione e controllo umano](moduli/05-misurare.md) | 2 settimane | CER a mano su c. 4r; densità e stabilizzazione; voto a maggioranza alle unità 5 e 6; verifica V2 |
| 6 | [Strutturare: AI, XML e TEI](moduli/06-strutturare-tei.md) | 2 settimane | censimento del TEI e dei nove richiami; albero genealogico Riggio-La Croce; NER su c. 2v |
| 7 | [Agenti, strumenti e riproducibilità](moduli/07-agenti-e-riproducibilita.md) | 2 settimane | versioni dei prompt non allineate; storia del Prompt B; cambio di modello fra unità 4 e 5 |
| 8 | [Limiti, etica e metodo](moduli/08-limiti-etica-metodo.md) | 1 settimana | spie linguistiche ai due livelli; dichiarazione d'uso dell'AI; i casi non delegabili |
| P | [Progetto finale: l'unità cc. 5v-6r](moduli/09-progetto-finale.md) | 2-3 settimane | l'unità 7 della nuova applicazione, dall'immagine al TEI |

Ogni modulo ha: domanda guida, obiettivi, lezione, concetti chiave, letture, esercizi con soluzione, autoverifica.

## Struttura

```
corso/
├── README.md            questa pagina
├── index.html           pagina web del corso, generata: non modificarla a mano
├── moduli/              il corso, un file Markdown per modulo (la fonte)
└── strumenti/
    ├── build.py         rigenera index.html dai moduli
    ├── cer.py           CER e WER da riga di comando, anche riga per riga
    ├── template.html    impaginazione della pagina web
    └── vendor/          marked.min.js (licenza MIT), per rendere il Markdown
```

## Come si aggiorna

1. Modifica i file in `moduli/`. Gli esercizi sono i titoli `### Esercizio …`: la pagina aggiunge da sé la casella «Fatto».
2. Rigenera la pagina dalla radice del repository:

```bash
python3 corso/strumenti/build.py
```

3. Per aggiornare il corso web su claude.ai, chiedi a Claude di ripubblicare `corso/index.html` sull'artifact indicato sopra.

## Lo strumento CER

```bash
python3 corso/strumenti/cer.py riferimento.txt passata.txt --barre
```

`--barre` ignora i segni di riga e di carta della diplomatica; `--righe` confronta riga per riga e stampa le righe divergenti; `--minuscole` ignora le maiuscole (sconsigliato al livello A, dove le maiuscole sono dati). Richiede solo Python 3.

## Avvertenze

- Le cifre, le carte e gli eventi citati negli esercizi vengono dai file del repository alla data di stesura (dicembre 2026). Se i dati cambiano, gli esercizi vanno riletti.
- Alcuni esercizi segnalano incoerenze reali del repository (esercizi 3.2 e 7.1). Correggerle fa parte del corso.
- Le righe «costruite per l'esercizio» sono dichiarate come tali nel testo e non sono passate reali dei modelli.
