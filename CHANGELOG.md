# Changelog

## Indice

- [0.22.2-documenti · 2026-12-21](#0222-documenti---2026-12-21)
- [0.22.1-testate · 2026-12-21](#0221-testate---2026-12-21)
- [0.22.0-da-fare-del-lotto-2 · 2026-12-21](#0220-da-fare-del-lotto-2---2026-12-21)
- [0.21.0-chiusura-lotto-2 · 2026-12-21](#0210-chiusura-lotto-2---2026-12-21)
- [0.20.0-lotto-2-livello-B · 2026-12-14](#0200-lotto-2-livello-b---2026-12-14)
- [0.19.0-lotto-2-livello-A · 2026-12-14](#0190-lotto-2-livello-a---2026-12-14)
- [0.18.0-catena-senza-giunzioni · 2026-12-13](#0180-catena-senza-giunzioni---2026-12-13)
- [0.17.0-niente-scritto-a-mano · 2026-12-13](#0170-niente-scritto-a-mano---2026-12-13)
- [0.16.0-misura-prodotta · 2026-12-13](#0160-misura-prodotta---2026-12-13)
- [0.15.0-livello-B-generato · 2026-12-13](#0150-livello-b-generato---2026-12-13)
- [0.14.1-controllo-di-integrita · 2026-12-13](#0141-controllo-di-integrita---2026-12-13)
- [0.14.0-sorgente-unica · 2026-12-12](#0140-sorgente-unica---2026-12-12)
- [0.13.1-allineamento-a-10-facciate · 2026-12-11](#0131-allineamento-a-10-facciate---2026-12-11)
- [0.13.0-unita-7 · 2026-12-11](#0130-unita-7---2026-12-11)
- [0.12.0-misura-e-prompt · 2026-12-05](#0120-misura-e-prompt---2026-12-05)
- [0.11.1-unita-6-livello-B · 2026-12-05](#0111-unita-6-livello-b---2026-12-05)
- [0.11.0-unita-6 · 2026-12-04](#0110-unita-6---2026-12-04)
- [0.10.1-unita-5-livello-B · 2026-12-04](#0101-unita-5-livello-b---2026-12-04)
- [0.10.0-unita-5 · 2026-12-04](#0100-unita-5---2026-12-04)
- [0.9.1-correzioni-post-pilota · 2026-12-02](#091-correzioni-post-pilota---2026-12-02)
- [0.9.0-applicazione-A-B · 2026-11-17](#090-applicazione-a-b---2026-11-17)
- [0.8.2-preparazione-run · 2026-11-14](#082-preparazione-run---2026-11-14)
- [0.8.1-chiarimenti · 2026-11-14](#081-chiarimenti---2026-11-14)
- [0.8.0-protocollo-v1.2 · 2026-11-14](#080-protocollo-v12---2026-11-14)
- [0.7.0-riordino · 2026-11-01](#070-riordino---2026-11-01)
- [0.6.0-norma · 2026-09-28](#060-norma---2026-09-28)
- [0.5.0-automazione · 2026-09-27](#050-automazione---2026-09-27)
- [0.4.0-protocolloB · 2026-08-25](#040-protocollob---2026-08-25)
- [0.3.0-protocolloA · 2026-08-25](#030-protocolloa---2026-08-25)
- [0.2.0-rodaggio · 2026-08-25](#020-rodaggio---2026-08-25)
- [0.1.0-setup · 2026-08](#010-setup---2026-08)

---
## [0.22.2-documenti] - 2026-12-21
Svuota il «Da fare» di 0.22.1 e porta allo stato del repository i documenti rimasti indietro: lotto 2 chiuso, protocollo v1.3, Prompt A v1.9, Prompt B v2.6.

### Corretto
- **Il siglum `S.` delle cc. 5v-10r resta `S.` nella diplomatica (commit d8e0e7e).** È il «Da fare» di 0.22.1: `genera_md.py` scioglieva `S(an)` su tutte le carte, contro R1. Ora R1 porta come dato da quale carta vale, `vale_da: 005v`, e quali segni conserva, `sigla: ["S."]`. `genera_md.py` e `genera.py` lo leggono: dalla c. 5v il markdown scrive `S.` e il TEI diplomatico lo codifica `abbr` senza `expan`, mentre nel lotto 1 il siglum continua a sciogliersi. `valida_sorgenti.py` controlla che `vale_da` sia una carta dell'ordine, che `sigla` sia una lista di forme e che i due campi stiano insieme. I test nuovi coprono la carta prima e dopo `vale_da`, il regime assente e il repository.
- **R4, `decisioni/A31/regime.json`: un campo `revisione` datato 2026-12-21.** La motivazione di R4 diceva che i punti dopo `1555` e `1576` restano. Con la 0.21.0 la decisione è stata rivista sull'immagine, sul periodo intero: dopo `1555` resta il punto, dopo `1576` e dopo `42` va la virgola. La motivazione resta come fu scritta, e la revisione la affianca.
- **`norma/A31-teiHeader-B.xml`: `<normalization method="markup">` nell'`editorialDecl`,** con il rinvio alla *Nota al testo* e alle nove classi nel loro ordine di applicazione. TEI non ammette nello stesso `editorialDecl` paragrafi e parti, e le cinque dichiarazioni sono ora distribuite, senza cambiarne il testo, fra `normalization`, `hyphenation` (confine di carta e richiamo) e `interpretation` (decisioni di lettura). Il TEI interpretativo è rigenerato ed è valido contro `tei_all`.
- **`carte/A31/livello-B/B-validato-20-facciate.md`, riga 9:** il rinvio alle note editoriali puntava a un file inesistente nella stessa cartella; ora punta a `data/trascrizioni/A31_note-editoriali.md`.
- **`norma/A31-md-testa-B.md`: l'indice puntava a un'ancora inesistente.** Il titolo dell'interpretativa usa il trattino semplice, «frontespizio-c. 10r», e l'ancora è `#testo-frontespizio-c-10r`; il rinvio portava quella della diplomatica, che usa il trattino lungo. `A31_interpretativa.md` è rigenerato.
- **Il profilo del testimone** dava il livello B del lotto 1 sotto Prompt B v2.3: era v2.1 per il frontespizio e le cc. 1r-3r, v2.2 per le cc. 3v-5r.
- **`examples/log_esempio.csv`** era nel formato a 12 campi, senza `LUOGO` e `N_INTERVENTI`. Ora porta le stesse otto righe reali del pilota, prese da `log/A31/storico/LOG_ERRORI.csv`, con i 14 campi.

### Cambiato
- **`README.md`.**
  - Le etichette di versione e i parametri dichiarano Prompt A v1.9, Prompt B v2.6 e protocollo v1.3.
  - Il passo 2 del giro dava come esempio 172 luoghi delle cc. 6v-14r ridotti a 48 decisioni, «perché una lezione vale se è sostenuta da entrambi i modelli», contro il protocollo. Ora dà il criterio vero (la collazione tiene le sole divergenze, decide l'editore sull'originale, nessuna lezione entra per voto o per accordo fra i modelli) e i dati del lotto 2: 124 luoghi di divergenza al livello A; 245 eventi e 156 punti distinti nel log A; 118 eventi e 70 punti nel log B; 21 luoghi del testo B decisi sull'immagine.
  - Il passo 6 descrive il livello B generato da `normalizza.py`, e il passo 7 il log ricavato dal confronto e la convalida per eccezioni, dove diceva che il log si compila a mano.
  - La fase 2 dichiara che quattro dei suoi cambiamenti sono già in opera dal lotto 2.
  - La struttura aggiunge `skills/`, `ground-truth/`, `bozze/`, `log/` e `tests/`, e dice che le note editoriali si scrivono a mano.
  - Lo schema dei generatori aggiunge `genera_edizione.py` e `genera_md_B.py`.
  - *Che cosa è stato misurato* riporta il lotto 2.
  - *Dati* dichiara che `LOG_editoriale_AI.xlsx` è fermo al lotto 1 ed è la fonte di `log/A31/storico/`, e che il log corrente sta nei csv di `log/A31/`.
- **`docs/Nota_al_testo.md`, revisione redazionale, nessun criterio modificato.** Nella tabella iniziale lo spoglio su cui la Nota è costruita, frontespizio-c. 36r, circa 6.500 parole, è distinto dalla porzione edita, frontespizio-c. 10r. Lo «Stato del testo» passa dal 13 al 21 dicembre: il TEI interpretativo è generato dalle sorgenti, porta `choice` con le due letture e coincide con il testo convalidato. Il § 10 rinvia al log in csv.
- **`docs/Ricognizione_normalizzazioni.md`.** Il § 2 dava come soluzione di questa edizione i due file separati, e diceva che i livelli paralleli non avrebbero permesso il conteggio degli interventi. Dal dicembre 2026 l'edizione porta la forma vergata in `choice`, e gli interventi si contano sulle bozze conservate. L'appendice passa di conseguenza da `@method="silent"` a `markup`. Una riga datata dichiara la revisione.
- **`data/trascrizioni/A31_note-editoriali.md`.**
  - Le versioni e le fonti del lotto 2, con la decisione D2, e gli esiti della convalida per eccezioni.
  - La sezione nuova *Lotto 2: le decisioni dell'editore*:
    - lo scioglimento e il siglum (R1);
    - il richiamo (R2, R3);
    - la punteggiatura nella collazione (R4);
    - *ritirò*, *Iuenale*, *1555. Sotto*, *1576, essendo* e *42,*;
    - le 59 decisioni di lettura.
  - Il confronto fra i modelli sul lotto 2, con CER, WER e D.
  - Il registro delle decisioni di lettura diceva «sette» classi rigenerabili e «tre» no. Le rigenerabili sono sei, `N1`-`N6`, ora nominate, contro `N7`-`N9`, e si dichiarano le quattro decisioni di `N6` del lotto 2.
- **`schema/data-dictionary.md`.** Il documento dichiara dove stanno i dati, e precisa che le passate cieche del livello B del lotto 2 entrano nel log. Aggiunge la convalida per eccezioni con i suoi vocabolari, le versioni correnti del foglio PARAMETRI e `Primaria` fra i modelli.
- **`data/LISTE.csv`.** Le colonne passano da 5 a 7: `MODALITA`, con `verificato dall'editore` e `accettato in blocco`, e `NON_DELEGABILE`, con `sì` e `no`, che i fogli di convalida usano. In `MODELLO` entra `Primaria`, la sessione a contesto esteso, che i log del lotto 2 usano. `examples/log_esempio.csv` passa da 12 a 14 colonne: i due cambi di forma sono voluti.
- **`protocollo/README.md`:** una riga dice che gli esiti successivi al lotto 1 stanno in `docs/PARAMETRI.md`, *Stato operativo*, perché il testo di una versione del protocollo non si modifica.

---
## [0.22.1-testate] - 2026-12-21
Svuota il «Da fare» di 0.22.0: le testate dei prodotti dichiarano lo stato del repository, frontespizio-c. 10r, 20 facciate, protocollo v1.3, Prompt A v1.9 e Prompt B v2.6.

### Corretto
- **`norma/A31-teiHeader-B.xml`, la testata del TEI interpretativo.** Era ferma al lotto 1, con «frontespizio-c. 5r», «10 facciate» e «protocollo v1.2». Ora porta:
  - titolo, `summary` e `appInfo` sul protocollo v1.3 e sulle 20 facciate;
  - la provenienza del lotto 2 nel `respStmt`: Claude e Gemini, due passate cieche ciascuno sotto Prompt B v2.5;
  - un `respStmt` per la generazione del testo da `normalizza.py`, con il riscontro sul testo convalidato;
  - nell'`editorialDecl`, le decisioni di regime R1-R4, la versione corrente Prompt B v2.6, le oscillazioni del lotto 2 che non si uniformano e le 59 decisioni di lettura;
  - una voce di `revisionDesc` del 2026-12-21.
- **`norma/A31-teiHeader.xml`, la testata del TEI diplomatico.** Anche questa era a «frontespizio-c. 5r» e «protocollo v1.2». Ora porta titolo, data e `summary` sulle 20 facciate e sui due lotti, la provenienza del lotto 2 sotto Prompt A v1.9, la regola R1 per gli scioglimenti e i 19 richiami in cinque comportamenti. L'ultimo richiamo non classificato è `hauen=` e non più `Madre`. Il log del lotto 2 è indicato in `log/A31/`.
- **Le due intestazioni markdown**, `norma/A31-md-testa.md` e `norma/A31-md-testa-B.md`. La diplomatica passa a «frontespizio–c. 10r» nella prima riga, nell'indice e nell'intestazione del testo. Il suo paragrafo sul confine di carta diceva una sola norma «costante su tutte le carte», e il lotto 2 l'ha smentita: ora descrive i comportamenti del richiamo e rimanda al profilo. L'interpretativa dichiara le 20 facciate, R1-R4, le decisioni di lettura e la coincidenza con il testo convalidato.
- **`genera.py`: gli scioglimenti fra tonde delle carte del lotto 2 non erano codificati.** `P(ad)re`, `P(ad)ri`, `Pal(er)mo` e `Sig(no)re` passavano nel TEI diplomatico come testo, con le parentesi. Ora sono `expan` con `ex`, senza `abbr`, perché la forma vergata non è nelle carte. Il riscontro fra TEI e markdown continua a passare, e un test nuovo controlla che nel corpo non resti nessuna tonda.
- **Il profilo del testimone diceva che `perfettione` si conserva ai due livelli.** Non è vero: al livello B diventa *perfezione* per N4, mentre `perficione` resta. Il CHANGELOG 0.22.0 la elenca fra le oscillazioni conservate per lo stesso errore.

### Da fare
- **La diplomatica in markdown scioglie il siglum `S.` anche nelle cc. 5v-10r.** `genera_md.py` applica l'elenco delle abbreviazioni a tutte le carte e scrive `S(an)`, mentre per R1 il lotto 2 conserva `S.`. Il TEI non perde nulla, perché porta tutte e due le forme. L'intestazione dichiara il fatto. Va deciso se il markdown debba distinguere i due lotti.

---
## [0.22.0-da-fare-del-lotto-2] - 2026-12-21
Svuota il «Da fare» di 0.21.0. Da qui l'edizione interpretativa coincide con il testo B convalidato, frontespizio-c. 10r, parola per parola e segno per segno, e la generazione si ferma se non coincide.

### Aggiunto
- **Le quattro decisioni di regime, `decisioni/A31/regime.json`.** Ciascuna ha identificativo, data, decisione, motivazione, esempi e fonte:
  - R1, si scioglie la contrazione, non il siglum: `S.` resta;
  - R2, il segno `=` nel richiamo appartiene al richiamo e cade con esso;
  - R3, della parola vergata due volte sul confine di carta resta quella del corpo scritto, e il marcatore di carta la precede;
  - R4, nella collazione del livello B vale il criterio N9, e le virgole di struttura restano fuori.

  `valida_sorgenti.py` controlla che ogni decisione di regime abbia i campi richiesti e un identificativo non ripetuto.
- **59 decisioni di lettura in 17 carte**, ancorate alla riga e alla parola come `008r.json`: 33 di maiuscola (N8), 22 di punteggiatura (N9), 4 di accento (N6). Sono i luoghi in cui il testo convalidato decide ciò che la norma non decide da sola. Ogni decisione porta la classe e una nota che dice che cosa il motore renderebbe senza di lei. Alla prima stesura erano 67, con quella di c. 8r; ne sono state tolte 8, che il motore, con le altre al loro posto, rende già da sé. Un file di carta può portare una lista, e mescolare decisioni di lettura e note genetiche (`001r.json`, `frontespizio.json`).
- **Il riscontro fra l'edizione e il testo convalidato**, in due punti:
  - `valida_sorgenti.py`, il primo passo del workflow, fallisce a ogni differenza fra il motore e `B-validato-20-facciate.md`, e non più solo sugli errori ciechi: una differenza dichiarata, di punteggiatura o di maiuscola, è ora un errore, e la sua cura è una decisione di lettura;
  - un passo nuovo del workflow confronta l'interpretativa generata con il testo convalidato, spogliati allo stesso modo, e ferma la generazione su una parola o un segno di differenza.
- **Test.** Il riscontro ha i suoi test: un segno cambiato nel testo convalidato ferma il controllo, e così una decisione tolta. Altri test coprono le decisioni (in lista, sulla stessa riga, sulla parola spezzata, la lezione con l'uguale rifiutata), il regime, i confini di carta, la parola protetta, l'impronta del lessico e `accuratezza.py`. Il test di «ritirò», scritto per errore dopo `unittest.main()`, non girava: ora gira.

### Corretto
- **`normalizza.py --carta` perdeva un confine di carta su 19, non due**, come diceva 0.21.0. Le espressioni del lessico si applicano al testo intero, con il marcatore di confine dentro. A c. 1v-2r l'espressione `3° Vin cenzo,` si applicava attraverso il marcatore, e la resa `terzo Vincenzo,` lo cancellava, così che `--carta` e `--scrivi` attribuivano il testo alla carta sbagliata. Ora ogni pezzo dell'espressione tiene il suo numero di parole, e il confine resta dove sta. Il test nuovo fallisce sul codice vecchio: ci sono 19 pezzi per 20 carte, e `3° Vin cenzo,` resta tutto su una carta.
- **La parola decisa entra nel motore protetta.** Prima una decisione di lettura passava per le nove classi come ogni altra parola, e N8 poteva riportare la maiuscola che la decisione aveva tolto. Ora la lezione decisa è codificata fuori dall'alfabeto (`proteggi`), nessuna classe la tocca, e `libera` la restituisce; il suo segno governa la maiuscola della parola seguente. Una decisione si può ancorare anche alla prima parte di una parola spezzata, uguale compreso (`Vergi=` a c. 4v), e la continuazione cade; non attraversa un confine di carta.
- **`genera_edizione.py`: la lettura `orig` perdeva il segno** quando la lezione regolarizzata ne porta un altro: `Giesù:` deciso `Giesù.` dava `<orig>Giesù</orig>`, e il riscontro orig↔sorgente del workflow falliva. Ora il segno sta dentro le due letture.
- **`genera.py`: più note genetiche sulla stessa riga** si inseriscono da destra, senza spostarsi a vicenda.
- **`accuratezza.py` misurava solo la sessione primaria.** Le passate cieche scrivono `// (c. ?)`, perché la fonte non conosce la segnatura, e una di esse non ha emesso il primo marcatore. Ora le carte senza segnatura prendono, nell'ordine, quelle dichiarate nel `.json` della bozza.
- **`norma/A31-md-testa-B.md`: «frontespizio-c. 10r»** nell'indice e nell'intestazione del testo, al posto di «frontespizio-c. 5r».

### Cambiato
- **Prompt B v2.6.** La riga 182, § 2 6°, dà come risultato del livello B *Esaudilla Dio* `/ (c. 6v)` *benedetto*: N4 sulla x, N8 sull'aggettivo. La v2.5 stampava *Exaudilla Dio* `/ (c. 6v)` *Benedetto*, e le passate copiavano l'esempio invece di applicare la regola (0.20.0, Note). Il resto del prompt non cambia. La skill `trascrizione-interpretativa` è rigenerata con `genera_skill.py`; `docs/PARAMETRI.md` e la riga `Skill (correnti nel repo)` di `data/PARAMETRI.csv` dichiarano B v2.6, e che il lotto 2 è stato eseguito sotto v2.5.
- **Il congelamento del lessico, in `docs/PARAMETRI.md`, accanto al profilo.** La versione di `norma/A31-lessico.json` imparata sulle venti facciate vale per tutto il lotto 3, con la sua impronta sha256, e cambia solo alla chiusura del lotto. Dentro il lotto i luoghi nuovi diventano decisioni di lettura. Un test confronta l'impronta dichiarata con il file.
- **Il profilo del testimone, `profili/BCP-2-Qq-A-31.md`, sulle venti facciate.** I dati vengono solo dal repository: dalle carte di `carte/A31/`, dal testo convalidato e dal lessico. Il profilo dà:
  - gli accenti, tutti gravi, 158 su 1952 parole;
  - la maiuscola dopo il punto, 34 contro 17;
  - il sistema abbreviativo sotto R1;
  - i 19 richiami, con il caso nuovo di `do=` + `<richiamo: man=>` + `domandaro`;
  - le oscillazioni `Ferrero`/`Ferrera`, `Giou.`/`Giouanne`, `Laurea`/`Lauria`, `perficione`/`perfettione`, `Virginità`/`Verginità`, `Luigi`/`Luiggi`.

  `Giesù` resta solo nel frontespizio, 3 occorrenze contro 8 di `Gesù`. L'ultimo richiamo non classificato è ora `hauen=`.

### Misurato
- **CER e WER del lotto 2 al livello A, accanto a D**, in `docs/PARAMETRI.md`:
  - Gemini: CER 1,08%, WER 5,19%, D 76,7;
  - Claude: CER 1,16%, WER 5,98%, D 64,4;
  - primaria: CER 0,90%, WER 4,25%, D 38,8.

  Nessuna forma ammodernata in nessuna passata. Gemini legge meglio di Claude per caratteri e per parole, e costa di più all'editore.

### Da fare
- **Il `teiHeader` del livello B, `norma/A31-teiHeader-B.xml`, dichiara ancora «frontespizio-c. 5r», «10 facciate» e «protocollo v1.2»**. Ha anche la provenienza del solo lotto 1, e la porta nel titolo, nel `respStmt`, nel `summary` e nell'`editorialDecl` di `tei/A31_interpretativa.xml`. Va allineato al lotto 2, come la testata del markdown.

---
## [0.21.0-chiusura-lotto-2] - 2026-12-21
Il lotto 2, `cc. 5v-10r`, si chiude come lotto di ricalibrazione. Il dettaglio dei numeri è in `docs/PARAMETRI.md`, *Stato operativo*.

### Aggiunto
- **Il log del lotto in csv, letto dalla misura.** `log/A31/img012.csv`…`img016.csv` contengono le righe del livello A, 245 eventi da A-072 ad A-316, generate da `log_dal_diff.py` sul confronto fra bozze e carte. `log/A31/B-lotto-2.csv` contiene le righe del livello B, 118 eventi delle quattro passate cieche contro il testo B validato. Il log del lotto 1 e dell'unità 7 sotto v1.7, A-001…A-071 con le righe B del lotto 1, sta in `log/A31/storico/`, che `metriche.py` non legge.
- **La convalida per eccezioni, `scripts/convalida.py`.** Il comando `prepara` scrive un foglio precompilato e mette da verificare tre gruppi:
  - i casi dubbi;
  - i punti delle classi interpretative;
  - un campione casuale di 10 punti delle classi meccaniche, con il seme dichiarato.

  Gli altri punti sono «accettati in blocco», e la colonna `MODALITA` lo dichiara riga per riga. `applica` riporta nei csv la classe confermata e la modalità, e `verifica` controlla che csv e foglio coincidano. Al livello B il comando è lo stesso, con `--livello B`, e un punto in cui Claude e Gemini concordano contro il riferimento è un caso dubbio.
- **Le decisioni di lettura in `decisioni/<T>/`.** Una decisione con `riga`, `parola`, `forma` e `reg` vale per quel luogo solo, dove una voce del lessico varrebbe per ogni occorrenza. Ne tengono conto:
  - `normalizza.py`, che la applica prima di normalizzare;
  - `genera_edizione.py`, che porta nel TEI le due letture;
  - `valida_sorgenti.py`, che controlla che la parola ancorata sia quella attesa.

  Il riscontro della lettura `orig` resta sulla sorgente attestata. La prima decisione è `decisioni/A31/008r.json`, «ritirò» a c. 8r.
- **`metriche.py` misura le passate cieche del livello B**, per classe e per modello, contro il B validato e sulle sue parole. L'unità di una riga B si ricava dalla carta del `LUOGO`, così che la seconda condizione di M4, l'intervento sistematico, si valuti anche al livello B. Con `--esito` scrive il verdetto ai due livelli.

### Convalidato
- **Livello A:** 156 punti. 86 sono verificati dall'editore e 70 accettati in blocco. Le classi corrette sono 6, tutte ricondotte a `grafia_errata`. Il campione ha dato 1 correzione su 10. Nessun punto non delegabile.
- **Testo B di riferimento, `cc. 5v-10r`:** 21 luoghi decisi sull'immagine. Il file `B-validato-20-facciate.md` è ora validato fino a c. 10r.
- **Livello B:** 70 punti. 15 sono verificati e 55 accettati in blocco. Le classi corrette sono 3: «Iuvenale» in due punti diventa `normalizzazione_indebita`, «acciochè» diventa `accentazione_errata`. Il campione ha dato 0 correzioni su 10. Nessun punto non delegabile.

### Misurato
- **M4 sul lotto 2.**
  - Livello A: D = 147,7. Tutte le classi sono ricorrenti; per modello D vale 76,7 per Gemini, 64,4 per Claude e 38,8 per la primaria.
  - Livello B, passate cieche: D = 69,3. Ricorre soltanto `punteggiatura_errata` (55,4), per intervento sistematico di Claude; le altre classi sono stabilizzate.
  - Il testo B generato lascia all'editore 37 luoghi su 10 facciate.
- **Il criterio (a) di ricalibrazione è scattato anch'esso.** Per Gemini salgono tutte le classi principali. Per Claude salgono accenti e unioni e scendono le maiuscole, da 21,7 a 5,7: è l'unico punto in cui l'ipotesi sul profilo del testimone è confermata.

### Deciso
- **Unità 7 (D3).** Le righe A-055…A-071 sotto Prompt A v1.7 restano nello storico e fuori dalla misura; le `cc. 5v-6r` entrano una volta sola, con le passate sotto v1.9. Il doppio conteggio aperto in 0.20.0 è chiuso.
- **Lotto di ricalibrazione (D1) e prompt dichiarati (D2).** Il confronto con il lotto 1 si fa per classe, escluso lo scioglimento. Il lotto è eseguito sotto Prompt A v1.9 e B v2.5, cambiati a lotto aperto. **La frase che motivava D1 è corretta:** lo scioglimento fra tonde sta nelle quattro passate cieche del **livello A**, non del livello B, le cui passate non portano nessuna parentesi.
- **`scioglimento_abbreviazione_mancato` è ricorrente per decisione dell'editore.** M4 lo dava stabilizzato: D 3,8, quattro punti della primaria. La classe nasce con la regola del lotto 2 e ha una causa sola. Le righe A-251, A-260, A-312 e A-313 portano entrambi i verdetti nella nota.
- **Per Gemini si registra solo la famiglia, `gemini`**, in tutte le bozze del testimone.
- **«1576, essendo» e «42,»: la decisione di 0.20.0 è rivista.** In 0.20.0 i punti fermi dopo `1576` e `42` restavano punti fermi. Rivisto sul periodo intero, che prosegue a c. 10v con la principale «Venne à fondare», il punto è quello della cifra e il livello B lo rende con la virgola. `1555.` resta punto fermo, seguito da «Sotto», perché lì il periodo cambia soggetto.

### Da fare
1. **`normalizza.py` perde 2 dei 19 confini di carta**, e per questo `--carta` e `--scrivi` etichettano il testo con la carta sbagliata. L'edizione e le verifiche non ne sono toccate, perché lavorano sul testo intero. Si corregge come passo a parte, dopo la chiusura del lotto.
2. **Ancora aperti dal backlog di 0.20.0:**
   - il congelamento del lessico, da dichiarare accanto al profilo (punto 6);
   - le quattro decisioni generali da scrivere in `decisioni/A31/` (punto 7);
   - la riga 182 del Prompt B e la versione 2.6 (punto 8);
   - l'aggiornamento del profilo del testimone (punto 9);
   - CER, WER e conservazione con `accuratezza.py` (punto 11).

---
## [0.20.0-lotto-2-livello-B] - 2026-12-14
### Aggiunto
- **Livello B del lotto 2, quattro passate cieche e il testo validato.** Due passate per modello su chat indipendenti, Prompt B v2.5, profilo del lotto 1 fermo come terzo ingresso. Testo collazionato e validato in `carte/A31/livello-B/`, insieme alle quattro bozze e alla collazionata.
- **`norma/A31-lessico.json` reimparato sulle venti facciate.** Forme 19, nomi 22, minuscole 65, maiuscole 45, u vocalica 32, espressioni 8, piu la categoria nuova `forme_ambigue`. Misura contro il B validato: **1888 parole su 1953, 96,7%, 57 luoghi residui tutti dichiarati, zero errori ciechi**. I luoghi che la norma non decide da sola scendono da 306 a 164.

### Corretto
- **`scripts/normalizza.py`: una forma resa in piu modi non e una forma.** Il motore imparava `si > si` accentato, `se > se` accentato e `ne > ne` accentato come forme fisse e le applicava a tappeto, rovinando ventiquattro pronomi `si` e sei clitici del lotto 1 gia validato: trenta errori ciechi dove il lotto 1 da solo ne aveva zero. Sono parole funzionali ambigue, `si` pronome contro `si` avverbio, `se` congiunzione contro `se` pronome, `ne` clitico contro `ne` congiunzione. Ora `impara` registra ogni resa vista per ciascuna forma attestata, e la forma che il testo validato rende in piu modi esce da `forme`, entra in `forme_ambigue` e viene segnalata all'editore invece che decisa. E la stessa regola che il lessico applicava gia alle maiuscole con `ambigue`, estesa alle forme.
- **`scripts/normalizza.py`: `vv` e una geminata.** La regola «v vocalico > u» trattava la prima v di `avviso` accentato come vocalica, perche seguita da una consonante, che e l'altra v: `auuiso` usciva `auviso`. Ora la v seguita da v fa eccezione. Con le due correzioni gli errori ciechi passano da trenta a zero.

### Misurato
- **Al livello B il loop K misura quasi niente.** Due passate dello stesso modello sulle stesse dieci facciate divergono in **5 luoghi** per Gemini e **16** per Claude, contro i **37** e **40** del livello A su dodici facciate. Il livello B non legge un'immagine, legge un testo: l'instabilita del loop sta nel riconoscimento, non nella normalizzazione. `K = 2` al livello B e spesa quasi a vuoto, ed e un risultato che il pilota doveva produrre.
- **Fra i modelli la divergenza e quasi tutta punteggiatura.** Gli incroci fra le due passate di Gemini e le due di Claude danno da 51 a 59 luoghi, di cui da 43 a 49 di sola punteggiatura. Sulle nove classi di normalizzazione i due modelli sono d'accordo quasi dappertutto; divergono su N9, l'unica classe in cui il Prompt B non da una regola operativa ma un criterio.
- **Un errore condiviso da due modelli diversi, visto da una sola passata su quattro.** `Iuenale`, nome proprio attestato cosi in tutte e cinque le passate del livello A, diventa `Iuvenale` in tre passate di livello B su quattro, per emendamento verso il latino *Iuvenalis*. Solo la prima passata di Claude si ferma e lo segnala come non delegabile. Con un consenso a maggioranza sarebbe entrato nel testo tre a uno: e la dimostrazione piu pulita della ragione per cui `K` dispari e escluso.

### Deciso
- **La collazione del livello B si fa sul criterio della *Nota al testo*, non sul numero delle fonti.** N9 dice che la punteggiatura si ritocca «soltanto dove il segno e obsoleto o dove conservarlo comprometterebbe l'intelligibilita» e che si introducono le virgole «indispensabili»: i quarantanove luoghi in cui Claude aggiunge virgole di struttura restano fuori. I punti fermi del testimone dopo `1555` e `1576` restano punti fermi, perche N9 non autorizza a trasformarli in virgole, e l'editore li ha confermati sull'immagine insieme a `Iuenale`.

### Note
- **Un difetto del Prompt B documentato da una passata cieca.** La riga 182, § 2 6°, stampa il risultato del livello B come «*Exaudilla Dio* `/ (c. 6v)` *Benedetto*», con la x non normalizzata contro N4 e la maiuscola contro N8. E l'unico luogo in cui la classe della x non viene applicata dalle passate di Gemini, ed e la causa delle due divergenze interne fra le passate di Claude su `acciochè` e su `benedetto`: le passate copiano l'esempio invece di applicare la regola. La correzione e rinviata alla chiusura del lotto, perche i prompt non si cambiano a lotto aperto.

### Da fare
Il backlog per allineare il repository al trattamento del lotto 2. Non sono difetti del lotto: sono i posti in cui il repository non ha ancora una forma per quello che il lotto 2 ha prodotto.

1. **Il livello B non ha provenienza.** Le quattro passate cieche stanno in `carte/A31/livello-B/` come file nudi, senza il `.json` che le lega ai byte, al modello e alla data. `registra_bozza.py` le rifiuta perche controlla la notazione del Prompt A: gli serve un `--livello B` che accetti il marcatore `/ (c. Nr)` con una barra sola e l'assenza di `=/`. Finche non ce l'ha, il livello B del lotto 2 e meno verificabile del livello A.
2. **Niente controlla `carte/A31/livello-B/`.** `valida_sorgenti.py` ignora la sottocartella: nessuno si accorgerebbe se il B validato divergesse da quello su cui il lessico ha imparato. Il controllo dovrebbe verificare che copra tutte le carte di `ordine`, che non porti `NON DELEGABILE` non sciolti, e che il motore ci si confronti senza errori ciechi.
3. **Il B validato del lotto 1 non e nel repository.** Era `data/trascrizioni/A31_interpretativa.md` finche si scriveva a mano; da quando `genera_md_B.py` genera quel percorso, il file validato e stato sovrascritto dal file generato, ed esiste solo nella storia di git al commit `34f2869`. E da li che il lessico ha imparato: la sorgente di una cosa pubblicata non deve stare solo nella storia.
4. **`scripts/genera_md.py` e indietro di una versione.** Scrive `con gran/dissime` dove la sorgente ha `con gran=`, e affida alla sola spaziatura la distinzione fra `/` e `=/`, che e la convenzione che il Prompt A v1.9 ha abolito introducendo l'uguale. E la prima riga della tabella del § 0 del Prompt B, quella che decide se la parola si ricompone.
5. **Il campo `righe` di `registra_bozza.py` conta le righe fisiche del file.** In notazione Prompt A una carta sta su una riga sola, e il numero non significa niente: le righe di manoscritto sono 36. Dovrebbe contare le barre.
6. **Il congelamento del lessico non e dichiarato.** `PARAMETRI` dichiara che il profilo sta fermo per tutta la durata del lotto e contiene solo lotti chiusi. `norma/<T>-lessico.json` ha lo stesso ruolo per il livello B e lo stesso rischio, ma nessuna regola lo dice: va scritto accanto al paragrafo del profilo, con la stessa motivazione.
7. **Quattro decisioni da scrivere in `decisioni/A31/`**: lo scioglimento, contrazione si e siglum no; il segno `=` dissociato come richiamo di lettura; la parola vergata due volte sul confine di carta, dove resta quella del corpo scritto e il marcatore la precede; il criterio N9 applicato nella collazione.
8. **La riga 182 del Prompt B**, e la versione a 2.6, alla chiusura del lotto.
9. **Il profilo del testimone**, `profili/BCP-2-Qq-A-31.md`, si aggiorna alla chiusura del lotto e non prima: vanno dentro le oscillazioni rilevate, `Ferrera`/`Ferrero`, `Giouanne`/`Giou.`, `Lauria`, e le abitudini della mano confermate su venti facciate.
10. **Il log e ancora in `data/LOG_editoriale_AI.xlsx`.** `metriche.py` legge `log/*.csv`, e `log/` non esiste: il ponte fra i due manca, ed e a monte della misura.
11. **La misura del lotto**: `log_dal_diff.py` sul confronto bozze-carte, `D` per classe e per modello, `accuratezza.py` per CER, WER e conservazione, il verdetto `M4`, la compilazione di `ESITO`.
12. **Il doppio conteggio di `cc. 5v-6r`.** `PARAMETRI` dichiara l'unita 7 chiusa al livello A il 2026-12-11, con diciassette righe di log, A-055…A-071, sotto Prompt A v1.7. Oggi la stessa unita e stata ritrascritta sotto v1.9 con cinque passate nuove. Va dichiarato se le righe nuove sostituiscono quelle o si sommano: nel secondo caso la stessa facciata entra due volte nel denominatore.
13. **`carte/A31/livello-B/ciao.md`** e un file di prova, contiene `###`, e va tolto.
14. **Il criterio di ricalibrazione (b).** «Compare un intervento sistematico nuovo»: lo scioglimento fra parentesi lo e, in tutte e quattro le cieche e su due modelli. Va deciso se il criterio e scattato, perche in quel caso il lotto si chiude in anticipo e si corregge la norma invece di proseguire la misura.

---
## [0.19.0-lotto-2-livello-A] - 2026-12-14
### Aggiunto
- **Dieci facciate nuove, `cc. 5v-10r`, in `carte/A31/`.** Il lotto 2 chiude la finestra `N`: il testimone passa da dieci a venti facciate, da 178 a 366 righe, da 5680 a 11864 caratteri. `norma/A31-struttura.json` passa da dieci a venti carte, con `ordine`, `pb` e un blocco `p` per ciascuna.
- **Le 29 bozze del livello A in `bozze/A31/`, con la provenienza e l'impronta.** Cinque fonti per unita, `primaria-1`, `claude-1`, `claude-2`, `gemini-1`, `gemini-2`, sulle unita digitali da `img012` a `img017`. **E il primo lotto il cui dato grezzo sta nel repository**: il lotto 1 non ha bozze, ed e dichiarato fra i limiti. `registra_bozza.py --verifica` da `29 bozze, tutte corrispondono alla loro impronta`.

### Corretto
- **`scripts/valida_sorgenti.py`: l'uguale dentro il richiamo.** Il controllo cercava un uguale seguito da qualsiasi carattere per intercettare l'uguale rimasto in mezzo a una parola, e in `<richiamo: Bene=>` l'uguale e seguito dall'uncinata di chiusura. Nessun richiamo del lotto 1 finisce con l'uguale, perche quella mano li usa i due punti o il punto; le carte nuove sono le prime con un richiamo spezzato, e cinque su dieci venivano respinte. Ora sulla riga del richiamo si toglie l'uncinata prima di cercare.
- **`scripts/genera_edizione.py`: la parola spezzata sul confine di carta.** `007r` e l'unica carta del testimone la cui ultima riga finisce con l'uguale, `di uirtuosi costumi, do=`. Due lettori della sorgente la trattavano diversamente: `normalizza.py` teneva `do=`, `genera_edizione.py` toglieva il segno perche dentro la carta nessuna riga ricompone la parola. La verifica di reversibilita se ne accorgeva e fermava il workflow. Ora il segno resta attaccato, come nella sorgente.

### Misurato
- **`K` non era una proprieta del modello.** Due passate cieche dello stesso modello su dodici facciate divergono in **37 luoghi** per Claude e **40** per Gemini. All'unita 6 del lotto 1 le due passate di Claude erano uscite identiche carattere per carattere: quella coincidenza era un fatto di quell'unita, non del modello, e il dato che mancava a V7 ora c'e.
- **La sessione a contesto esteso e la meno accurata sulla lezione.** Su dieci facciate e cinque fonti, 124 luoghi di divergenza; in **34** la primaria sta sola contro le quattro cieche, e dodici di questi sono errori di lettura veri: `haueua` per `hauea` quattro volte, `et al=` per `e l'al=`, `gentil'huomin`, `hui` per `lui` due volte, `uidendo` per `uedendo`, `prouedere` per `proueder`, `1556` per `1576`. Il contesto che da vantaggio sulla norma non ne da sulla lettura.
- **Fra i modelli, diciassette luoghi di blocco.** Le due passate di Claude stanno da una parte e le due di Gemini dall'altra in diciassette luoghi, sei dei quali lezioni vere. Due passate dello stesso modello che coincidono valgono come una osservazione sola, perche l'errore del modello e riproducibile: il secondo modello non e ridondanza, e l'unica cosa che vede quei diciassette luoghi.
- **La data di c. 10r corretta per via interna.** La primaria leggeva `1556`, tutte e quattro le cieche `1576`. La c. 10v, che la primaria non aveva ancora letto, dice che Benedetta entro al Riglione a ventuno anni e vi stette altri ventuno, e la riga stessa la dice di quarantadue: con la professione del 1555 la data e 1576, e col 1556 ne avrebbe ventidue.

### Deciso
- **Lo scioglimento: si scioglie la contrazione, si conserva il siglum.** Tutte e quattro le passate cieche sciolgono fra parentesi tonde, su due modelli diversi, mentre le dieci facciate del lotto 1 non portano nessuna parentesi. Il lotto 2 adotta `P(ad)ri`, `P(ad)re`, `Pal(er)mo`, `Sig(no)re`, e conserva `S.`, anche dove le due forme stanno nella stessa riga. La regola e che la parola a cui mancano lettere interne si scioglie, e il segno convenzionale che sta per se si conserva. Il lotto 1 resta come e, e la differenza va dichiarata.
- **Il segno `=` dissociato dalle parole e un richiamo di lettura e non si trascrive**; unito alle parole e unione, come a c. 2v. I tratti doppi e gli uguali nel margine di c. 10r non entrano nel testo.

---
## [0.18.0-catena-senza-giunzioni] - 2026-12-13
### Aggiunto
- **`scripts/bozza_a_carta.py`: l'ultimo anello manuale della catena.** Converte la bozza collazionata, in notazione del Prompt A con la barra per il cambio di riga e l'uguale dove la parola prosegue, nei file di sorgente, una riga per ogni riga del manoscritto. La prova e il giro di ritorno: rese le carte validate `001v` e `002r` nella notazione della bozza e ridate allo script, i due file che escono sono **identici byte per byte** alle sorgenti. Aggiorna anche `norma/A31-struttura.json`, dove ogni carta nuova entra in `ordine`, prende la segnatura in `pb` e un blocco `p` in `blocchi` con il suo richiamo: senza, dieci carte a lotto vorrebbero trenta voci scritte a mano, e la carta dimenticata in `ordine` sparisce in silenzio dall'edizione. Divisioni e paragrafi restano all'editore, perche dicono dove comincia un capitolo e dove un paragrafo e dal testo non si deducono. Rifiuta la bozza senza marcatore di carta, l'uguale fuori da fine riga, il richiamo in mezzo al testo, e la carta che esiste gia: una sorgente validata non si riscrive per sbaglio.

### Deciso
- **La catena non ha piu giunzioni fatte a mano.** Dalla bozza collazionata alla sorgente, dalla sorgente ai cinque prodotti, dai prodotti ai quattro riscontri, dalle bozze registrate alla misura. Quindici script in `scripts/`, e le sole cose che si scrivono sono le sorgenti: il testo attestato in `carte/`, la norma in `norma/`, il giudizio in `decisioni/`.

---
## [0.17.0-niente-scritto-a-mano] - 2026-12-13
### Aggiunto
- **Il controllo a monte dei generatori.** `scripts/valida_sorgenti.py` legge carte, struttura, lessico, intestazioni e decisioni prima che i generatori ci lavorino sopra, e il workflow lo esegue per primo: se una sorgente e malformata il giro si ferma e i file generati restano quelli buoni. Controlla l'uguale solo a fine riga, il richiamo solo in ultima posizione e uno solo, nessuna barra o marcatore di bozza finiti nella sorgente, nessun carattere invisibile, che ogni carta sul disco compaia in `ordine` e viceversa, che nessun blocco cominci oltre le righe della carta, e che nessun tipo stia insieme fra le minuscole e fra le maiuscole del lessico. Provato su dieci guasti introdotti apposta: li riconosce tutti.
- **`scripts/ground_truth.py`: il ground truth testuale si esporta da se.** Una voce per riga di manoscritto, con il riferimento all'immagine calcolato dalla facciata, il tipo (testo o richiamo), e un manifesto con totali, licenza, alfabeto e **le convenzioni dichiarate**, compresa quella che il ground truth non copre la cartulazione perche non si trascrive. Sulle dieci facciate validate: 178 righe, 5 immagini, 5680 caratteri, 57 caratteri distinti, di cui undici visti due volte o meno. Il manifesto dichiara anche cio che manca e non va nascosto: la segmentazione delle righe sull'immagine, che e l'altra meta del ground truth.
- **`scripts/genera_md_B.py` e `norma/A31-md-testa-B.md`: l'ultimo file di testo smette di essere scritto a mano.** Il markdown interpretativo non si redige piu: si ricava dal TEI interpretativo prendendo la lettura `reg` dentro ogni `choice`. Le due serializzazioni del livello B non possono divergere, perche la seconda e una vista sulla prima, e il workflow lo verifica parola per parola come gia faceva per il livello A: 943 parole, coincidono. **Nel repository non resta nessun file di testo redatto a mano**: cinque prodotti generati e cinque riscontri a ogni commit.

### Corretto
- **Quarto incidente da caricamento: due intestazioni scambiate.** `norma/A31-md-testa-B.md` e stato caricato sopra `norma/A31-md-testa.md`, e il workflow ha rigenerato il markdown diplomatico con l'intestazione del livello interpretativo: la trascrizione diplomatica si intitolava «Trascrizione interpretativa» e dichiarava le nove classi di normalizzazione. Il corpo del testo non era toccato. Recuperata l'intestazione dalla cronologia, il file generato e tornato identico a prima.
- **Il controllo d'integrita non poteva vedere quell'errore**, e non e un suo difetto: il file aveva 29 righe prima e 29 dopo, e due intestazioni scambiate sono entrambe ben formate, della stessa lunghezza, e producono un file valido. Il livello dichiarato e l'unico segno che le separa. `valida_sorgenti.py` ora controlla che ciascuna delle quattro intestazioni dichiari in apertura il proprio livello, e rifiuta quella che dichiara l'altro: rifatto girare l'incidente, lo ferma prima che il workflow generi.

### Deciso
- **Il workflow genera e committa cinque prodotti**, non piu tre: i due TEI, i due markdown e `ground-truth/A31/`. Tutti si rifanno dalle sole sorgenti, e ognuno ha il suo riscontro. Resta vero per tutti il divieto di modificarli a mano, perche la prima rigenerazione ci scrive sopra.

---
## [0.16.0-misura-prodotta] - 2026-12-13
### Aggiunto
- **La misura smette di essere compilata e diventa prodotta.** Quattro pezzi che prima non c'erano: `bozze/` con il formato dichiarato, `scripts/registra_bozza.py`, `scripts/log_dal_diff.py` e `scripts/metriche.py`. Il log si ricava dal confronto fra la bozza registrata e la sorgente validata; all'editore restano i tre campi che nessun confronto può dedurre, la norma che emerge, l'esito nella finestra e l'aggregazione delle righe. Sul banco di prova, quattro bozze con errori noti: 20 eventi, 13 punti distinti, 13 interventi, e le tre fonti che normalizzano la stessa forma deduplicate a un intervento solo, come prescrive lo schema del log.
- **La bozza si conserva con la sua provenienza.** Ogni bozza porta fonte, modello nella forma esatta restituita dal servizio, versione del prompt e del protocollo, data e impronta `sha256`. L'impronta lega la dichiarazione a quei byte: una bozza modificata dopo la registrazione viene intercettata. Una bozza registrata non si sovrascrive, perché una riesecuzione è un'altra passata e il ripensamento è un dato.
- **`scripts/accuratezza.py`: `CER` e `WER` accanto a `D`.** Con due indicatori che la distanza di edizione non vede, perché al livello A ammodernare non è un errore di lettura ma una violazione della norma: quante forme intoccabili del testimone sopravvivono, e quante forme la fonte ha modernizzato di sua iniziativa. Il banco di prova mostra perché servono tutte e due le letture: una bozza con `CER` dell'1,11%, che a guardare solo quello sembra buona, perde l'11% delle forme intoccabili e ammoderna venti parole su mille, quattro volte le altre.
- **`scripts/metriche.py` applica M4** classe per classe con le due condizioni congiuntive, `D` sotto soglia **e** nessun intervento sistematico, e con `--serie` scrive una riga per unità: è la curva su cui si legge se le decisioni validate migliorino davvero le elaborazioni successive.

### Corretto
- **`scripts/metriche.py` leggeva come log tutti i csv della cartella** e andava in errore sul primo csv di forma diversa. Difetto emerso facendo girare la catena intera prima di consegnare il pezzo seguente, non dopo.
- **`scripts/accuratezza.py` confrontava le parole per posizione**, e una parola mancante faceva slittare tutte le altre producendo falsi ammodernamenti. È lo stesso errore già commesso sull'unità 7 e corretto allo stesso modo, con l'allineamento.
- **`scripts/log_dal_diff.py`**: il richiamo risultava diverso pur essendo identico, perché era un token solo da una parte e due dall'altra; e una parola mancante veniva classificata come unione invece che come omissione.

### Dichiarato
- **Il `D` del livello B non misura più la stessa grandezza.** Fino al lotto 1 contava gli interventi dell'editore sulla normalizzazione di un modello, 22 interventi e `D` 23,2. Dal lotto 2 il livello B è generato da un motore deterministico e ciò che si conta sono i **rinvii della norma all'editore**: 38 luoghi su 979 parole, con **zero errori ciechi**. I due numeri non si mettono in serie, e la serie del livello B riparte dal lotto 2. Il livello A non è toccato. In [`docs/PARAMETRI.md`](docs/PARAMETRI.md), sezione *Metrica*.
- **Il lotto 1 non ha bozze conservate**, perché la cartella non esisteva. La sua misura resta leggibile nel log ma non è rifacibile da un terzo, `FORMA_AI` è fedele ma non verificabile, e nessuna misura di accuratezza è ricostruibile per quelle dieci facciate. Resta l'unico lotto in questa condizione. Nel § 3 del protocollo, fra le garanzie, e fra le limitazioni dichiarate dei dati.
- **Come si compila il log dal lotto 2**, in [`schema/data-dictionary.md`](schema/data-dictionary.md): quali campi produce lo script, quali propone dichiarandolo, quali restano all'editore.

---
## [0.15.0-livello-B-generato] - 2026-12-13
### Aggiunto
- **Il livello B passa da file a funzione.** `scripts/normalizza.py` applica le nove classi `N1`-`N9` nell'ordine fissato dalla Nota; `scripts/genera_edizione.py` ne ricava il TEI interpretativo con `choice/orig/reg`. Banco di prova le dieci facciate validate a tutti e due i livelli: 895 parole su 943 coincidono con il testo validato a mano, e i 41 luoghi residui sono **tutti dichiarati dal motore** (24 maiuscole ambigue, 11 segni di punteggiatura, 6 periodi nuovi con la maiuscola che ne consegue). **Zero errori ciechi**: non c'è un luogo in cui il motore cambi una parola sbagliando senza segnalarlo.
- **La reversibilità diventa un controllo automatico.** Nel TEI interpretativo `orig` restituisce la sorgente attestata parola per parola (941) e `reg` il testo normalizzato (943): il livello diplomatico si ricostruisce dall'edizione senza tornare al manoscritto, che è la condizione dichiarata al § 5 della Nota e che finora nessun file manteneva. Il workflow la verifica a ogni commit e fallisce indicando la parola esatta.
- **`norma/A31-lessico.json`**, il lessico del testimone, ricavato dal confronto fra la sorgente e il livello B validato invece che compilato a mano: 13 abbreviazioni, 18 denominazioni individuate, 51 minuscole, 39 maiuscole, 20 forme a `u` vocalica, 6 tipi ambigui, 5 espressioni di unione e separazione. Solo **tre forme** non sono spiegate né da una classe né da una categoria del lessico. Le classi stanno nel programma perché valgono per la lingua e per l'epoca, il lessico sta in `norma/` perché la prova in cieco sull'unità 7 ha mostrato che non si trasferisce.
- **`norma/A31-teiHeader-B.xml`** e il campo **`paragrafi`** in `norma/A31-struttura.json`: i sette paragrafi dell'edizione cadono dentro le carte, mentre `blocchi` registrava solo i confini di carta, e quel dato mancava del tutto alle sorgenti.
- **`protocollo/README.md`**, che distingue ciò che il protocollo prescrive da ciò che registra e rinvia al punto esatto del documento.

### Corretto
- **La riga `N4` della Nota al testo su `perficione`.** La norma la elencava fra i nessi `ci` per `zi`, ma sostituire il nesso cambia anche la qualità della vocale e il criterio-limite del § 2 lo vieta. Era l'unica riga della norma che autorizzava un intervento vietato dal criterio, e infatti né il testo stampato né Prompt B l'avevano mai applicata.
- **Prompt A v1.9, regola R5.** Diceva che il segno di a capo non si trascrive e che «lo sostituisce la barra, che ne conserva l'informazione», senza dire come la conservasse: l'informazione stava nella spaziatura della barra, e un solo spazio di differenza cambiava la codifica. Ora sta in un carattere esplicito, `si chiama=/ua`, e gli spazi attorno alla barra non significano più niente. Copre anche il caso, prima scoperto, in cui il copista va a capo in mezzo a una parola senza segnare nulla.
- **Prompt B v2.5, due rinvii.** Dichiarava il diplomatico in ingresso come prodotto dal Prompt A v1.5, e istruiva il modello a firmare «Prompt B 2.3» mentre il prompt era il 2.4: il protocollo misura per versione, e una firma sbagliata sporca il log.
- **Il `div type="vita"` nel TEI interpretativo**, che aveva lo stesso difetto di nido corretto nel diplomatico l'11 dicembre: il file dichiarava due divisioni invece di tre.
- **Il confine di c. 2v.** Il testo validato a mano metteva il cambio di carta dopo «La Croce», ma la parola è vergata due volte, nel richiamo di c. 2r e nel corpo di c. 2v: per la Nota resta quella del corpo e il `pb` la precede. Il file generato la mette dove la norma vuole.
- **Il titolo del § 4 del protocollo**, che contava i manoscritti mentre la sezione ne elenca tre.

### Deciso
- **Prompt B cambia mestiere: da strumento di produzione corrente a innesco.** Su un testimone già avviato il livello B non si produce più con un modello. Ma il motore impara il lessico da un livello B già validato, che su un manoscritto nuovo non esiste: il primo lotto di ogni testimone nuovo resta compito del modello, l'editore lo valida, il motore ne impara il lessico e prende in mano il resto. Un errore di norma nel primo lotto entra nel lessico e si eredita su tutte le carte che seguono.
- **Le maiuscole ambigue non si indovinano.** Sei tipi del lotto 1 (`casa`, `la`, `san`, `santa`, `vergine`, `predicatori`) compaiono nel testimone sia maiuscoli sia minuscoli, e non per incoerenza: il criterio che li separa è l'individuazione del referente, non la grafia. Il motore li segnala a ogni occorrenza e la decisione va scritta in `decisioni/A31/`, perché il testo resti riproducibile.
- **`data/trascrizioni/A31_interpretativa.md` resta l'unico file di testo ancora scritto a mano**, ed è anche quello da cui il motore ha imparato il lessico. Da oggi dice una cosa diversa dal TEI generato nel punto di c. 2v.

---
## [0.14.1-controllo-di-integrita] - 2026-12-13
### Aggiunto
- **`scripts/controlla_integrita.py` e `.github/workflows/controllo-integrita.yml`**, in sola lettura, contro l'errore di caricamento ricorrente. Due controlli: un documento che perde più di un terzo delle righe in un commit solo, e un csv che cambia numero di colonne, perché un markdown letto come csv dà righe tutte da una colonna ed è formalmente valido. Provato sui tre incidenti già in cronologia, li riconosce tutti e tre; su venti commit recenti non produce falsi positivi. Una riduzione voluta si dichiara scrivendo `[riduzione voluta]` nel messaggio del commit.
- **`scripts/guardie.py`, `norma/guardie.json` e `scripts/estrai.py`** entrano in repository.

### Corretto
- **`docs/PARAMETRI.md`: terzo incidente da caricamento in otto giorni.** Una versione anteriore al 2 dicembre caricata sopra quella corrente, da 274 righe a 87. Persi di nuovo la definizione del numeratore di `D`, il verdetto di M4 sul lotto 1, il ruolo della terza fonte e le decisioni dell'11 e del 12 dicembre. Recuperato dal commit precedente. È l'incidente che ha motivato il controllo automatico.
- **Due link rotti** a `protocollo/Protocollo_v1.2.md`, in `README.md` e in `docs/Nota_al_testo.md`, rimasti dopo la rinominazione del protocollo in v1.3.
- **Le lineette lunghe e medie** tolte da README, protocollo, PARAMETRI, Nota al testo e CHANGELOG: dove facevano da virgola sono virgole, dove aprivano un elenco sono due punti, negli intervalli e nelle celle vuote di tabella sono trattini brevi. Nessun criterio editoriale è stato toccato.
- **L'indice del CHANGELOG, e le sue venti ancore.** La sostituzione automatica delle lineette aveva colpito anche i titoli delle versioni, dove un trattino separa il numero dalla data: tutte le ancore cambiavano e ogni voce dell'indice si rompeva. L'indice è ora **rigenerato dai titoli**, con le ancore calcolate invece che scritte a mano, e non può più divergere.

---
## [0.14.0-sorgente-unica] - 2026-12-12
### Aggiunto
- **La sorgente unica.** Il testo del testimone esiste ora in un posto solo: `carte/A31/`, un file per facciata, una riga per ogni riga del manoscritto, con `=` dove la parola è spezzata e le abbreviazioni nella forma vergata. Accanto, `norma/` porta il sistema abbreviativo (13 forme, ricavate dal TEI), la struttura dei blocchi e le intestazioni in prosa; `decisioni/A31/` le decisioni editoriali ancorate a carta, riga e parola.
- **`scripts/genera.py` e `scripts/genera_md.py`**, che da quelle sorgenti riscrivono il TEI diplomatico e la trascrizione in markdown. La prova che li ha validati: rigenerati dalle sorgenti, i due file risultano **identici byte per byte** a quelli già validati, salvo le sei righe della correzione strutturale. 169 righe di testo, 157 `lb`, 40 `break="no"`, 13 abbreviazioni, 2 note genetiche e 9 richiami si riproducono senza scarti.
- **`.github/workflows/genera-edizione.yml`**, che li esegue a ogni modifica delle sorgenti, verifica che il TEI sia ben formato e **controlla che il testo spogliato dei due file coincida parola per parola**, fallendo e indicando la parola in caso di divergenza. Al primo giro: «riscontro TEI <-> md: 941 parole, coincidono».
- **Le guardie**, ricavate dal log: 26 sostituzioni, 22 forme intoccabili, 15 monosillabi da verificare.

### Corretto
- **La gerarchia dei `div` nel TEI.** Il `div type="vita"` si apriva **dopo** la chiusura del `div type="capitolo"`, come suo fratello invece che come suo contenitore: la codifica diceva che il capitolo primo finiva a c. 1r e che da c. 1v correva un blocco senza titolo. Difetto invisibile alla lettura, trovato soltanto ricostruendo la gerarchia per rigenerarla. Corretta anche la collocazione incoerente del `pb`, fuori dal `div` per le prime due carte e dentro per le altre.
- **`README.md`** riscritto sullo stato reale: dichiarava ancora Prompt A v1.5 e B v2.2, e «frontespizio-c. 3r» in tre punti. Aggiunte la sezione sulle sorgenti e i file generati, e quella sulla misura, che prima non riportava un solo numero.

### Deciso
- **Protocollo v1.3.** Principi, metrica, garanzie e schema del log restano quelli della v1.2. Cambia il disegno sperimentale, ed è per questo che la versione si incrementa: il § 5 registra gli **esiti** delle ipotesi sul lotto 1, ne aggiunge una **quarta** dichiarata prima del lotto 2, il § 4 introduce il **corpus di prova esterno**, e il § 7 precisa la divisione dei compiti fra modello addestrato e LLM alla luce della misura.
- **Prompt A v1.8.** R5 vietava di trascrivere i segni materiali di a-capo, compreso `=`, mentre la regola 7 prescrive il richiamo nella forma vergata: le due regole si contraddicevano, e il prompt vinceva. È per questo che **nessuna delle quattro passate cieche aveva conservato `Bene=`**. Ora il segno si sostituisce con la barra a fine riga e si conserva dentro il richiamo. Aggiunta R6-bis: cartulazione, note di possesso, ex libris e timbri non si trascrivono. R3 rafforzata sui monosillabi.
- **Prompt B v2.4.** La tabella del § 0 descriveva un solo comportamento del richiamo su tre e prescriveva di ricomporre sempre. Aggiunto che il segno di troncamento del richiamo non va mai a testo: `Bene=` non chiede di ricomporre, chiede di cadere come ogni altro richiamo.
- **I file generati non si modificano a mano.** `tei/A31_diplomatica.xml` e `data/trascrizioni/A31_diplomatica.md` sono prodotti dalle sorgenti e riscritti a ogni rigenerazione.

### Nota
- **Il lessico delle guardie non trasferisce, le classi sì.** Costruite sul solo lotto 1 e provate alla cieca sull'unità 7, le 26 sostituzioni non hanno agito nemmeno una volta, perché l'unità 7 è testo nuovo con parole nuove. Una sola classe d'allerta, l'accento sul monosillabo, copre invece il **48% di tutti gli scostamenti** delle cinque fonti. La guardia utile non è un dizionario di errori: sono tre o quattro classi che obbligano a guardare l'immagine.
- **`Bene=` si risolve come anticipazione abbreviata di parola intera.** La c. 6v attacca con «Benedetto» e la c. 6r finiva con «Exaudilla Dio», parola intera: la parola non è spezzata al confine di carta, e il `=` fa dentro il richiamo il lavoro che `:` fa in `Rigl:` e `Monas:`.
- **Il ground truth per un modello addestrato si sta producendo come scarto.** Il TEI segna ogni riga del manoscritto e conserva la forma vergata delle abbreviazioni: le facciate validate sono già convertibili in righe allineate all'immagine, senza cambiare niente nel flusso di lavoro.

---
## [0.13.1-allineamento-a-10-facciate] - 2026-12-11
### Cambiato
- **Il tratto pubblicato segue il livello B.** I quattro file dell'edizione, `A31_diplomatica.md`, `A31_interpretativa.md` e i due TEI, si fermano tutti a **c. 5r**, 10 facciate, la finestra chiusa del lotto 1. Il livello A dell'unità 7, pubblicato fino a c. 6r poche ore prima, è stato riportato a c. 5r. Il testo non è in discussione: è validato. In discussione era l'edizione, che con i due livelli a tratti diversi obbliga chi la legge a ricostruire quale sia il tratto buono.
- **Il profilo del testimone è confinato alla finestra chiusa**, frontespizio-c. 5r, e le sue statistiche sono ricalcolate su quel tratto: **84 caratteri accentati su 941 parole, tutti gravi**, `ù` 33, `à` 27, `ò` 16, `ì` 7, `è` 1, su 33 forme distinte, nessun acuto. `fù` 15 contro un solo `fu`, `à` preposizione accentata 8 volte su 8.
- **La maiuscola dopo il punto fermo** entra nel profilo con il dato del lotto 1, più solido di quello che sostituisce: 21 passaggi di periodo, **13 con la maiuscola e 8 con la minuscola**, e la c. 2v porta l'una e l'altra forma, `Croce. entrò` contro `Croce. Vna`. L'oscillazione è attestata dentro la stessa facciata.

### Corretto
- **Il profilo del testimone conteneva letture di facciate non validate.** La sezione sul segno di a capo citava `c. 6v r. 5` e `c. 7v r. 9`, carte non trascritte: quelle letture venivano dalle passate cieche del lotto 2. Poiché il profilo è il terzo input dei prompt del lotto 2, il file avrebbe immesso nel prompt un testo che nessuno ha controllato, sulle carte stesse che il lotto deve misurare.
- **`Gio<ex>uanni</ex>` → `Giou<ex>anni</ex>`** a c. 1r del TEI. L'`abbr` dichiara `Giou.`, l'`expan` metteva la `u` fra le lettere integrate: la stessa lettera contata come vergata e come supplita. Difetto presente dal 16 novembre, trovato dal **confronto parola per parola** fra `.md` e TEI, il riscontro del mattino aveva paragonato solo i totali e non l'aveva visto. Nel profilo, di conseguenza, `Gio:` → `Gio(uan)` e `Giou.` → `Giou(anni)` diventano due voci distinte invece di una «secondo il contesto».
- **`data/PARAMETRI.csv` sovrascritto** con il testo di `docs/PARAMETRI.md` e **ripristinato** dal commit `bec09c4`. Terzo incidente da caricamento in sette giorni, dopo il log del 5 dicembre e PARAMETRI di stamattina.

### Deciso
- **Il livello A può correre avanti nel lavoro, non nell'edizione.** Si trascrive, si valida, si misura e si registra unità per unità; il testo entra nei file pubblicati quando il livello B ha raggiunto la stessa facciata. **L'unità di pubblicazione è il lotto, non l'unità digitale.**
- **Una voce entra nel profilo solo da un lotto chiuso**, mai dal lotto in corso e mai da una facciata non validata. È la condizione perché l'ipotesi dichiarata su quello strumento, «il profilo abbassa D nelle classi che copre», sia falsificabile: un profilo che cresca con le unità del lotto che deve misurare prova se stesso.

### Nota
- **La misura dell'unità 7 resta acquisita.** Le 17 righe di log `A-055`-`A-071`, l'apparato e i tre rilievi di metodo restano dove sono, nel log e in `A31_note-editoriali.md`: è il testo a essere rinviato, non il dato. Il segno di a capo `=` esce dal profilo e dall'`editorialDecl` del TEI, dove era attestato soltanto su cc. 5v-6r, e resta nelle note e nel log.
- **Dove sta il testo tolto.** Diplomatica a c. 6r nel commit `d00c1cd`, TEI in `b295117`, profilo a 12 facciate in `af9fde6`. Rientra alla chiusura del lotto 2.
- **`data/PARAMETRI.csv` è fermo al 2 dicembre** e dichiara `Prompt A v1.5`, `claude-opus-4-8` e quattro unità, mentre `docs/PARAMETRI.md` è a v1.7, Opus 5 e sette unità. Le due dichiarazioni dello stesso stato divergono da nove giorni, e quella leggibile a macchina è la più vecchia.

---
## [0.13.0-unita-7] - 2026-12-11
### Aggiunto
- **Unità 7, `cc. 5v-6r`, livello A.** 215 parole, cinque passate da tre fonti sotto **Prompt A v1.7**. `A31_diplomatica.md` estesa a c. 6r (1.195 parole, 11 marcatori di carta, 11 richiami); `tei/A31_diplomatica.xml` esteso con `pb` 5v e 6r, 17 e 18 righe, richiami `disse` e `Bene=` senza `@place`; note editoriali, profilo del testimone e PARAMETRI aggiornati. Log: **17 righe, `A-055`-`A-071`**, 60 interventi, più 3 righe COPERTURA e 3 norme emergenti.
- **`break="no"` su `lb` in tutto il TEI**, 46 righe spezzate su 190. L'attributo viene da `att.breaking` (valori `yes | no | maybe`, raccomandato) e dichiara se il cambio di riga valga come confine di parola: senza, `le<lb/>donne` e `Bene<lb/>detta` erano indistinguibili e il testo corrente non era ricostruibile senza interpretare. Ricavato dalla spaziatura della barra in `A31_diplomatica.md` e **verificato per riscontro**: i due file spogliati danno le stesse 1.148 parole.
- **`Il segno di a capo`**, sezione nuova del profilo del testimone: la mano segna con `=` la parola spezzata a fine riga, otto occorrenze accertate nell'unità 7, e il segno resta vergato dentro il richiamo perché lì non c'è cambio di riga che lo assorba.
- **L'inventario degli accenti**, nel profilo: sulle 12 facciate attestate **107 caratteri accentati, tutti gravi**, `à` 36, `ù` 41, `ò` 20, `ì` 8, `è` 2, su 41 forme distinte, e **nessun acuto in nessun luogo**. Si usa in negativo: una lezione che richieda un acuto è, fino a prova contraria, sbagliata. Nella stessa sezione: `à` preposizione accentata 13 volte su 13, `più` 2 su 2, e `dà`/`da` che oscilla dentro la stessa facciata.

### Corretto
- **`dell' Immaculata` → `dell'Immaculata`** nel frontespizio della diplomatica. Refuso presente dal 16 novembre, trovato dal **confronto automatico fra `.md` e TEI**: due serializzazioni dello stesso testo mantenute a mano divergevano, e nessuno se n'era accorto in tre settimane.
- **Nell'`editorialDecl` del TEI**, la frase che dichiarava il segno di a capo «sostituito da `lb` e non codificato» mentre `break="no"` lo codifica. La dichiarazione contraddiceva la marcatura.
- **I numeri dell'unità 7 dati in prima battuta erano sbagliati.** Le otto annotazioni `(trascrizione: =)` del riscontro editoriale documentano il segno della mano, non correggono una passata, ed erano state contate come errori. Gli scostamenti corretti dal testo validato sono: primaria 5, Gemini K2 14, Gemini K1 17, Claude K2 23, Claude K1 26. Cambia anche il resto: le righe in cui **nessuna fonte** aveva ragione sono quattro, non sette, e i luoghi in cui tutte e cinque sbagliavano sono due, non tre.
- **`docs/PARAMETRI.md`: recuperata una versione anteriore al 2 dicembre**, caricata per errore sopra quella corrente (87 righe contro 173). Aveva perso la definizione del numeratore di `D`, senza la quale **M4 non è applicabile**, e con essa il verdetto di M4 sul lotto 1, il ruolo della terza fonte e il paragrafo *Un caso da tenere d'occhio*. È il secondo incidente dello stesso tipo dopo quello del log del 5 dicembre, e ha la stessa causa: un file vecchio rimasto nella cartella dei download.

### Deciso
- **Il segno `=` nel richiamo non è un cambio di regime.** Due ragioni indipendenti. Di norma: dall'unità 3 vale che *il richiamo si trascrive nella forma vergata, due punti compresi*, `Rigl:` e `Monas:` portano già un segno, e `Bene=` è quella norma applicata a un segno che non si era ancora presentato. Di oggetto: il richiamo è nota di servizio del copista, cade al livello B e non entra nel testo di lettura, mentre i contatori misurano il testo. Conseguenze: **Prompt A v1.8**, non v2.0; **contatori non azzerati**; la finestra del lotto 2 prosegue dalle 2 facciate già percorse. Resta valida la regola generale: un segno nuovo introdotto **nel corpo del testo** sarebbe un'altra cosa.
- **Il livello B dell'unità 7 è rinviato** alla chiusura del tratto, da eseguire in una sola passata per fonte su tutte le unità arretrate invece che unità per unità.
- **Dal lotto 2 la validazione si conduce sulla matrice di collazione, non annotando una passata.** Il testo validato dell'unità 7 è stato prodotto annotando la passata primaria: i suoi 5 scostamenti misurano anche l'ancoraggio, e il numero non è comparabile con quelli delle passate cieche.

### Nota
- **Due richiami si chiudono, uno si apre.** `Madre` e `disse` si risolvono come anticipazione piena di parola intera, accanto a `Gesù`: la parola è vergata due volte e al livello A si conservano entrambe le occorrenze. `Bene=` resta non classificato finché la c. 6v non è validata.
- **La stabilità non è una proprietà del modello.** Divergenza interna fra le due passate cieche: unità 6 Claude 0 e Gemini 3, unità 7 Claude 8 e Gemini 13. Terza unità di fila in cui la graduatoria cambia, e precisazione necessaria all'affermazione del lotto 1 sulle passate coincidenti: vale per le passate che coincidono, non per il loop in generale.
- **Due luoghi che la collazione non può trovare.** A c. 5v tutte e cinque le passate hanno letto `si` per `sì` e `fù` per `Fù`, senza che nessuna segnalasse un dubbio. Dove le fonti sbagliano nella stessa direzione il metodo non produce alcun segnale. **È un limite strutturale, non un difetto di esecuzione:** nessun valore di K lo elimina, perché il consenso è ciò che il metodo misura. È una ragione indipendente per cui la validazione dell'editore non è delegabile.
- **`D` per unità non è ancora comparabile fra unità.** Sull'unità 7 esce 279,1 contro i 70,2 del lotto 1, ma il lotto 1 ha due fonti sulle unità 1-5 e l'unità 7 ne ha tre; e soprattutto il campo `LUOGO` porta grappoli di luoghi diversi per modello, che la deduplicazione non può fondere: il numeratore conta gli errori dei modelli, non gli interventi dell'editore. Rimedio: luogo come `carta.riga` e script di misura. Fino ad allora `D` confronta classi dentro la stessa unità, non unità fra loro.
- **`accentazione_errata` da sola fa il 42% degli interventi dell'unità**, per una ragione sistematica: una delle due passate Claude non ha trascritto nessun accento grave in tutta l'unità. È il criterio (b) di ricalibrazione, da verificare sull'unità seguente prima di decidere se chiudere il lotto in anticipo.
- **Cosa resta:** il **log dell'unità 7 da caricare** (su `origin/main` è fermo al 5 dicembre e l'unità non è chiusa senza di esso); **Prompt A v1.8**, che porta l'esempio del segno nel richiamo e la cartulazione fuori dal testo; il **livello B arretrato** dalle cc. 5v-6r in avanti; e le **48 decisioni del lotto 2**, già collazionate e ferme.

---
## [0.12.0-misura-e-prompt] - 2026-12-05
### Aggiunto
- **Due campi nel log: `LUOGO` e `N_INTERVENTI`**, in quinta e sesta posizione di `LOG_ERRORI`. `LUOGO` dà il luogo preciso dell'intervento, carta e riga al livello A, la sola carta al livello B, dove il testo di lettura non ha righe; `N_INTERVENTI` dice quanti interventi distinti una riga aggrega. Compilati su tutte e **75 le righe**: 63 luoghi per ricerca automatica della forma nella diplomatica validata, 12 per decisione editoriale dai contesti già registrati nel log. Validazioni ricostruite sulle colonne nuove, `LOG_editoriale_AI_template.xlsx` allineato e verificato vuoto.
- **`schema/data-dictionary.md`**: quattordici campi, distinzione fra `SEGMENTO` (quale unità) e `LUOGO` (dove, dentro l'unità), formato dei due campi nuovi, e una sezione **Limitazioni dichiarate dei dati**.
### Deciso
- **Il numeratore di D è l'intervento editoriale distinto, non l'evento registrato.** Il log registra un evento per modello: quando i due modelli sbagliano nello stesso punto ci sono due righe e un solo intervento. Si deduplica per `LUOGO` + `TIPO_ERRORE` + `CORREZIONE_UMANA` e si somma `N_INTERVENTI`. Senza questa definizione `D` era ambiguo e **M4 non era applicabile**: al livello A 54 eventi, 75 interventi, 68 su punti distinti; al livello B 21, 26, 22.
- **Prompt A v1.6.** Il *titulus* nominato nella regola 2 come abbreviazione da sciogliere fra tonde, non segno di a-capo (`A-027`, `A-039`); la regola 2 da applicare a **ogni** abbreviazione della pagina, non a intermittenza dentro la stessa riga (`A-048`); il richiamo trascritto nella forma vergata, due punti compresi, e non sciolto (`A-029`, `A-041`); **R6 rifusa** con i tre comportamenti del *custos* in tabella e l'avvertenza che nei casi di anticipazione la parola è scritta due volte e **tutte e due le occorrenze si conservano**; **R8** nuova, nessuna delle nove classi del livello B si applica al livello A; **R9** nuova, «la forma attesa non è la forma scritta».
- **Prompt B v2.3.** La prova del § 1 **vince sugli esempi delle classi**, e un esempio che la violi va segnalato nel registro come difetto del prompt; la riga `ci` per `zi` di N4 riesemplificata (`oracione` → *orazione*), con `perficione` come controesempio; il **confine di carta** riscritto con i tre casi e il paragrafo su quale occorrenza sia testo; **N8** risolve esplicitamente il nome comune dentro una denominazione (`padri Predicatori`, `colleggio e casa`, `Santa Caterina vergine e martire`); § 4 il marcatore di carta non si perde e non si sposta; § 6 verifica della gerarchia **prima** dell'arresto; **R10** riformulata; § 9 l'ultima frase del segmento può proseguire sulla carta seguente.
- Le norme lasciate aperte dalle voci `0.10.1`, `0.11.0` e `0.11.1` sono **chiuse**. Le loro formulazioni non sono state riscritte: registrano quel che fu deciso allora.
### Nota
- **Il verdetto di M4 sul pilota: nessuna classe stabilizzata, a nessuno dei due livelli.** Livello A, D totale **70,2** interventi per mille parole, con quattro classi sopra θ = 5: `maiuscola_minuscola_errata` **25,8**, `confusione_grafica` 12,4, `accentazione_errata` 9,3, `grafia_errata` 8,3. Livello B, D totale **23,2**, con `punteggiatura_errata` a **7,38** sopra soglia e la lacuna sui richiami che ricorre nelle unità 5 e 6 con la stessa causa e la stessa correzione, dunque **sistematica** per definizione.
- **M4 ha funzionato come doveva.** Al livello B tutte le altre classi stanno sotto θ: con la sola condizione sulla densità il livello sarebbe stato dichiarato stabilizzato con due difetti di norma aperti dentro. È la congiunzione delle due condizioni ad averlo impedito.
- **La correzione del numeratore ha cambiato il verdetto in due punti**, e vale come avvertimento sul metodo. Contando le righe, la classe peggiore del livello A sembrava `confusione_grafica`; contando gli interventi è `maiuscola_minuscola_errata`, che stava nascosta dentro due righe-cluster da sette e sei forme. E al livello B la punteggiatura passava per sotto soglia mentre è sopra, perché `B-018` da sola vale sei virgole restituite.
- **Un intervento editoriale ogni 22 parole al livello A, uno ogni 63 al livello B.** È la misura della distinzione del § 7 del protocollo, *che cosa è scritto* contro *come deve essere scritto*, e ha una conseguenza sull'architettura: **l'applicazione della norma è delegabile, la lettura dall'immagine no.** Nessun valore di K la salva: all'unità 6 Claude ha ripetuto identico in due chat indipendenti e ha sbagliato in sei righe su trentasei.
- **Un buco nei dati, dichiarato nel dizionario.** Le note editoriali dell'unità 5 riferiscono «circa dieci» differenze di sola punteggiatura corrette in validazione; nel log le righe di `punteggiatura_errata` al livello B sono due. La classe è esclusa dal giudizio di stabilizzazione e il suo D va letto come limite inferiore, finché la rimisurazione prescritta da **V3** non la ricostruisce.
- **Cosa resta:** la colonna `ESITO` da compilare, con la finestra chiusa e nessuna classe stabilizzata il verdetto è `ricorrente` per tutti gli eventi tranne i cinque già marcati `non_delegabile`; `docs/PARAMETRI.md` e il foglio PARAMETRI da allineare alle versioni nuove dei prompt e da spezzare per tratto alla riga `Modello Claude (versione)`; l'estensione del TEI a `cc. 3v-5r`; e **una finestra nuova di dieci facciate sotto Prompt A v1.6 e Prompt B v2.3**, che è la ri-validazione prescritta da V3 e la sola prova che le correzioni abbiano prodotto l'effetto.

## [0.11.1-unita-6-livello-B] - 2026-12-05
### Aggiunto
- **Unità 6, `cc. 4v-5r`, livello B.** Quattro passate sotto **Prompt B v2.2** dalla diplomatica validata, in conversazioni separate, 191 parole. Il testo di lettura in `data/trascrizioni/A31_interpretativa.md` arriva alla c. 5r, **945 parole** dal frontespizio. Due righe in `COPERTURA`. **Anche il livello B è a 10 facciate su 10: le due finestre N sono chiuse.**
- **Dieci eventi**, `B-012`-`B-021`, quattro per Claude e sei per Gemini. Uno, `B-015`, registra un comportamento corretto e non un errore: la passata che si è fermata sul conflitto interno alla norma.
- **Sei voci nuove nel registro delle decisioni interpretative** (`A31_note-editoriali.md`): i due richiami dell'unità, `Santa Caterina` con *vergine e martire* minuscoli, `padri Predicatori`, `colleggio e casa`, e la virgola di *santo Ignazio* come N9 introdotta.
- **La giunzione fra unità 5 e 6 chiude un punto rimasto aperto.** Il testo di lettura si era fermato a «Di anni dieci fu mesa di suo padre nel», perché il richiamo `Monas:` apriva il caso registrato come `B-008`/`B-010`. Il compimento arriva con c. 4v: «nel monasterio di Santa Caterina», con il richiamo caduto e la parola scritta una volta sola.
### Deciso
- **`perficione` si conserva, e la tabella N4 ha un difetto.** Il § 1 del Prompt B vieta l'emendamento che cambia la qualità di una vocale e «prevale su tutte le classi»; la riga `ci` per `zi` della tabella N4 prescrive `perficione` → *perfezione*, che cambia `i` in `e`. I due enunciati sono incompatibili e la gerarchia dice quale vince: la forma del testimone resta, come `segne` e `mesa`. L'esempio della tabella va sostituito nella **v2.3** con uno che non cambi vocale.
- **`padri Predicatori`**: nome comune minuscolo, specificazione individuante maiuscola, come *monasterio della Concezione*. Lo risolve il criterio di N8, «è la specificazione a individuare», non i suoi due elenchi.
- **`vergine e martire` minuscoli**: appellativi che qualificano la santa, non la denominazione dell'istituzione, che è individuata da `Santa Caterina`.
- **La virgola di `santo Ignazio, capo e fondatore` è accolta**, pur assente nel testimone: N9 la consente davanti all'apposizione. Introdotta da entrambe le passate Gemini contro entrambe le Claude.
- **Il marcatore di carta precede la parola che resta.** Quando il richiamo anticipa una parola che la carta seguente riscrive, la parola è scritta due volte e la norma deve dire quale delle due è testo: è quella del corpo scritto, sulla carta seguente. «essa Compagnia di **/ (c. 5r)** Gesù», non «essa Compagnia di Gesù, **/ (c. 5r)**». Lacuna del Prompt B v2.2, da chiudere nella v2.3.
### Nota
- **La variabilità del livello B si precisa.** All'unità 5 le tre divergenze cadevano tutte dove il prompt **tace**; all'unità 6 cadono tutte dove il prompt **si contraddice o è ambiguo**. Non è la stessa cosa: una norma silenziosa lascia il modello senza risposta, una norma contraddittoria gliene offre due entrambe legittime. Una lacuna si colma aggiungendo una regola, una contraddizione si chiude togliendo uno dei due enunciati, e la seconda è peggio, perché nasconde il difetto dietro un'apparenza di completezza.
- **L'arresto ha un costo, e dipende dalla norma non dalla cautela.** Le due passate Claude si sono fermate in due punti diversi: K1 su `perficione`, dove il § 1 e la tabella N4 del Prompt B si contraddicono davvero, e K2 su `Padri Predicatori`, dove il criterio di N8 decide. **Entrambi gli arresti erano autorizzati** dal § 6, punto 8, che copre il caso in cui applicare una regola richieda di violarne un'altra: il secondo è un conflitto apparente, perché i due elenchi di N8 sembravano contraddirsi mentre il criterio della classe lo risolveva. Il primo arresto ha fatto emergere un difetto, il secondo ha restituito all'editore un lavoro già fatto. **La garanzia V6 resta valida**: va reso visibile il criterio dove gli elenchi lo nascondono, e aggiunta la verifica della gerarchia prima dell'arresto, che è quello che fa il **Prompt B v2.3**.
- **La stessa attesa agisce ai due livelli.** Lo stesso modello ha ridotto la geminata di `Colleggio` due volte nella stessa unità: leggendo dall'immagine (`A-044`) e applicando la norma (`B-012`), con due prompt diversi e in sessioni separate. Non è un errore di lettura né un errore di norma: è la medesima regolarizzazione verso la forma standard, su due compiti distinti.
- **Nessuna graduatoria di stabilità regge.** Divergenza interna al livello B: Claude 2, Gemini 5. All'unità 5 era Claude 3 e Gemini 1; al livello A di questa stessa unità Claude 0 e Gemini 3. La stabilità non è una proprietà del modello e va misurata unità per unità, non attribuita una volta per tutte.
- **Per la quarta volta di fila l'esito non coincide con nessuna passata**, e per la prima volta nasce da sei fonti diverse per sei punti contesi: marcatore iniziale, virgole del testimone, `vergine e martire` e confine di carta da Claude; `padri Predicatori` e la virgola di `santo Ignazio` da Gemini; `colleggio e casa` da Claude K2 e Gemini K2; `perficione` dalla sola Claude K1. Scostamenti dal testo validato: ClaudeB1 3, ClaudeB2 3, GeminiB2 11, GeminiB1 16.
- **Cosa resta, ora che le due finestre sono chiuse:** il calcolo della densità **D** per `TIPO_ERRORE` e per modello sulle 10 facciate, con l'applicazione di **M4** e la compilazione della colonna `ESITO`; l'estensione del TEI a `cc. 3v-5r` in una volta sola, compresi i fenomeni materiali che la codifica interpretativa non ha (`fw type="catch"`, `subst`); le norme emergenti da assorbire in **Prompt A v1.6** e **Prompt B v2.3**; la riga `Modello Claude (versione)` del foglio PARAMETRI da spezzare per tratto. Solo allora si decidono K e ampiezza dei lotti per il tratto lungo.

## [0.11.0-unita-6] - 2026-12-04
### Aggiunto
- **Unità digitale 6, `cc. 4v-5r`, livello A.** **Cinque passate da tre fonti** sotto **Prompt A v1.5**: Claude cieco (K = 2), Gemini cieco (K = 2) e una **sessione primaria a contesto esteso**, validate sull'originale. Il testo entra in `data/trascrizioni/A31_diplomatica.md` con il suo apparato e arriva alla c. 5r. Tre righe in `COPERTURA`, 194 parole per due facciate. **Il livello A è a 10 facciate su 10: la finestra N si chiude.**
- **Tredici eventi nel log**, `A-042`-`A-054`: cinque per Claude cieco, sei per Gemini, due per la sessione primaria, ciascuno con l'indicazione della passata che ha sbagliato. Quattro portano `ESITO = non_delegabile`, i due punti sottodeterminati di c. 5r, per entrambi i modelli.
- **Terza condizione sperimentale.** Per la prima volta l'unità è stata letta anche da una sessione che aveva in contesto il protocollo, le norme emergenti e le cinque unità precedenti. Non è una variante di K: è una fonte diversa, ed è registrata come tale nella nota delle righe `A-053` e `A-054`.
### Deciso
- **Richiamo di parola intera: terzo comportamento del *custos*.** Il richiamo di c. 4v porta «Gesù», parola non spezzata, e c. 5r riprende con «Gesù,»: la parola risulta scritta due volte. È distinto dal richiamo di c. 1v (`<richiamo: cenzo>`, compimento del troncone «Vin») e da quello di c. 3v (`<richiamo: Rigl:>`, compimento abbreviato). Al livello A si conservano entrambe le occorrenze; al livello B il richiamo cade e la parola resta una sola volta, e il Prompt B v2.2 già si comporta così. **La regola R6 del Prompt A descrive solo il primo caso**: va rifusa nella v1.6 a finestra conclusa.
- **Letture fissate sull'originale:** `Ignatio` con *I*, non `Ygnatio` · `Colleggio` con geminata · `perficione` con ‑ci‑, né `perfetione` né `perfezione` · `fuor delli primi`, non `furo` · `le parenti` con articolo femminile · `à fondare, Colleggio` con la virgola fra verbo e oggetto, anomala e conservata · `la Beata Vergine` e `la uita` minuscoli dopo virgola · `un'altra` con l'elisione vergata · `essa compagnia` minuscolo accanto a `Compagnia di Gesù` maiuscolo nella stessa unità.
- **La sessione a contesto esteso si dichiara come fonte, non come arbitro.** Ha il minor numero di errori ed è la sola che abbia segnalato i due punti sottodeterminati, ma è anche la sola in errore in due righe, e le passate cieche l'hanno corretta. Non media fra le altre: concorre con loro.
### Nota
- **Claude ha ripetuto identico, carattere per carattere, in due chat indipendenti: 0 righe divergenti su 36**, contro 16 su 36 dell'unità 5; Gemini è scesa da 9 a 3. Il risultato non è rassicurante. Le due passate coincidenti di Claude concordano anche su tre dei suoi sei errori, `Collegio` per `Colleggio`, `un altra`, `La` maiuscolo dopo virgola. **La coincidenza fra passate non è indizio di correttezza: il ramo "deterministico" del loop è quello in cui l'errore stabile passa in silenzio.** A K = 2 il protocollo prevedeva i due rami, coincidenza o divergenza; l'unità 6 mostra che il primo non è il ramo sicuro.
- **Il bias si inverte con il contesto.** I due errori esclusivi della sessione primaria, `Ygnatio` per `Ignatio` e `Compagnia` per `compagnia`, hanno la stessa forma: **più irregolarità di quanta ce ne sia sulla pagina.** È lo specchio della regolarizzazione delle sessioni cieche (`Collegio`, `un altra`, `perfezione`). Il meccanismo è uno, l'attesa che prevale sull'immagine, e il contesto non lo elimina, ne cambia il verso: la sessione cieca si attende la lingua standard, quella informata l'idioletto del copista.
- **Correzione rispetto a `0.10.0`.** Sull'unità 5 la maggioranza semplice sbagliava in 16 righe su 36. **Sull'unità 6 non avrebbe prodotto nessuna lezione falsa**: su 11 righe non unanimi sarebbe stata giusta in 8 e in 3 non si sarebbe formata (2 contro 2). La differenza non è il numero delle passate: nell'unità 5 le due fonti regolarizzavano entrambe verso lo standard, i loro errori si allineavano e il voto li ratificava; nell'unità 6 la terza fonte sbaglia nel verso opposto e gli errori non si sommano più. **La variabile decisiva non è K, è l'indipendenza dei bias fra le fonti**, ripetere lo stesso modello non aggiunge osservazioni, aggiungere una fonte che sbaglia in un'altra direzione sì. Resta vero che il voto non ha prodotto questo testo: le tre righe in cui si è bloccato sono esattamente quelle che hanno richiesto l'originale, e un pareggio non è un esito.
- **Dichiarazione d'ambiente (V1): la finestra copre due versioni di Claude.** Unità 1-4 con `claude-opus-4-8` in sub-agenti, unità 5-6 con **Opus 5** in chat indipendenti. La distinzione è ora nella tabella di provenienza di `A31_note-editoriali.md`; la riga `Modello Claude (versione)` del foglio PARAMETRI va spezzata allo stesso modo alla chiusura della finestra.
- **Cosa resta per chiudere la finestra:** il livello B dell'unità 6; il calcolo della densità **D** per `TIPO_ERRORE` e per modello sulle 10 facciate, con l'applicazione di **M4** e la compilazione della colonna `ESITO`; l'estensione del TEI a `cc. 3v-5r` in una volta sola, compresi i fenomeni materiali che la codifica interpretativa non ha ancora (`fw type="catch"`, `subst`); le norme emergenti da assorbire in **Prompt A v1.6** e **Prompt B v2.3**. Solo allora si decidono K e ampiezza dei lotti per il tratto lungo, con i dati in mano.

## [0.10.1-unita-5-livello-B] - 2026-12-04
### Aggiunto
- **Unità 5, `cc. 3v-4r`, livello B.** Quattro passate sotto **Prompt B v2.2** dalla diplomatica validata, in conversazioni separate. Il testo di lettura in `data/trascrizioni/A31_interpretativa.md` arriva ora alla c. 4r, 760 parole dal frontespizio. Due righe in `COPERTURA`: 206 parole, contro le 209 del livello A. Anche il livello B è a **8 facciate su 10**.
- **Cinque eventi**, `B-007`-`B-011`. Nessuno è un errore di normalizzazione: le nove classi hanno retto in tutte e quattro le passate. Tre riguardano il trattamento dei richiami, uno è `duplicazione_testo`, Gemini ha scritto `Monas:` dentro il testo, dove in un'edizione verrebbe stampato, e l'ultimo è un confine di periodo (sotto).
### Deciso
- **Il richiamo cade sempre; si ricompone solo se la carta seguente riprende da un compimento.** `Vin` + `cenzo` → *Vincenzo* si ricompone; `Rigl:` → *Riglione*, dove la carta seguente porta la parola intera, non ha nulla da ricomporre e il richiamo si elimina e basta. Il Prompt B v2.2 descrive solo il primo caso: **tutte e quattro le passate si sono fermate sul secondo**, marcandolo non delegabile. Non è un errore dei modelli ma una lacuna del prompt, da chiudere nella v2.3 a finestra conclusa.
- **`e fu la prima abbadessa` → `e fu la prima abbadessa / (c. 3v) triennale.`** Il punto, messo a novembre, chiudeva una frase che proseguiva sulla carta seguente con il suo aggettivo: la prima abbadessa *triennale*. Registrato come `B-011` sull'unità 4, in deroga alla convenzione che al livello B non registra la punteggiatura, qui il segno non ritocca, decide il senso.
### Nota
- **Al livello B la variabilità non misura il modello: misura i buchi del prompt.** Tolti i tre punti in cui il Prompt B non prescrive, le quattro passate producono un testo **identico parola per parola**. La coppia più divergente sono le due passate dello stesso modello (Claude, 98,6%), la più convergente le due di Gemini (99,8%): **Claude concorda con Gemini più di quanto concordi con sé stesso**. Le tre divergenze cadono tutte dove la norma tace, una virgola facoltativa e il trattamento dei due richiami.
- **Il confronto fra i due livelli, sulla stessa unità, è il risultato della giornata.** Al livello A, leggendo dall'immagine, Claude diverge da sé in 16 righe su 36 e Gemini in 9. Al livello B, applicando una norma scritta, la divergenza è di 1-3 punti su 216 parole. Il non-determinismo non è una proprietà del modello: è concentrato nella lettura, e quasi sparisce dove la norma è esplicita. È la distinzione del §7 del protocollo, *che cosa è scritto* contro *come deve essere scritto*, diventata un numero.
- **Nessuna modernizzazione silenziosa.** `segne`, `mesa`, `tenino`, `doppo`, `monasterio` (non *monastero*), `avea` (non *aveva*), `etiam`, `infancia`, `obediente`, `giuochi`, `nelli`, `venerabil` sono arrivati intatti al testo di lettura in tutte e quattro le passate. È il controllo che più contava e che la v1.2 del Prompt B aveva fallito.
- **Una norma emergente di procedura, non di prompt**: al livello B l'ultima frase di ogni segmento si giudica senza il suo seguito, e il confine va riletto alla giunzione di due unità. È così che `B-011` è emerso.
- Manca l'unità 6, `cc. 4v-5r`, per chiudere la finestra di dieci facciate e calcolare la densità per tipo di errore e per modello. Il TEI sarà esteso allora, in una volta sola.

## [0.10.0-unita-5] - 2026-12-04
### Aggiunto
- **Unità digitale 5, `cc. 3v-4r`, livello A.** Quattro passate, Claude ×2 e Gemini ×2, in conversazioni separate, sotto **Prompt A v1.5**, validate sull'originale. Il testo entra in `data/trascrizioni/A31_diplomatica.md` con il suo apparato; il livello A passa da 6 a **8 facciate su 10**, e la finestra N si chiude con l'unità successiva.
- **Quindici eventi nel log**, `A-027`-`A-041`, sette per Claude e otto per Gemini, ciascuno con l'indicazione della passata che ha sbagliato (`solo K1`, `solo K2`, `K1+K2`). Due righe in `COPERTURA`: 209 parole per due facciate. Quattro eventi portano `ESITO = non_delegabile`, il toponimo e il titulus, per entrambi i modelli: sono i due punti che si risolvono solo sull'originale.
- **Prima misura di variabilità al livello A.** Su 36 righe, Claude diverge da sé in **16**, Gemini in **9**; gli scostamenti dall'esito validato sono 13 e 11 per Claude, 11 e 12 per Gemini. Gemini è quasi il doppio più stabile nella lettura dall'immagine, ma in accuratezza i due si equivalgono: **stabilità e accuratezza non si implicano**, e la stessa unità lo mostra in un colpo solo. Al livello B, sulle unità 1-4, il rapporto era rovesciato.
### Deciso
- **Letture fissate sull'originale**: `osserua(n)za`, lo svolazzo sulla vocale è un **titulus**, non un segno di fine riga; `segne`, forma medio-dialettale, non errore per *segno*; `mesa`, scempia per geminata, oscillazione meridionale; `fu` senza accento accanto a `fù` accentato nella stessa facciata, oscillazione che si conserva; `Secolo` maiuscolo; `Santa Zia.` col punto; richiami `Rigl:` e `Monas:` nella forma vergata.
- **Il richiamo non si scioglie.** È nota di servizio del copista, non testo, e si trascrive com'è vergato. In questo testimone anticipa ciò che apre la carta seguente, che può essere parola intera (`Riglione`) o compimento di parola spezzata (`cenzo`): la regola di ricomposizione del Prompt B v2.2 vale solo nel secondo caso.
- **Convenzione di conteggio confermata per tutta la finestra**: al livello A la punteggiatura non si registra e le maiuscole si raggruppano, come nelle unità 1-4. Cambiarla a finestra aperta renderebbe le unità non confrontabili.
- **I contatori non si azzerano** passando da Prompt A v1.4 a v1.5: la *Nota al testo* 1.0 e le nove classi non cambiano, quindi le unità restano comparabili dentro la stessa finestra. Le versioni per tratto sono distinte nel foglio PARAMETRI e nelle note editoriali.
### Nota
- **Il consenso a maggioranza avrebbe prodotto un testo sbagliato in almeno otto punti.** In 16 righe su 36 la lezione di maggioranza era errata; in **3 righe nessuna** delle quattro passate aveva ragione, il richiamo, `segne` con `Santità`, e `fu` senza accento; in 5 righe aveva ragione **una sola passata, ogni volta una diversa**. È la verifica sul campo della scelta di un **K pari**, in cui nessuna lezione viene accolta per voto.
- **Due meccanismi d'errore distinti.** L'oscillazione paleografica si denuncia da sé: l'iniziale del toponimo cambia a ogni passata, ed è la sesta variante registrata. La **regolarizzazione verso il previsto** no: `fù` per `fu` lo fanno tutte e quattro le passate dei due modelli, `segno` per `segne` lo fa Gemini stabilmente. Il modello non è incerto, è sicuro e completa la forma attesa, e nessun controllo di coerenza può intercettarlo, perché l'errore è esattamente ciò su cui i modelli concordano. `A-037` è il primo `normalizzazione_indebita` registrato al livello A, dove non si normalizza nulla.
- **Due norme emergenti**, con gli ID che le fondano: il **titulus** (`A-027`, `A-039`) e il **richiamo** (`A-029`, `A-041`). Entrambe proposte per una futura revisione dei prompt, da eseguire **dopo** la chiusura della finestra.
- Il TEI non è stato esteso alle carte 3v-4r: `tei/A31_diplomatica.xml` sarà aggiornato una volta sola, a finestra chiusa, insieme all'unità 6.

## [0.9.1-correzioni-post-pilota] - 2026-12-02
### Corretto
- **Prompt B → v2.2**: il **trattamento del richiamo al confine di carta**. La v2.1 prescriveva di eliminare il richiamo «perché la parola è già ripetuta per intero all'inizio della carta seguente», premessa che il testimone smentisce e che il **Prompt A v1.5** aveva già rovesciato il 17 novembre, lasciando però il livello B a contraddirlo. Il prompt ora ricompone la parola unendo troncone e compimento, la colloca nella carta in cui comincia ed elimina il richiamo. L'errore era già materializzato nel log (`B-006`, *Francesco La Croce*): dalla prossima unità non si ripete.
- **Intestazioni dei prompt alleggerite.** Il Prompt B portava in testa tre paragrafi di storia delle versioni, che il modello legge a ogni esecuzione senza ricavarne nulla. Restano scopo, numero di versione e rinvio normativo; la storia è qui, dove si cerca.
- **`data/PARAMETRI.csv`** rigenerato dal foglio PARAMETRI del log: ne riportava nove righe su quattordici e ometteva proprio la dichiarazione d'ambiente V1 (`Applicazione`, versioni dei modelli, `Nota al testo`, `Sessioni`).
- **Versioni delle skill distinte** nel foglio PARAMETRI, in `data/PARAMETRI.csv` e in `schema/data-dictionary.md`: `Skill` registra le versioni **con cui il pilota è stato eseguito** (A v1.4, B v2.1), `Skill (correnti nel repo)` quelle **pubblicate dopo le correzioni** (A v1.5, B v2.2). Il campo unico schiacciava due fatti diversi e si leggeva come obsoleto.
- **`NORME_EMERGENTI`**: la norma sul confine di carta passa da «proposta» a **«recepita»**: il Prompt A v1.5 la applica e il Prompt B v2.2 ne trae la conseguenza al livello B.
- **`COPERTURA`**: la stessa unità era registrata come «frontespizio (carta prelim.)» al livello A e «frontespizio» al livello B; due nomi per la stessa riga impediscono il confronto fra i livelli.
- **`README.md`**: badge e albero del Prompt B a v2.2; *Struttura* e *Dati* aggiornate con il file di note editoriali.
### Aggiunto
- **`data/LOG_editoriale_AI_template.xlsx` ripristinato.** Era stato cancellato con il commit `0b0d337`, mentre README e CHANGELOG continuavano a dichiararlo: senza lo strumento vuoto il protocollo non è trasferibile, perché un altro ricercatore dovrebbe svuotare a mano un log popolato. Ripreso dalla storia e reso davvero vuoto: `K applicato` senza valore, `Skill` alle versioni correnti, e le righe della dichiarazione V1 presenti come caselle da compilare, così chi riparte trova uno strumento che gli chiede ciò che V1 pretende.
- **`data/trascrizioni/A31_note-editoriali.md`**, documento di supporto alle due trascrizioni. Raccoglie provenienza e versioni, esiti validati unità per unità con il motivo della scelta, regime editoriale del livello B, registro delle decisioni interpretative `N7` e `N8`, confronto fra i modelli e misura del non-determinismo.
- **`ESITO = non_delegabile`** su **A-002** (rivergatura di lettera in situ). Il protocollo lo prescrive al passo 6 e la garanzia V6 lo chiama «risultato positivo che mappa il confine del metodo»: il campo che registra dove il metodo si ferma era vuoto proprio dove il metodo si era fermato. Gli altri 31 eventi restano senza esito, correttamente: *stabilizzato* e *ricorrente* sono verdetti di finestra, e la finestra N non è chiusa.
- **Indice** ai file di `data/trascrizioni/`, le ultime eccezioni alla regola del repository.
### Deciso
- **Le trascrizioni contengono il testo, e nient'altro.** `A31_diplomatica.md` e `A31_interpretativa.md` portavano, sezione per sezione, quale modello fosse stato accolto e perché, e l'interpretativa chiudeva con un confronto fra le passate: contabilità dell'esperimento dentro un'edizione. Tutto questo è passato nelle note editoriali. Nella diplomatica restano le convenzioni di trascrizione, che servono a leggerla, e l'apparato dei fenomeni materiali, la rivergatura di «da» sul frontespizio, la «4» che corregge una «9» in «1534».
- Il **registro delle classi contestabili** esce dal testo di lettura: resta codificato in `tei/A31_interpretativa.xml` come `<div type="registro">`, dove è più esteso, ed è ripreso nelle note editoriali.
### Nota
- **I contatori di densità non si azzerano.** Le correzioni A v1.5 e B v2.2 non toccano la *Nota al testo* 1.0 né alcuna delle nove classi: descrivono meglio il testimone, non cambiano ciò che si misura. Gli eventi del pilota restano comparabili con quelli delle unità successive. La regola dell'azzeramento vale per un cambio di norma, non per una correzione di prompt, ed è ora scritta in `docs/PARAMETRI.md` invece di essere dedotta.
- **Misura del non-determinismo (V7), livello B, K = 2**: le due passate Claude coincidono al 100%, le due Gemini coincidono salvo una parola; fra Claude validato e Gemini, testo di fondo concorde e 16 differenze, di cui una decina di sola punteggiatura. È il dato che mancava dal rodaggio di agosto; viveva in fondo all'interpretativa e ora ha una sede propria nelle note editoriali.
- **Resta aperta la garanzia V1**: `Modello Gemini (versione)` è `DA DICHIARARE`. Finché manca, l'ambiente è dichiarato per un modello su due e il confronto non è interamente riproducibile.
- Il log popolato è stato cancellato per errore durante il caricamento del template (`b5bc1e2`) e ripristinato subito dopo dalla stessa versione, con le correzioni di questa voce. Nessun dato perduto.

## [0.9.0-applicazione-A-B] - 2026-11-17
### Aggiunto
- **Nuova applicazione (protocollo v1.2) avviata**: frontespizio e cc. 1r-3r di **BCP 2 Qq A 31**, ai due livelli, pilota a **K = 2**, modelli Claude e Gemini a confronto.
  - `tei/A31_diplomatica.xml`, livello A (diplomatico), frontespizio-c. 3r, validato e ben formato.
  - `tei/A31_interpretativa.xml`, livello B (interpretativo) sotto la *Nota al testo* 1.0, con registro N7/N8 dei luoghi contestabili.
  - `data/trascrizioni/A31_diplomatica.md` e `A31_interpretativa.md`, testi di lettura.
  - `data/LOG_editoriale_AI.xlsx`, log popolato: **26 eventi A (A-001…A-026) + 6 eventi B (B-001…B-006)**, COPERTURA con le passate A e B, dichiarazione d'ambiente V1 nel foglio PARAMETRI.
- `examples/log_esempio.csv`, compilato con **righe reali del pilota** (rinominato da `log_esempio_sintetico.csv`).
### Corretto
- **Prompt A → v1.5**: corretta la **regola 6 (confine di carta)**. Il pilota ha mostrato, costante su tutte le carte, che la parola spezzata a fine carta **non** è ripetuta per intero sulla carta successiva: il richiamo porta il compimento e la carta seguente riprende dal compimento (la ricomposizione è compito del livello B). La v1.4 prescriveva l'opposto.
- **`docs/PARAMETRI.md`**, «Stato operativo»: la nuova applicazione è dichiarata **avviata** (prima «non ancora avviata»), con unità, livelli, date e stato della misura.
- **`README.md`**: *Struttura* e *Dati* aggiornati (nuove cartelle `tei/` e `data/trascrizioni/`, log popolato fuori da `Archive/`, rifazione del livello B avviata); badge Prompt A a v1.5.
### Deciso
- Esiti validati del **livello A**: cc. 1v-2r e cc. 2v-3r assumono la lettura **Gemini** (più fedele su maiuscole/accenti); letture fissate: Riata, Riglione, «13 di maggio», «1534» (la 4 corregge una 9), Gio(uan), fratre, faceua.
- Esiti validati del **livello B**: `overo` (univerbato), `gentil uomo` (separato), `San Giovanni` (denominazione istituzionale, non appellativo di santità), punteggiatura normalizzata.
### Norme emergenti
- R6 confine di carta (→ Prompt A v1.5); riscrittura in situ (rivergatura) senza segno proprio, resa come nota genetica; ordinali sciolti `2(ond)o/3(z)o/4(t)o`; «Gio:»→Gio(uan); toponimo «Riglione».
### Nota
- Risultato metodologico centrale: **stabilità ≠ accuratezza**. Errori stabili («Biata», «15»→13, iniziale del toponimo) sopravvivono al loop K e perfino all'accordo fra i due modelli; li intercetta solo la validazione umana. I contatori di densità accumulano; la finestra N = 10 facciate non è ancora raggiunta (6 facciate).

## [0.8.2-preparazione-run] - 2026-11-14
### Aggiunto
- Riga **`K applicato`** nel foglio PARAMETRI di `data/LOG_editoriale_AI_template.xlsx`, propagata in `data/PARAMETRI.csv` e nel blocco parametri di `schema/data-dictionary.md`: registra le passate effettivamente eseguite quando differiscono dal K dichiarato.
### Deciso
- **Pilota su BCP 2 Qq A 31 a K = 2**, dichiarato in `docs/PARAMETRI.md` **prima** dell'esecuzione. Due passate per modello e per livello bastano a distinguere l'unità stabile dall'unità instabile, e quindi a produrre il dato della garanzia V7 che manca dal rodaggio di agosto, senza il costo di dodici output per unità. **K = 3 resta il valore dichiarato** del protocollo: questo è uno scostamento operativo tracciato. Il K del tratto lungo sarà deciso sui risultati del pilota e dichiarato prima di eseguirlo.
- `examples/log_esempio_sintetico.csv` **resta alla sola intestazione**: sarà compilato con righe reali del pilota, non con esempi costruiti.
### Corretto
- **«Stato operativo» di `docs/PARAMETRI.md`** riscritto. Riportava i numeri del 24 agosto (49 eventi, 9 norme emergenti, K = 1) come se fossero lo stato corrente. Ora dichiara: prima applicazione archiviata e non conferente alla nuova misura, contatori di densità a zero, nuova applicazione non ancora avviata, dichiarazione dell'ambiente (V1) da compilare all'apertura della prima unità.
### Nota
- **Il consenso richiede K dispari**, esplicitato in «Ruolo del loop K». Con K pari la maggioranza non esiste mai: o le passate coincidono, e l'esecuzione è deterministica per quell'unità, o divergono, e il caso torna all'editore come `non_delegabile`.
- Nessun parametro, soglia o criterio del protocollo è stato modificato: la v1.2 resta invariata, e con essa le versioni **A v1.4** e **B v2.1** dei prompt.
  
## [0.8.1-chiarimenti] - 2026-11-14
### Corretto
- **Abstract del protocollo**: diceva «applicato a campioni di manoscritti omogenei ma materialmente differenziati», affermando un confronto fra due testimoni che non è stato eseguito. Ora dichiara l'applicazione al primo campione e l'estensione al secondo come prevista dal disegno, in coerenza con il §4.
- **Notazione della lacuna** uniformata a `[...]` nel protocollo (§3, Componenti), dove figurava `[…]` con il carattere di ellissi: Prompt A, Prompt B e *Nota al testo* usavano già `[...]`, e il marcatore passa da un livello all'altro.
- Rimossa dalla voce 0.8.0 la menzione di `Casi_dopo_agosto_2026.md`: quel documento separato è stato superato dalla scelta di integrare i casi in questo changelog (voci 0.5.0-0.8.0) e non è mai esistito nel repository.
- **«Unica variabile controllata»** riformulato in `docs/PARAMETRI.md` e nei due prompt: la versione del prompt è *tenuta costante* e il modello è la variabile indipendente. La formula precedente era tecnicamente corretta ma si leggeva come se il modello non variasse.
### Precisato
- **Definizione di intervento sistematico** (protocollo M4, `docs/PARAMETRI.md`, `schema/data-dictionary.md`): è sistematico l'intervento che ricorre nella finestra su più unità con la stessa causa e la stessa correzione; un'occorrenza isolata non lo è. Le due condizioni di M4 sono congiuntive. La condizione qualitativa era richiamata in tre documenti e definita in nessuno.
- **Loop K, divergenza totale** (protocollo, Controllo del non-determinismo): se le K passate divergono tutte non esiste forma di consenso, la decisione torna all'editore e il caso si registra `non_delegabile` (V6), restando nella misura della variabilità. Il caso non era previsto. Nessun dato ne è toccato: il loop a K = 3 è ancora in backlog.
- **`TIPO_ERRORE`, nome convenzionale** (`schema/data-dictionary.md`): al livello A designa un errore di lettura, al livello B uno scostamento dall'esito atteso secondo la norma, non un errore filologico oggettivo (V5). Il nome è conservato per continuità dello strumento e dei dati già registrati.
### Nota
- Interventi di chiarimento **interni alla v1.2**: nessun parametro, soglia, classe o criterio è cambiato, e nessuna applicazione condotta sotto la v1.2 è da rifare. Le versioni dei prompt restano **A v1.4** e **B v2.1**, perché nessuna regola di trascrizione è cambiata: la riformulazione tocca la sola riga di intestazione sullo stato dell'esperimento.

## [0.8.0-protocollo-v1.2] - 2026-11-14
### Aggiunto
- **Protocollo v1.2** in `protocollo/Protocollo_v1.3.md`, con indice. Due modifiche sostanziali rispetto alla v1.0: definizione dell'**unità digitale** e rinvio del regime editoriale del livello B alla norma del testimone. Principi P1-P6, metrica M1-M3, garanzie V1-V7, procedura in sei passi e log a 12 campi invariati; le applicazioni condotte sotto la v1.0 restano conformi.
- **Norma editoriale (Nota al testo)** fra i Componenti del protocollo: documento versionato che fissa il regime del livello B per il testimone, esplicitato prima dell'automazione (P2). I prompt ne sono la forma eseguibile; in caso di divergenza prevale la norma.
### Deciso
- **Unità digitale** = l'immagine, cioè la coppia di facciate affacciate (es. `cc. 9v-10r`), che insiste su due carte. **Unità di misura** = la facciata, perché due immagini contigue condividono una carta e il conteggio per carta si sovrapporrebbe. La finestra vale quindi **N = 10 facciate consecutive** (cinque unità).
- **Log a 12 campi**: respinta l'aggiunta del campo `CLASSE_NOTA` introdotta il 2026-09-28 (cfr. 0.6.0). La densità si misura per `TIPO_ERRORE` e per modello; la stabilizzazione si dichiara per tipo di errore, non per classe editoriale.
- Il protocollo **non riassume più** il regime del livello B: la riga dei Componenti rimanda alla Nota al testo.
### Corretto
- **M4** riformulato in facciate anziché in carte, per coerenza con l'unità di misura.

## [0.7.0-riordino] - 2026-11-01
### Aggiunto
- Cartella **`Archive/`**: vi sono stati spostati i materiali della prima applicazione su BCP 2 Qq A 31, log popolato (135 eventi, 368 occorrenze) e sue viste CSV, le due trascrizioni TEI (frontespizio-c. 36r), `NORME_EMERGENTI.csv`, `scripts/xlsx_to_csv.py` e il workflow. Tutti i file verificati byte per byte contro le versioni di partenza.
### Nota
- Separazione fra **il protocollo e la sua prima applicazione**: fuori dall'archivio restano metodo, norma, strumenti e vocabolari. Il protocollo diventa così trasferibile a un altro testimone e a un altro ricercatore senza i dati di questo, condizione della replicabilità dichiarata al §Riproducibilità.
- Riportati alla radice quattro file infrastrutturali, che non sono dati: `LICENSE` (un repository pubblico dichiara i termini alla radice), `.gitignore` (tiene fuori dal versionamento le immagini coperte da diritti della biblioteca), `CHANGELOG.md` (il protocollo prescrive che le proprie versioni siano tracciate), `data/LOG_editoriale_AI_template.xlsx` (strumento vuoto: cinque fogli, menu a tendina e vocabolari).
- Restano in `data/` i vocabolari controllati (`LISTE.csv`) e i parametri (`PARAMETRI.csv`), indipendenti dalle carte trascritte.
- Spostare il workflow in `Archive/` lo disattiva: il controllo automatico di allineamento dei CSV non è più in funzione.

## [0.6.0-norma] - 2026-09-28
### Aggiunto
- **`docs/Nota_al_testo.md` v1.0**: il regime editoriale del livello B, che fino a questo momento viveva soltanto dentro il Prompt B. Criterio-limite («si normalizza la veste grafica, non morfologia, lessico, sintassi») con prova di controllo su sillabe e vocali; nove classi `N1`-`N9` con ordine di applicazione; forme che si conservano; segni dell'edizione; apparato; sette casi riservati all'editore. I criteri derivano dalla *Nota al testo* dell'edizione a stampa del *Castello dell'anima* (Casapullo 2015) e la estendono su *h* etimologica, nessi latinizzanti e congiunzione `et`; la maiuscola reverenziale è abolita.
- **`docs/Ricognizione_normalizzazioni.md`**: fondamento comparativo dei criteri rispetto a sei edizioni e corpora ad accesso aperto (Red CHARTA, MENOTA, OVI/TLIO, ARTESIA, *Castello* a stampa e digitale), con appendice sulla corrispondenza fra le classi e i figli di `editorialDecl` in TEI P5.
- **Prompt B v2.0** in `prompts/prompt-B-interpretativa.md`: non un aggiornamento della v1.2 ma un altro regime. Porta le nove classi nell'ordine fissato dalla Nota, l'eccezione di lingua (N3 e N4 non toccano il latino), la tavola di conversione dei marcatori del Prompt A, gli otto casi non delegabili con clausola di chiusura, l'output in due blocchi (testo e registro delle classi contestabili) e dieci regole rafforzate derivate dalle derive misurate sui testi della v1.2.
- Campo **`CLASSE_NOTA`** (14° del foglio LOG_ERRORI) con vocabolario chiuso `N1`-`N9` più `NA_fuori_classe`, per calcolare la densità per classe di normalizzazione. *Decisione revocata il 2026-11-14: cfr. 0.8.0.*
### Corretto
- `docs/PARAMETRI.md`: dichiarata la revisione redazionale con l'avvertenza che θ, N e K sono invariati dal 2026-08-23; nominata la Nota al testo come norma del livello B; distinto, nella regola di modifica, ciò che è parametro da ciò che è versione di uno strumento.
### Nota
- **Decisione sostanziale dichiarata:** il nesso `-tione` si normalizza in `-zione`, con divergenza esplicita rispetto all'edizione digitale del *Castello dell'anima* (ms. BCP 2 Qq E 29), che lo conserva. La regola generale che ne deriva, valida per entrambi i progetti: si normalizza nei testi di lettura, si conserva nelle edizioni documentarie.
- I testi prodotti sotto il Prompt B v1.2 **non sono confrontabili** con quelli prodotti sotto la v2.0. La trascrizione interpretativa in repository resta prodotta sotto il regime precedente e va rifatta.
- Quattro delle norme in `NORME_EMERGENTI`, conservazione del nesso `-tti-`, di `et`, della *h* etimologica e della maiuscola reverenziale, risultano rovesciate dalla Nota 1.0.

## [0.5.0-automazione] - 2026-09-27
### Aggiunto
- **Vista CSV del log** e controllo automatico di allineamento: `scripts/xlsx_to_csv.py` rigenera i sette fogli in `data/csv/`, e il workflow `.github/workflows/csv-dal-log.yml` verifica a ogni push che i CSV corrispondano all'xlsx, in sola lettura e senza scrivere sul repository. I CSV non si modificano a mano: ogni modifica si fa sull'xlsx e lo script riallinea.
- Foglio **DENSITA esteso al blocco cc. 16v-36r**, che mancava pur essendo oltre metà del testo trascritto. Il livello A di Claude scende per la prima volta sotto la soglia θ.
### Corretto
- Prompt A, **regola R7** riformulata per chiarezza sulle lettere dubbie (2026-09-22): si segnala con `[?]` dopo il carattere o la parola incerta, o con `[lettera incerta]` quando il segno non è risolvibile, senza risolvere e senza normalizzare. Il prompt resta alla **v1.3**: chiarimento di formulazione, non regola nuova.
- Una cella del blocco cc. 6v-11r (A Claude, da 9 a 10 occorrenze); l'evento **A-073**, che indica due carte appartenenti a blocchi diversi (c. 10r e c. 16v), è ripartito fra cc. 6v-11r e cc. 16v-36r anziché assegnato a uno solo. Le occorrenze attribuite nel foglio (368) coincidono con quelle registrate nel log.
### Nota
- Per il blocco cc. 16v-36r il denominatore in COPERTURA (1950 e 2000 parole) è una **stima** e non un conteggio sul testo TEI: va ricontato.

## [0.4.0-protocolloB] - 2026-08-25
### Aggiunto
- Protocollo B (interpretativa) esteso su **cc. 16v-36r** (cap. II fine, capp. III-IV, inizio cap. V), confronto Claude/Gemini: `tei/A31_interpretativa.xml` ora **frontespizio-c. 36r**, validato. Livello B di Claude validato senza interventi.
- Log a **135 eventi** (Gemini B B-040→B-048), COPERTURA a 22 righe.
### Nota
- Folio 22 (cc. 21v-22r) recuperato e integrato ai due livelli; toponimo sempre «Riglione»; data 1536.
- Gemini B omette cc. 21v-22r (eseguito prima del recupero del folio 22) e aggiunge un meta-testo che scambia la sovrapposizione delle immagini per duplicazione del testimone (B-047, B-048).

## [0.3.0-protocolloA] - 2026-08-25
### Aggiunto
- Protocollo A (diplomatica) esteso su **cc. 16v-36r** (cap. II fine, cap. III, cap. IV, inizio cap. V), confronto Claude/Gemini: `tei/A31_diplomatica.xml` ora **frontespizio-c. 36r**, validato.
- Log a **126 eventi** (Claude A A-073→A-079; Gemini A A-080→A-087), COPERTURA a 20 righe.
### Corretto
- Data di fondazione della Concettione a **c. 10r** e c. 16v: **1536** (era 1556); nota cronologica in apparato (nascita 1534 + «anni 42» ⇒ 1576).
- Toponimo sempre **«Riglione»**; letture validate: Zizo, accette, fortificò, riceuuta, poterono, corono, uolerle, trascoragine (non_delegabile, c. 29v), «braccia ⟨gap⟩ Croce» (c. 26r).
### Nota
- L'interpretativa (B) resta a **c. 16r**: il livello B su cc. 16v-36r sarà prodotto nella sessione Protocollo B.

## [0.2.0-rodaggio] - 2026-08-25
### Aggiunto
- Esperimento di rodaggio su **BCP 2 Qq A 31, frontespizio-c. 16r** chiuso: dataset simmetrico A/B × Gemini/Claude.
- Edizione TEI estesa a **c. 16r** (diplomatica e interpretativa), validata contro `tei_all.rng`.
- Log editoriale a **111 eventi**; COPERTURA con 4 passate (A/B × 2 modelli) per ogni blocco; **11 norme** in NORME_EMERGENTI.
- Densità D calcolata per passata (θ=5/1000): a livello B, Claude D≈0-1 vs Gemini D≈6-14 (divario ~10×); a livello A entrambi sopra θ.
- Densità **normalizzata per occorrenza**: nuovo foglio `DENSITA` e colonna `OCCORRENZE` in `data/LOG_editoriale_AI.xlsx` (conteggio auditabile, non più per riga di log).
- **Prompt A v1.3** in `prompts/prompt-A-diplomatica.md`: blocco «Regole rafforzate (anti-errori ricorrenti)» derivato dalle norme emerse (solo testo; nessuna aggiunta; accenti fedeli; oscillazioni conservate; «/» unico marcatore di riga; parola piena a inizio carta; lettere dubbie da segnalare, non indovinare). Valido per entrambi i modelli.
- **Loop K (probe)**: foglio `LOOP_K` in `data/LOG_editoriale_AI.xlsx`. Claude ×3 su c. 16r, Gemini ×3 su cc. 9v-10r. Risultato: non-determinismo basso in entrambi, ma errori stabili non corretti dalla ripetizione (il consenso a maggioranza può perfino imporli). Il loop K misura la stabilità, non l'accuratezza. Riga Claude cc. 9v-10r (stessa unità di Gemini) da completare.

### Note
- Toponimo del monastero fissato in **«Riglione»** (iniziale R verificata) in tutto il repo; identificazione «San Giovanni dell'Origlione» solo in apparato.
- Loop **K=3** ancora in *backlog* (rodaggio a K=1). Uniformazione del conteggio della densità (per occorrenza) e Prompt A **v1.3** rinviati.

## [0.1.0-setup] - 2026-08
### Aggiunto
- Protocollo v1.0 (congelato): documento in `protocollo/` (`Protocollo_v1.0.md`).
- Prompt A e B v1.2 (pronti-skill) in `prompts/` (licenza MIT).
- Schema del log: `schema/data-dictionary.md`.
- Log editoriale **live** in `data/LOG_editoriale_AI.xlsx` (popolato, aggiornato durante la sperimentazione); template vuoto `data/LOG_editoriale_AI_template.xlsx` e template CSV; esempio sintetico in `examples/`.
- Parametri dichiarati a priori (θ=5/1000, N=10, K=3): `docs/PARAMETRI.md`.
- Edizione TEI in `tei/`: diplomatica (`A31_diplomatica.xml`) e interpretativa con modulo delle norme (`A31_interpretativa.xml`), entrambe frontespizio-c. 16r; validate contro `tei_all.rng`.
- Metadati: `CITATION.cff`, `.zenodo.json` (da completare al deposito).

### Note
- Repository **live/aperto**: il log editoriale viene aggiornato nel repo man mano che la sperimentazione procede. Restano escluse le immagini dei manoscritti (diritti della biblioteca; vedi `.gitignore`).
- Repository pubblico. Deposito Zenodo/DOI (con completamento di ORCID e affiliazione nei metadati) al termine del lavoro.
- Rodaggio A 31, unità 1-5, eseguito a **K=1** (una passata per modello): A e B su Gemini e Claude, validazione umana, log popolato. Loop **K=3** (misura del non-determinismo e forma di consenso) rinviato, *backlog*.
