# 5. Misurare: valutazione e controllo umano

**Durata**: 2 settimane, circa 7 ore

> **Domanda guida.** Come sai se la macchina ha lavorato bene, quanto bene, e su quali basi puoi dire che una classe di problemi è «risolta»?

## Obiettivi

Alla fine del modulo sai:

- calcolare a mano e con uno strumento il **CER** e il **WER**;
- leggere la metrica del tuo protocollo, la **densità di intervento**, e il criterio di stabilizzazione;
- distinguere **stabilità** e **accuratezza**, e spiegare perché il voto a maggioranza può ratificare un errore;
- progettare un campionamento e una verifica inter-annotatore (garanzie V2, V3, V4).

## Lezione

### Ground truth

Ogni misura richiede un riferimento: la **ground truth**, la trascrizione fatta e controllata da una persona sull'originale. Nel tuo caso è la diplomatica validata. Due avvertenze. La ground truth può contenere errori anch'essa, quindi va prodotta con la stessa cura che chiedi alla macchina. E va prodotta *senza* guardare l'output del modello, altrimenti ne eredita gli errori.

### CER e WER

Il **CER** (*Character Error Rate*) conta il numero minimo di operazioni su singoli caratteri per trasformare l'output nella ground truth: **S**ostituzioni, **D**cancellazioni (*deletions*), **I**nserzioni. Poi divide per il numero **N** di caratteri della ground truth:

**CER = (S + D + I) / N**

È la *distanza di edit* (o di Levenshtein) normalizzata. Il **WER** fa lo stesso sulle parole. Un esempio dal tuo testo, c. 5r r. 1:

| | testo | operazioni | CER |
|---|---|---|---|
| ground truth | `Gesù, à fondare, Colleggio e Casa` | N = 33 | |
| output come quello di Claude | `Gesù, à fondare, Collegio e Casa` | 1 D (la seconda *g*) | 3,0% |
| output come quello di Gemini | `Gesù, à fondare Colleggio e Casa` | 1 D (la virgola) | 3,0% |

Le due righe sono ricostruite dalle note editoriali per esercizio: le note dicono che la virgola stava in Claude e la geminata in Gemini. Lo stesso CER nasconde due errori di natura diversa: uno di grafia, uno di punteggiatura. **Contare non basta: bisogna classificare.**

Prima di misurare bisogna decidere che cosa conta. Gli a capo `/` contano? Gli spazi doppi? Le maiuscole? Ogni scelta cambia il numero. Va dichiarata, come ogni parametro.

### La metrica del protocollo: densità di intervento

Il tuo protocollo non misura il CER ma la **densità di intervento** (metrica M2): interventi umani ogni mille parole. La soglia θ = 5 è fissata *a priori* in [PARAMETRI](../../docs/PARAMETRI.md), e una classe è **stabilizzata** quando la densità resta sotto θ per N = 10 facciate consecutive *senza intervento sistematico* (criterio M4). La seconda condizione conta quanto la prima: una soglia rispettata sommando casi diversi non equivale a un fenomeno risolto.

Misurare gli interventi invece dei caratteri ha un vantaggio: misura **il lavoro che resta all'editore**, che è ciò che il protocollo vuole ridurre. Ha anche un limite: dipende da ciò che l'editore vede. Per questo esistono le garanzie V2 e V3.

### Stabilità non è accuratezza

È la frase più importante del modulo, e i tuoi dati la dimostrano. A cc. 3v-4r, livello A, 36 righe:

| | righe divergenti fra le proprie due passate | scostamenti dall'esito validato |
|---|---|---|
| Claude | 16 | 13 e 11 |
| Gemini | 9 | 11 e 12 |

Gemini è quasi due volte più stabile, ma i due sono ugualmente accurati. E sul consenso:

- in **16 righe su 36** la lezione di maggioranza era sbagliata;
- in **3 righe** nessuna passata aveva ragione;
- in **5 righe** aveva ragione una passata sola, ogni volta una diversa.

Un testo costruito a maggioranza sarebbe stato sbagliato in almeno otto punti. Per questo il protocollo usa un **K pari** come scostamento dichiarato: con due passate non esiste maggioranza, e ogni divergenza torna all'editore.

### L'indipendenza delle fonti

All'unità 6 una terza fonte con un bias opposto ha cambiato il quadro: sulle 11 righe non unanimi la maggioranza di cinque passate sarebbe stata giusta in 8 e bloccata in 3, senza mai produrre una lezione falsa. La ragione non è il numero delle passate ma la **direzione dei bias**. Ripetere lo stesso modello non aggiunge informazione: Claude K1 e K2 sono un'osservazione ripetuta. Aggiungere una fonte che sbaglia in un'altra direzione ne aggiunge molta. È un principio generale della statistica: ciò che conta è l'indipendenza degli errori, non la quantità delle misure.

### Le garanzie che proteggono la misura

- **V2, affidabilità inter-annotatore.** Un campione è rivisto in cieco da un secondo lettore e si misura l'accordo. La misura classica è il **kappa di Cohen**: κ = (accordo osservato − accordo atteso per caso) / (1 − accordo atteso per caso). Valori sopra 0,8 indicano in genere un accordo molto buono.
- **V3, vigilanza calante.** Un tratto dichiarato stabilizzato si ri-valida a freddo, perché l'editore che vede errori sempre più rari tende a vederne meno di quanti ce ne siano.
- **V4, baseline.** Un sotto-campione si trascrive senza AI, per misurare il guadagno reale in tempo e in errori.

## Concetti chiave

`ground truth` · `distanza di edit` · `CER` · `WER` · `densità di intervento` · `soglia θ` · `stabilizzazione` · `stabilità e accuratezza` · `indipendenza degli errori` · `kappa di Cohen`

## Letture

- [Jurafsky e Martin, *Speech and Language Processing*](https://web.stanford.edu/~jurafsky/slp3/), capitolo 2, sezione sulla distanza di edit minima.
- Nel repository: [PARAMETRI](../../docs/PARAMETRI.md); [Protocollo](../../protocollo/Protocollo_v1.2.md), sezioni «Controllo del non-determinismo» e «Metrica»; [data dictionary](../../schema/data-dictionary.md); [note editoriali](../../data/trascrizioni/A31_note-editoriali.md), «Confronto dei modelli».
- Strumento: [`strumenti/cer.py`](../strumenti/cer.py) e il calcolatore nella pagina web del corso.

## Esercizi su A 31

### Esercizio 5.1 — CER a mano su c. 4r

**Materiale**: c. 4r rr. 9-11 della [diplomatica](../../data/trascrizioni/A31_diplomatica.md).

Ground truth: `nelli primi anni della sua infancia / diede segne della futura Santità / che Dio ci hauea di dare.`

Output da valutare (costruito per l'esercizio con errori tipici): `nelli primi anni della sua infantia / diede segno della futura Santità / che Dio ci hauea da dare.`

1. Calcola S, D, I e il CER, escludendo le barre `/` dal conto.
2. Classifica i tre errori con il vocabolario `TIPO_ERRORE`.
3. Verifica il risultato con il calcolatore della pagina web o con `cer.py`.

<details>
<summary>Soluzione</summary>

Tre sostituzioni di un carattere ciascuna: `c`→`t` in *infancia*, `e`→`o` in *segne*, `i`→`a` in *di*. Tolte le barre (ogni « / » vale uno spazio) la ground truth ha 94 caratteri: CER = 3 / 94 ≈ 3,2%. Lo strumento dà lo stesso risultato con l'opzione «ignora barre e a capo».

Classificazione: `infantia` e `segno` sono `normalizzazione_indebita` (regolarizzazione verso il previsto, l'una verso il latino, l'altra verso l'italiano); `da` per `di` è `confusione_grafica`, o normalizzazione se il modello «corregge» la preposizione. Tre errori di peso uguale nel CER, ma `segno` cancella un dato linguistico del testimone.
</details>

### Esercizio 5.2 — Quando una classe è stabilizzata?

**Materiale**: `Archive/data/csv/DENSITA.csv`; [PARAMETRI](../../docs/PARAMETRI.md).

1. Ricalcola D per la riga `u.1, A, Claude` (13 interventi, 162 parole).
2. Secondo il criterio M4, il livello B di Claude risulta stabilizzato nella prima applicazione? E quello di Gemini?
3. Perché la nota in fondo al file definisce `u.1` «statisticamente fragile»?
4. La misura della nuova applicazione riparte da zero. Perché è corretto, e che cosa si perde?

<details>
<summary>Soluzione</summary>

1. D = 13 / 162 × 1000 ≈ 80,2 interventi per mille parole.
2. Claude B: 19,1 su u.1, poi 1, 0, 1, 0 su blocchi di circa mille parole e molte facciate. Sotto θ per ben più di 10 facciate consecutive: stabilizzato, purché non ci sia un intervento sistematico. Gemini B resta fra 24 e 45 su tutti i blocchi: ricorrente.
3. Su 162 parole un solo intervento vale circa 6 punti di densità: basta un caso per superare la soglia. Un denominatore piccolo rende la misura instabile.
4. Perché il regime è cambiato (la *Nota al testo* 1.0 ha introdotto N3, N4, N5) e i vecchi interventi non sono più confrontabili. Si perde la serie storica e la possibilità di vedere un apprendimento di lungo periodo. Va dichiarato, come fa il README.
</details>

### Esercizio 5.3 — Simula il voto a maggioranza

**Materiale**: [note editoriali](../../data/trascrizioni/A31_note-editoriali.md), «Livello A, unità cc. 3v-4r» e «Livello A, unità cc. 4v-5r».

Costruisci una tabella con le righe problematiche citate nelle note (almeno `fu`, `segne`, `Santa Zia.`, `Riglione.`, `Secolo`, `mesa`, `Monas:` per l'unità 5; `Colleggio`, `Ignatio`, `essa compagnia`, `à fondare,` per l'unità 6). Per ogni riga scrivi che cosa avrebbe dato il voto a maggioranza, e confronta con l'esito validato. Poi scrivi un paragrafo di dieci righe che spieghi a un collega perché il protocollo non accetta lezioni per voto.

<details>
<summary>Che cosa deve emergere</summary>

All'unità 5, con due fonti che sbagliano nella stessa direzione, il voto ratifica gli errori (`fù`, `segno`). All'unità 6, con una terza fonte che sbaglia nel verso opposto, il voto o indovina o si blocca. Il paragrafo deve arrivare a due conclusioni: la variabile decisiva è l'indipendenza dei bias, non K; e anche quando il voto funziona, le righe in cui si blocca sono esattamente quelle che richiedono l'originale, quindi un pareggio non è un esito.
</details>

### Esercizio 5.4 — Progetta la verifica V2

**Materiale**: una carta della nuova applicazione non ancora rivista da altri; un collega o una collega con competenze paleografiche.

Progetta e, se puoi, esegui una verifica inter-annotatore:

1. scegli il campione (quante righe, quali carte, perché);
2. prepara le istruzioni per il secondo lettore, che non deve vedere né il tuo testo né l'output dei modelli;
3. decidi l'unità di confronto (carattere, parola, riga, «punto critico») e come calcoli l'accordo;
4. decidi in anticipo che cosa fai se l'accordo è basso.

<details>
<summary>Indicazioni</summary>

Un campione ragionevole per un pilota è di 30-60 righe, scelte in carte di difficoltà diversa (una «facile», una con richiami e abbreviazioni). Per il kappa conviene confrontare non i caratteri ma una lista di **punti critici** (ogni luogo in cui almeno uno dei due lettori ha una lezione diversa dall'output del modello), codificati «conservare / correggere / dubbio». Decidere prima che cosa fare con un accordo basso evita di aggiustare il metodo dopo aver visto il risultato: è lo stesso principio di θ fissata a priori.
</details>

## Autoverifica

<details><summary>Un CER del 2% significa che il testo è pronto per l'edizione?</summary>

No. Dipende da dove cadono gli errori. Un errore su una data, su un nome o su una forma linguistica significativa pesa più di cento spazi sbagliati. Per questo si classifica oltre a contare.
</details>

<details><summary>Perché θ va fissata prima di vedere i dati?</summary>

Perché altrimenti si sceglie la soglia che fa tornare il risultato desiderato. Fissarla prima rende la misura un esperimento e non una descrizione a posteriori.
</details>

<details><summary>Perché aggiungere una passata dello stesso modello aggiunge poca informazione?</summary>

Perché i suoi errori sono correlati con quelli delle passate precedenti: nascono dallo stesso prior. Una fonte con errori indipendenti, o di segno opposto, aggiunge molta più informazione.
</details>
