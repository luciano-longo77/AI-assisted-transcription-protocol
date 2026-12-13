# Dalla norma editoriale al workflow AI-assistito

**Un modello operativo e replicabile per portare su larga scala la trascrizione interpretativa di manoscritti omogenei**

*Protocollo di trascrizione automatizzata · versione 1.3, dicembre 2026*

---

## Indice

- [Abstract](#abstract)
- [1. Introduzione. Trascrizione interpretativa: un problema pratico, metodologico e di scala](#1-introduzione-trascrizione-interpretativa-un-problema-pratico-metodologico-e-di-scala)
- [2. Dall'editing assistito al modello editoriale operativo](#2-dallediting-assistito-al-modello-editoriale-operativo)
- [3. Il protocollo](#3-il-protocollo)
  - [Principi](#principi)
  - [Modalità e procedura](#modalità-e-procedura)
  - [Componenti](#componenti)
  - [Controllo del non-determinismo (loop)](#controllo-del-non-determinismo-loop)
  - [Metrica e criterio di stabilizzazione](#metrica-e-criterio-di-stabilizzazione)
  - [Garanzie di validità e affidabilità](#garanzie-di-validità-e-affidabilità)
  - [Riproducibilità (FAIR)](#riproducibilità-fair)
- [4. Il perimetro sperimentale: i testimoni e il loro stato](#4-il-perimetro-sperimentale-i-testimoni-e-il-loro-stato)
- [5. Ipotesi da verificare sui campioni](#5-ipotesi-da-verificare-sui-campioni)
- [6. Il guadagno rispetto ai protocolli tradizionali](#6-il-guadagno-rispetto-ai-protocolli-tradizionali)
- [7. LLM e HTR: due livelli diversi del processo editoriale](#7-llm-e-htr-due-livelli-diversi-del-processo-editoriale)
- [8. Integrazione con AURORA](#8-integrazione-con-aurora)
- [Conclusioni](#conclusioni)

---

## Abstract

La trascrizione interpretativa dei manoscritti costituisce una delle fasi più onerose e meno formalizzate della pratica filologica, soprattutto quando applicata a corpora ampi, storicamente coerenti e testualmente complessi. Questo contributo propone un modello editoriale operativo AI-assistito concepito per portare su larga scala la trascrizione interpretativa di manoscritti omogenei per periodo e funzione, preservando al contempo il controllo umano sulle decisioni normative, la tracciabilità del processo e la validità filologica dei risultati.

L'obiettivo del lavoro non è dimostrare che l'intelligenza artificiale possa "aiutare" la trascrizione in senso generico, né produrre testi automaticamente normalizzati, ma formalizzare un workflow filologico controllato in cui uno o più Large Language Model operano come acceleratori e stabilizzatori delle decisioni editoriali ricorrenti, sotto supervisione umana esplicita. Il modello si fonda sulla distinzione tra trascrizione diplomatica e interpretativa, sull'esplicitazione preventiva del regime editoriale e su una procedura iterativa che consente di osservare quando e in che misura tali decisioni risultano delegabili.

Il modello è stato applicato in via sperimentale a un primo campione, un manoscritto omogeneo per periodo e funzione, trascritto ai due livelli e con due modelli distinti, sotto un regime editoriale che la norma oggi vigente ha successivamente precisato; il disegno prevede l'estensione a un secondo testimone, materialmente differenziato, come banco di trasferibilità. Quella prima applicazione indica che è possibile ridurre la ridondanza decisionale e i costi cognitivi dell'editing senza trasferire l'autorità editoriale alla macchina, e ha prodotto il risultato che qui si consegna: non un testo finale né un gold standard, ma un protocollo replicabile, verificabile e trasferibile, pensato come fase preparatoria alla codifica TEI e come fondamento metodologico per progetti di ampia scala, come AURORA.

## 1. Introduzione. Trascrizione interpretativa: un problema pratico, metodologico e di scala

Nel lavoro filologico sui manoscritti, la trascrizione interpretativa rappresenta un momento cruciale e al tempo stesso fragile. A differenza della trascrizione diplomatica, che mira a riprodurre il dato grafico con il massimo grado di fedeltà possibile, la trascrizione interpretativa comporta una serie continua di decisioni normative: scioglimento delle abbreviazioni, gestione delle oscillazioni grafiche, normalizzazione selettiva, trattamento dell'ambiguità, equilibrio tra leggibilità e rispetto della testualità storica.

Queste decisioni sono spesso consolidate nella pratica individuale dell'editore, ma raramente vengono rese completamente esplicite, formalizzate o documentate in modo sistematico. Di conseguenza, la trascrizione interpretativa rimane una pratica ad alta intensità cognitiva, difficilmente trasferibile, poco replicabile e scarsamente compatibile con progetti di larga scala.

Negli ultimi anni, lo sviluppo delle tecnologie di Handwritten Text Recognition (HTR) ha permesso di automatizzare con successo il riconoscimento grafico del manoscritto, contribuendo in modo significativo alla trascrizione diplomatica su grandi volumi di dati. Tuttavia, queste tecnologie non affrontano il problema centrale della trascrizione interpretativa: non decidono come il testo debba essere scritto, ma soltanto come venga letto a livello grafico.

Il presente lavoro nasce da una constatazione pratica: in contesti in cui è necessario trascrivere centinaia di pagine manoscritte in forma interpretativa, il vero collo di bottiglia non è la lettura della grafia, ma la ripetizione non strutturata delle stesse decisioni editoriali. Questa esigenza pratica diventa qui il punto di partenza per una proposta metodologica: come portare su larga scala la trascrizione interpretativa senza rinunciare al controllo filologico.

## 2. Dall'editing assistito al modello editoriale operativo

Le pratiche di editing assistito attualmente diffuse nelle Digital Humanities, inclusi ambienti di trascrizione, strumenti HTR e supporti alla marcatura TEI, condividono un presupposto implicito: il regime editoriale è già noto, stabilizzato e condiviso. L'assistenza tecnologica interviene per accelerare l'esecuzione di tale regime, non per metterlo in discussione o verificarne la coerenza. In questo quadro la tecnologia riduce il tempo di digitazione, segnala incongruenze formali e applica normalizzazioni predefinite.

Ciò che rimane fuori campo è la norma editoriale stessa, che continua a operare come sapere tacito e personale. Il contributo di questo lavoro consiste nello spostare il focus: non l'AI che trascrive, ma il metodo editoriale che governa l'uso dell'AI. In questa prospettiva, il regime editoriale non è il punto di partenza non problematizzato, ma l'oggetto da formalizzare, trasferire e testare. L'intelligenza artificiale viene utilizzata non come soggetto decisionale, ma come strumento di stress test epistemico, capace di rendere visibili incoerenze, limiti e zone di stabilità del metodo umano.

## 3. Il protocollo

Protocollo **versione 1.3** (dicembre 2026). Riferimento normativo fisso: ogni applicazione dichiara questa versione. Le modifiche a principi, vocabolari, metrica o procedura incrementano la versione e sono tracciate in un changelog. Un'applicazione è conforme se e solo se rispetta i punti seguenti.

La v1.3 non modifica principi, metrica, garanzie né lo schema del log rispetto alla v1.2. Registra nel § 5 gli **esiti** delle ipotesi sul lotto 1, ne aggiunge una **quarta** dichiarata prima del lotto 2, introduce nel § 4 il **corpus di prova esterno**, e precisa nel § 7 la divisione dei compiti fra modello addestrato e LLM alla luce della misura. Le applicazioni condotte sotto la v1.2 restano conformi.

La v1.2 non modificava principi, metrica, garanzie né lo schema del log rispetto alla v1.0 (agosto 2026). Introduceva due sole precisazioni: la **definizione dell'unità digitale**, che era presupposta e non dichiarata, e il rinvio del regime editoriale del livello B alla **norma editoriale del testimone**, che il protocollo non ripete più. Le applicazioni condotte sotto la v1.0 restano conformi. Il § 4 dichiara inoltre lo **stato di applicazione di ciascun testimone**, e il § 5 è riformulato come insieme di ipotesi: nella v1.0 entrambi descrivevano al presente un confronto fra i due manoscritti che non è stato eseguito.

### Principi

- **P1 - Separazione dei livelli.** Diplomatica (A) e interpretativa (B) tenute distinte; ogni evento è attribuito a un livello. I due livelli non hanno lo stesso statuto: **l'edizione è la interpretativa**, mentre la diplomatica è livello di servizio e base di verifica, e vi confluisce come forma vergata accanto a quella normalizzata. Che non si pubblichi da sola non la rende meno vincolante: un errore non intercettato al livello A si propaga al livello B, dove costa di più correggerlo.
- **P2 - Norma prima dell'automazione.** Il regime editoriale è esplicitato prima dell'AI e tradotto in prompt.
- **P3 - Autorità umana sulla norma.** Le decisioni del livello B restano all'editore; l'AI propone, l'editore dispone.
- **P4 - Ogni intervento è un dato.** Ogni scostamento tra output di un modello e forma accolta è registrato nel log, per ciascun modello, non assorbito.
- **P5 - AI come stress-test, non decisore.** I modelli servono a rendere visibili incoerenze, limiti e zone di stabilità del metodo umano.
- **P6 - Tracciabilità e reversibilità.** Ogni trasformazione è documentata e, ove possibile, reversibile (es. scioglimento diplomatico fra parentesi tonde).

### Modalità e procedura

- **Modalità generativa da zero.** Il protocollo si esegue come se non esistessero trascrizioni pregresse: i modelli producono la trascrizione. Una trascrizione preesistente può solo accelerare la validazione umana, senza sostituire o saltare alcuno step.
- **Disegno comparativo a due modelli.** Ogni unità è processata da due modelli distinti (Gemini e Claude), ai due livelli A e B, in modo da osservare e confrontare il comportamento di ciascuno.

**Unità digitale.** L'unità di lavorazione è l'**immagine**, cioè la coppia di facciate affacciate del manoscritto aperto, per esempio `cc. 9v-10r`, che insiste su due carte. È l'unità che si dà in pasto al modello, quella su cui si ripete il loop K e quella che si registra in COPERTURA.

L'unità di **misura** è invece la **facciata**, perché due immagini contigue condividono una carta (`cc. 9v-10r` e `cc. 10v-11r` hanno in comune la carta 10) e il conteggio per carta si sovrapporrebbe. Il denominatore in parole si conta per facciata, e la finestra di stabilizzazione si esprime in facciate: **N = 10 facciate consecutive**, cioè cinque unità.

Procedura, per ogni unità digitale:

1. Prompt A (skill) su Gemini → registrazione dell'evento nel log (MODELLO = Gemini, LIVELLO = A).
2. Prompt A (skill) su Claude → registrazione dell'evento (MODELLO = Claude, LIVELLO = A).
3. Validazione umana del livello A.
4. Prompt B (skill) su Gemini e su Claude → registrazione degli eventi (LIVELLO = B) per ciascun modello.
5. Validazione umana del livello B (autorità dell'editore).
6. Arresto e marcatura `non_delegabile` in presenza di ambiguità irriducibile o stratificazione genetica.

### Componenti

- **Norma editoriale (Nota al testo).** Documento versionato che fissa, per il testimone, il regime del livello B: classi di normalizzazione, criterio-limite, forme che si conservano, casi riservati all'editore. È esplicitata prima dell'automazione (P2) e dichiarata con la sua versione da ogni applicazione. I prompt ne sono la forma eseguibile: in caso di divergenza prevale la norma.
- **Prompt A e Prompt B come skill versionate.** I due prompt sono incapsulati come skill (istruzioni persistenti e versionate) in ciascun ambiente-modello (Gemini, Claude), identiche a ogni esecuzione: elimina la deriva del prompt come fonte di variabilità e rende l'ambiente riproducibile.
- **Prompt A (diplomatica).** Fedeltà grafica; abbreviazioni sciolte solo fra parentesi tonde; punteggiatura, maiuscole e unione/separazione originali; lacune con `[...]`; segni materiali conservati.
- **Prompt B (interpretativa).** Applica la norma editoriale dichiarata per il testimone, nell'ordine di classi da essa fissato; non è fonte autonoma del regime. Si arresta e marca `non_delegabile` nei casi che la norma riserva all'editore.
- **Log a 14 campi.** ID_ERRORE, LIVELLO, TESTIMONE, SEGMENTO, LUOGO, N_INTERVENTI, TIPO_ERRORE, FORMA_AI, CORREZIONE_UMANA, AZIONE_UMANA, DECISIONE_EDITORIALE, ESITO, MODELLO (Gemini/Claude), NOTE. `LUOGO` (carta e riga) e `N_INTERVENTI` sono stati aggiunti il 5 dicembre 2026 e non sono accessori: senza di essi il numeratore di `D` è ambiguo, perché una riga di log può registrare un intervento o dieci, e il criterio M4 non è applicabile. I campi a vocabolario chiuso sono vincolati da menu.
- **Foglio NORME_EMERGENTI.** AREA, NORMA (impersonale e generale), DERIVATA_DA_ERRORI (ID che devono esistere nel log), STATO.

### Controllo del non-determinismo (loop)

- **Esecuzione in loop.** Ogni unità è processata in loop (K ripetizioni per modello) tramite la skill. Se gli output coincidono, l'esecuzione è deterministica per quell'unità; se divergono, si registra la variabilità e si assume come FORMA_AI la **forma di consenso**, cioè la lezione restituita dalla maggioranza delle passate.
- **Divergenza totale.** Se le K passate divergono tutte, una forma di consenso non esiste: la decisione torna all'editore, il caso si registra con `ESITO = non_delegabile` (V6) e la divergenza entra comunque nella misura della variabilità del modello. La regola vale per qualunque K: con K = 3 è il caso delle tre lezioni distinte.
- **Che cosa misura il consenso.** Il consenso misura la stabilità del modello, non l'accuratezza della lezione: una forma stabile può essere stabilmente errata, e come ogni FORMA_AI resta soggetta alla validazione umana.
- **Decodifica deterministica ove possibile.** Dove l'interfaccia o l'API lo consente, si adotta una decodifica a bassa/nulla temperatura. Il non-determinismo residuo è così misurato e documentato, non rimosso per assunzione.

### Metrica e criterio di stabilizzazione

- **M1 - Denominatore obbligatorio.** Foglio COPERTURA con testimone, riferimento, numero di parole/token e data per ogni unità.
- **M2 - Densità di intervento.** D = interventi ÷ (parole/1000), sul totale, per classe di TIPO_ERRORE e per modello, su finestre progressive.
- **M3 - Soglia dichiarata a priori.** La soglia θ (es. 5 interventi/1000 parole) è fissata prima della sperimentazione.
- **M4 - Criterio.** Una classe è stabilizzata quando D ≤ θ per N facciate consecutive **senza intervento sistematico**; altrimenti è ricorrente. È **sistematico** l'intervento che ricorre nella finestra su più unità con la stessa causa e la stessa correzione. Un'occorrenza isolata non lo è, quale che ne sia la gravità: il caso singolo grave si tratta in apparato, non nella misura. Le due condizioni sono congiuntive: finché un intervento sistematico persiste la classe resta ricorrente anche con D sotto soglia, perché una soglia rispettata per accumulo di casi fra loro diversi non equivale a un fenomeno assestato.

### Garanzie di validità e affidabilità

- **V1 - Dichiarazione dell'ambiente.** Per ciascun modello: nome, versione, skill/prompt versionati e parametri di decodifica usati, con data.
- **V2 - Affidabilità inter-annotatore.** Un campione è codificato in cieco da un secondo occhio, con misura di accordo.
- **V3 - Controllo della vigilanza calante.** Un tratto dichiarato stabilizzato è ri-validato a freddo.
- **V4 - Baseline.** Un sotto-campione è trascritto in condizione di controllo (manuale, o HTR + manuale) per quantificare il guadagno.
- **V5 - Terminologia dell'evento.** A livello B si registra 'intervento' (scostamento dalla norma), non 'errore' oggettivo; a livello A l'errore paleografico resta oggettivo.
- **V6 - Non-delegabilità come esito valido.** I casi che eccedono la delega si marcano `non_delegabile`: risultati positivi che mappano il confine del metodo.
- **V7 - Controllo del non-determinismo del modello.** Il loop di ripetizioni e la forma di consenso quantificano la variabilità di ciascun modello, rendendola un dato dichiarato.

### Riproducibilità (FAIR)

Rilascio di skill (prompt incapsulati e versionati), schema del log, log popolato, norme, metrica e soglie; identificatori persistenti (DOI), licenze e metadati leggibili dalla macchina; immagini con segnature/rimandi se coperte da diritti; versionamento del protocollo con changelog.

**La bozza si conserva.** Dal 2026-12-13 ogni bozza entra in `bozze/` con la sua provenienza, che dichiara
fonte, modello nella forma esatta restituita dal servizio, versione del prompt e del protocollo, data e
impronta `sha256` del testo. L'impronta lega la dichiarazione a quei byte: una bozza modificata dopo la
registrazione viene intercettata. Senza la bozza conservata la misura di un lotto si può leggere nel log
ma non rifare, e il log stesso va compilato a mano invece di essere ricavato dal confronto.

> **Limite dichiarato: il lotto 1 non ha bozze.** Le dieci facciate del primo lotto sono state lavorate
> prima che la cartella esistesse, e le bozze delle cinque fonti non sono state conservate. La loro misura
> resta leggibile nel log e nelle note editoriali, ma **non è rifacibile da un terzo**: resta l'unico lotto
> in questa condizione, e il confronto fra fonti che lo riguarda si fonda sulla registrazione, non sul dato
> grezzo.

## 4. Il perimetro sperimentale: i testimoni e il loro stato

Il perimetro sperimentale di questo studio è volutamente ristretto. Il workflow è **progettato per essere applicato** a campioni di due manoscritti dell'archivio BCP, scelti per rappresentare un gradiente di complessità controllato e per verificare la trasferibilità del regime editoriale da un testimone all'altro. Lo stato di ciascuno è dichiarato qui di seguito e aggiornato a ogni versione del protocollo.

- **BCP, 2Qq A 31**, *Vita della ven. madre suor Benedetta Riggio*: testo regolare, caso di applicazione principale e sede della prima formalizzazione delle norme. **Stato: in applicazione.** Lotto 1 condotto sotto la v1.2, lotto 2 sotto la v1.3.
  - *Prima applicazione (agosto-settembre 2026), archiviata.* Tratto frontespizio-c. 36r, ai due livelli e con entrambi i modelli, sotto le versioni allora vigenti dei prompt. Dati conservati e citabili in `Archive/`. Prodotta sotto un regime editoriale anteriore alla *Nota al testo* 1.0: il livello B non è conforme alla norma vigente e i suoi eventi **non alimentano** la misura corrente.
  - *Applicazione corrente, sotto il protocollo v1.2 e la* Nota al testo *1.0.* **Lotto 1 chiuso il 5 dicembre 2026**: frontespizio-c. 5r, **dieci facciate ai due livelli**, cioè una finestra N completa. Verdetto di M4: **nessuna classe stabilizzata, a nessuno dei due livelli**; D = 70,2 al livello A e 23,2 al B. **Lotto 2 aperto** su `cc. 5v-10r`. Misure e verdetti in `docs/PARAMETRI.md`, eventi in `data/LOG_editoriale_AI.xlsx`.
- **BCP, 3Qq B 49**, *Giardino d'alcune relationi della vita della venerabile madre Anna di S. Agostino… tradotte dallo spagnuolo*, anonimo, ms. sec. XVII. Secondo testimone del medesimo corpus, materialmente e formalmente differenziato, impiegato come banco di trasferibilità delle norme emerse su A 31: non autografo ma **copia di una traduzione dallo spagnolo**, condizione che mette alla prova le norme su un testo di mano e di genesi diverse. Un'altra copia è conservata presso la BCRS con segnatura VI.A.20. **Stato: non ancora applicato.** Nessun dato su questo testimone è stato prodotto: il confronto A 31 → B 49 è previsto dal disegno sperimentale e non è stato eseguito.

- **Corpus di prova esterno**, testimoni eterogenei per mano, periodo e area linguistica, estranei al corpus su cui il protocollo è stato costruito. Servono a separare ciò che è norma del metodo da ciò che è abitudine di un singolo testimone: una norma formalizzata su A 31 e verificata soltanto su A 31 non è distinguibile da una descrizione di A 31. **Stato: individuato, non applicato.** L'identificazione dei testimoni e l'ampiezza del campione per ciascuno sono da fissare prima dell'esecuzione.

**Il campione è della misura, non della trascrizione.** Su A 31 la trascrizione procede in modo integrale, perché il testimone è anche la fonte del ground truth per l'addestramento. A essere campionata è la **misura a più fonti**, che è l'operazione costosa: ventotto facciate su centoquarantacinque, cioè un tratto iniziale di rodaggio e un tratto a regime, lavorate a cinque fonti per unità; il resto a fonte unica, dove il log continua a riempirsi e `D`, `θ`, `N` e M4 si calcolano identici. Ciò che si perde fuori dal campione sono le sole statistiche **fra** fonti, divergenza e indipendenza dei bias, e si dichiara.

Le **carte di prova del modello** si tengono fuori dal materiale di addestramento e sono trascritte dall'editore **senza bozza davanti**: chi corregge un testo vede meno di chi legge da zero, e un CER misurato su una pagina già abbozzata misura anche l'ancoraggio. Quali carte, e quando, lo decide l'editore in corso d'opera; la condizione vincolante è solo questa. L'estensione al resto del corpus omogeneo, tra cui *Il Castello dell'Anima* (2Qq E 29), gli *Effetti del divino amore* (2Qq F 25), il *Dialogo fra l'Anima e l'Angelo Custode* (3Qq B 151) e il quaderno a stratificazione genetica BCRS 3Qq D 69, è demandata a una fase successiva.

## 5. Ipotesi da verificare sui campioni

Questa sezione registra le **previsioni formulate prima dei dati**, non risultati già ottenuti: è la loro dichiarazione anticipata a renderle falsificabili. L'analisi del log sui campioni è disegnata per metterne alla prova tre, distinte per modello. Dove una previsione riguarda il confronto fra i due testimoni, la verifica resta subordinata all'applicazione su B 49, non ancora eseguita (§ 4).

Primo, nei tratti più regolari, segnatamente in A 31, ci si attende una riduzione rapida della ridondanza decisionale: abbreviazioni e oscillazioni già chiarite tendono a stabilizzarsi dopo poche iterazioni, riducendo l'intervento umano sistematico.

> **Esito sul lotto 1 (10 facciate, chiuso il 5 dicembre 2026): previsione non confermata.** Al termine di una finestra N completa **nessuna classe risulta stabilizzata**, a nessuno dei due livelli: la colonna `ESITO` del log porta `ricorrente` su 64 righe e `non_delegabile` su 11, nessuna `stabilizzato`. La densità resta a 70,2 interventi per mille parole al livello A e 23,2 al livello B, cioè un intervento editoriale ogni 22 parole e ogni 63. La riduzione, se avviene, richiede più di una finestra: il lotto 2 la rimette alla prova con due strumenti che il lotto 1 non aveva, il profilo del testimone e le regole ricavate dal log.

Secondo, dove il testo è strutturalmente più complesso, ci si attende che i modelli non "risolvano" l'ambiguità ma la segnalino. Questo comportamento è coerente con l'obiettivo del modello: l'AI non sostituisce il giudizio filologico, ma ne evidenzia i punti critici.

Terzo, nelle carte a stratificazione genetica ci si attende un punto di arresto osservabile: la norma editoriale non sarebbe più trasferibile perché il testo richiede interpretazione genetica. **La verifica è subordinata alla presenza di quelle carte, e A 31 potrebbe non portarne**: in dodici facciate validate sono comparsi due soli fenomeni genetici isolati, una rivergatura di lettera in situ e una cifra che ne corregge un'altra, e nessuna stratificazione. Il testimone su cui questa previsione si mette alla prova è semmai il quaderno `BCRS 3Qq D 69`, che il § 4 indica come stratificato. Il confronto A 31 → secondo testimone, quando sarà eseguito, misurerà quanto le norme formalizzate sul primo riducano l'intervento sul secondo; il confronto Gemini/Claude, già possibile sui dati di A 31, misura quanto il comportamento sia dipendente dal modello.

> **Esito sul confronto fra i modelli: la variabile decisiva non è K.** Il protocollo dichiara `K = 3` ripetizioni per controllare il non-determinismo. La misura mostra che due passate dello stesso modello che coincidono **valgono come una sola osservazione**, perché condividono il medesimo bias: la ridondanza interna a un modello non produce informazione. Ciò che la produce è l'**indipendenza dei bias fra le fonti**. Da qui un limite strutturale, non un difetto di esecuzione: **la collazione non può trovare gli errori concordi**, quelli su cui tutte le fonti sbagliano nella stessa direzione e sono i più pericolosi, perché nessun segnale li accompagna. Dal lotto 2 le fonti al livello A sono tre, e il protocollo registra questo limite invece di presumerlo risolto.

**Quarta ipotesi, dichiarata prima del lotto 2.** Il profilo del testimone, le abitudini della mano, con le loro attestazioni e i loro luoghi, dato ai prompt come terzo input, **abbassa D nelle classi che copre**, in primo luogo `maiuscola_minuscola_errata` (25,8 nel lotto 1) e `accentazione_errata` (9,3). Perché la verifica sia possibile il profilo contiene soltanto lotti chiusi e resta immutato per tutta la durata del lotto: un profilo che crescesse con le unità che deve misurare proverebbe se stesso. Se D non scende, lo strumento è sbagliato e lo si sa dopo un lotto invece che dopo venti.

## 6. Il guadagno rispetto ai protocolli tradizionali

Il guadagno principale del modello non consiste nell'eliminare il lavoro umano, ma nel ridistribuirlo. L'editore non ripete più continuamente le stesse decisioni, ma governa il sistema che le applica. Ciò comporta una riduzione del tempo di lavoro sulle decisioni ricorrenti, un aumento della tracciabilità del processo editoriale e la possibilità di trasferire il metodo a collaboratori o a nuovi corpora omogenei. Questo rende la trascrizione interpretativa praticabile su larga scala senza impoverimento.

## 7. LLM e HTR: due livelli diversi del processo editoriale

Il workflow qui proposto non sostituisce i sistemi HTR, ma si colloca a un livello differente. Se l'HTR risponde alla domanda *che cosa è scritto*, il modello editoriale AI-assistito risponde alla domanda *come deve essere scritto*. I due approcci sono complementari e integrabili.

La misura del lotto 1 permette di dire in che modo. I due strumenti **sbagliano in modo diverso**: un modello HTR addestrato sbaglia a livello di carattere, in forme implausibili e visibili; un LLM sbaglia a livello di parola, in forme plausibili, regolarizza `segne` in *segno*, `perficione` in *perfezione*, accenta `fu` in `fù`. Il secondo è il modo di sbagliare che questo protocollo intercetta peggio, perché è anche quello su cui le fonti concordano.

La divisione dei compiti che ne risulta è insieme metodologica ed economica. Il livello A, *che cosa è scritto*, è il luogo proprio di un modello addestrato sul testimone, e **le trascrizioni validate sotto questo protocollo ne sono il ground truth**: ogni facciata chiusa produce righe allineate all'immagine, e la misura dell'intervento editoriale dice quanto quel modello sia affidabile. Il livello B, *come deve essere scritto*, resta il luogo proprio di un LLM, perché applica una norma scritta a un testo già accertato, che è un compito di lingua e non di lettura.

Il protocollo non dipende da quale strumento produca la bozza del livello A: norma, log, misura e garanzie funzionano identici. Questa indipendenza è una condizione della sua riusabilità, non un dettaglio di implementazione, un workflow che richieda un servizio commerciale per essere eseguito non è riproducibile da un terzo né rieseguibile a distanza di anni.

## 8. Integrazione con AURORA

Questo lavoro costituisce una fase preliminare abilitante per il progetto AURORA, poiché stabilizza il passaggio critico dalla trascrizione diplomatica a quella interpretativa, rendendo possibile la codifica TEI multilivello e le analisi comparabili su larga scala.

## Conclusioni

Il lavoro mostra che la trascrizione interpretativa può essere trasformata da pratica tacita a processo controllato e sostenibile su corpora ampi, senza rinunciare alla responsabilità filologica. L'intelligenza artificiale, utilizzata come acceleratore sotto controllo umano, consente di affrontare la scala come problema scientifico e operativo, non come compromesso metodologico. Il contributo principale non è tecnologico, ma filologico: aver mostrato che la norma editoriale può essere resa operativa, verificabile e trasferibile, aprendo la strada a progetti di ampia dimensione senza perdita di rigore.
