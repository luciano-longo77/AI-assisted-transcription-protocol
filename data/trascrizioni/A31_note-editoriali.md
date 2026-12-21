# Note editoriali - BCP 2 Qq A 31

Documento di supporto alle trascrizioni `A31_diplomatica.md` (livello A) e `A31_interpretativa.md` (livello B). Raccoglie ciò che non appartiene al testo: provenienza, esiti validati unità per unità, regime applicato, decisioni interpretative, confronto fra i modelli.

---

## Indice

- [Provenienza e versioni](#provenienza-e-versioni)
- [Esiti validati, unità per unità](#esiti-validati-unità-per-unità)
- [Apparato del livello A](#apparato-del-livello-a)
- [Regime editoriale del livello B](#regime-editoriale-del-livello-b)
- [Registro delle decisioni di lettura (N7, N8, N9)](#registro-delle-decisioni-di-lettura-n7-n8-n9)
- [Lotto 2: le decisioni dell'editore](#lotto-2-le-decisioni-delleditore)
- [Confronto dei modelli e non-determinismo (V7)](#confronto-dei-modelli-e-non-determinismo-v7)

---

## Provenienza e versioni

Nuova applicazione del protocollo **v1.2** per il lotto 1 e **v1.3** per il lotto 2, contatori di densità ripartiti da zero (la prima applicazione è in `Archive/`).

| | |
|---|---|
| Livello A, unità 1-4 | **Prompt A v1.4**, sessione del 2026-11-16 |
| Livello A, unità 5-6 | **Prompt A v1.5**, sessioni del 2026-12-04 |
| Livello A, unità 7 | **Prompt A v1.7**, sessione del 2026-12-05 |
| Livello B, unità 1-4 | **Prompt B v2.1**, regime della *Nota al testo* **1.0**, sessione del 2026-11-17 |
| Livello B, unità 5-6 | **Prompt B v2.2**, stesso regime, sessioni del 2026-12-04 e del 2026-12-05 |
| Livello B, unità 7 | **non eseguito.** Rinviato alla chiusura del tratto, da svolgere in una sola passata per fonte su tutte le unità arretrate; eseguito poi con il lotto 2, righe seguenti |
| Livello A, lotto 2 (unità 7-11, cc. 5v-10r) | **Prompt A v1.9**; le cc. 5v-6r ritrascritte, e le righe A-055…A-071 sotto v1.7 restano nello storico, fuori dalla misura |
| Livello B, lotto 2 | quattro passate cieche sotto **Prompt B v2.5**, due per modello, sulle dieci facciate; il testo dell'edizione è generato da `scripts/normalizza.py` e coincide con il testo B convalidato dall'editore il 2026-12-21 |
| Fonti, lotto 2 | livello A: Claude cieco (K = 2), Gemini cieco (K = 2), sessione primaria (K = 1); livello B: le quattro passate cieche |
| Modelli, lotto 2 | per Gemini si registra la sola famiglia, `gemini`, perché la versione non si può fissare dall'utente |
| Modelli, unità 1-4 | **Claude** `claude-opus-4-8` (Opus 4.8), passate in contesti indipendenti (sub-agenti), e **Gemini** Hydrogen Thinking |
| Modelli, unità 5-6 | **Claude** Opus 5 e **Gemini** Hydrogen Thinking, passate in chat indipendenti |
| Modelli, unità 7 | gli stessi dell'unità 6 |
| Fonti, unità 6 | tre: Claude cieco (K = 2), Gemini cieco (K = 2), sessione primaria a contesto esteso |
| Fonti, unità 7 | le stesse tre |
| Loop | **K = 2** (pilota), scostamento tracciato dal K = 3 dichiarato |

Le versioni qui indicate sono quelle **con cui ciascun tratto è stato prodotto**. Le correzioni emerse dalle prime quattro unità — R6 sul confine di carta (**Prompt A v1.5**) e trattamento del richiamo al livello B (**Prompt B v2.2**) — valgono dall'unità 5. Non azzerano i contatori: la *Nota al testo* 1.0 e le nove classi non sono cambiate, quindi le unità restano comparabili dentro la stessa finestra di misura. La dichiarazione d'ambiente completa, prescritta dalla garanzia V1, è nel foglio PARAMETRI di `../LOG_editoriale_AI.xlsx` per il lotto 1, e in `../PARAMETRI.csv` e `../../docs/PARAMETRI.md` dal lotto 2. I prompt del lotto 2 sono cambiati a lotto aperto, v1.8/v2.4 il 12 dicembre e v1.9/v2.5 il 13, e il lotto è dichiarato eseguito sotto v1.9 e v2.5 (decisione D2 dell'editore, 2026-12-19).

## Esiti validati, unità per unità

Quale lezione l'editore ha accolto, e perché.

| Unità | Esito validato | Motivo |
|---|---|---|
| frontespizio | **Claude** | passata A validata senza correzioni di fondo |
| c. 1r | **Claude** | passata A validata senza correzioni di fondo |
| cc. 1v-2r | **Gemini** | su questa unità Gemini non ha richiesto correzioni; Claude aveva più errori di maiuscola e accento |
| cc. 2v-3r | **Gemini** | più fedele su maiuscole e accenti, coerente con cc. 1v-2r, con due letture riprese da Claude: `Gio(uan)` (non `Gio(vanni)`) e `di` nei due «di/dà» |
| cc. 3v-4r | **nessun modello** | l'esito non coincide con nessuna delle quattro passate: in tre righe su trentasei nessuna era corretta, e la lezione giusta, dove c'era, stava ogni volta in una passata diversa |
| cc. 4v-5r | **nessuna fonte** | di nuovo l'esito non coincide con nessuna passata: in due righe su trentasei nessuna delle cinque aveva ragione, e in una la lezione giusta stava solo nella sessione primaria |
| cc. 5v-6r | **nessuna fonte** | quinta volta di fila. La passata più vicina al testo validato, la primaria, se ne discosta in cinque luoghi; in quattro righe nessuna delle cinque aveva ragione, e sono le stesse quattro in cui sbaglia la primaria |
| livello B, unità 1-4 | **Claude** | passata Gemini tenuta a confronto |
| livello B, cc. 3v-4r | **consenso delle quattro passate** | il testo coincide parola per parola nei due modelli; all'editore sono rimasti soltanto i tre punti in cui il prompt non prescrive |
| livello B, cc. 4v-5r | **nessuna fonte** | sei punti contesi e sei soluzioni prese da passate diverse: il marcatore iniziale, le virgole del testimone, `vergine e martire` e il confine di carta da Claude; `padri Predicatori` e la virgola di `santo Ignazio` da Gemini; `colleggio e casa` da Claude K2 e Gemini K2; `perficione` dalla sola Claude K1 |

Letture fissate in validazione, unità 1-4: **Riata**, **Riglione**, «13 di maggio», «1534» (la cifra 4 corregge una 9 precedente), `Gio(uan)`, *fratre*, *faceua*.

Unità 5, fissate sull'originale: **`osserua(n)za`** (titulus sopra la vocale, non fine riga) · **`segne`** (forma medio-dialettale, non errore per *segno*) · **`mesa`** (scempia per geminata, oscillazione meridionale) · **`fu`** senza accento accanto a **`fù`** accentato nella stessa facciata, oscillazione che si conserva · **`Secolo`** maiuscolo · **`Santa Zia.`** col punto · richiami nella forma vergata, **`Rigl:`** e **`Monas:`**, non sciolti.

Unità 6, fissate sull'originale: **`Ignatio`** con *I*, non `Ygnatio` · **`Colleggio`** con geminata · **`perficione`** con ‑ci‑, non `perfetione` né `perfezione`: forma del testimone, come `segne` · **`fuor delli primi`**, non `furo` · **`le parenti`** con articolo femminile · **`à fondare, Colleggio`** con la virgola fra verbo e oggetto, anomala e conservata · **`la Beata Vergine`** e **`la uita`** minuscoli dopo virgola · **`un'altra`** con l'elisione vergata · **`essa compagnia`** minuscolo accanto a `Compagnia di Gesù` maiuscolo nella stessa unità.

Unità 7, fissate sull'originale: **`sì ben`** e **`Fù delle prime`** con la maiuscola dopo il punto di `Santità.`, due luoghi in cui tutte e cinque le passate sbagliavano · **`dà Dio`** · **`da tutte`**, non `di` · **`perfettione;`** col punto e virgola · **`l'exercitij`** con la *x*, latinismo grafico come `exortattioni` · **`minarse`** con ‑se, forma del testimone che il livello B non potrà regolarizzare perché cambierebbe la morfologia · **`mortificattione`** e **`ammirattione`** con le geminate · **`mà pregò`** · **`acciochè`** con l'accento grave · richiamo **`Bene=`** col segno di continuazione.

**Lotto 2, cc. 5v-10r.** Dal lotto 2 la validazione si conduce sulla matrice di collazione, e non annotando una passata: l'esito non si attribuisce a una fonte. L'editore valida il testo sull'originale, poi convalida per eccezioni la classe di ogni punto in cui una fonte se ne scosta. Al livello A i punti sono 156 (245 eventi), 86 verificati uno per uno e 70 accettati in blocco; al livello B 70 (118 eventi), 15 verificati e 55 accettati in blocco. Il testo B di riferimento è stato deciso sull'immagine in 21 luoghi (`../../carte/A31/livello-B/B-lotto-2-da-convalidare.md`), quattro dei quali hanno cambiato il riferimento: «ritirò», «1555. Sotto», «1576, essendo», «42,». Le decisioni sono nella sezione *Lotto 2: le decisioni dell'editore*.

## Apparato del livello A

Osservazioni sul testo diplomatico, uscite dal file di trascrizione perché non sono testo. Carta per carta.

**Frontespizio** — «da» = «di» con la ‑i rivergata in ‑a (riscrittura in situ, non cassatura). · **Fuori dal testo**, mano posteriore, non inclusa nell'edizione: nota di possesso «Ex Libris Sebastiani Basso», «N.° 10», timbro «IV».

**c. 1r** — «1534» — la cifra «4» corregge una «9» precedente (non 1539).

**cc. 3v-4r** — «osserua(n)za» — abbreviazione per titulus, svolazzo sopra la vocale. · «segne» — forma medio-dialettale, non errore per *segno*. · «mesa» — scempia per geminata, oscillazione meridionale. · «fu sempre diuotissima» senza accento, accanto a «fù mesa» accentato nella stessa facciata: l'oscillazione si conserva. · L'iniziale del toponimo è **R** (verificata sull'originale).

**cc. 4v-5r** — **Richiamo di parola intera.** Il *custos* di c. 4v porta «Gesù», parola non spezzata, e c. 5r riprende con «Gesù,». La carta precedente chiude su «di» e il nesso è dunque «di Gesù»: il richiamo anticipa l'intera parola seguente, non il compimento di un troncone, e la parola risulta scritta due volte. È un comportamento distinto dal richiamo di c. 1v (`<richiamo: cenzo>`, compimento di «Vin») e da quello di c. 3v (`<richiamo: Rigl:>`, abbreviazione del compimento). A livello A si conservano entrambe le occorrenze; a livello B il richiamo cade e «Gesù» resta una sola volta. · «fer / rero» — il cognome di san Vincenzo Ferrer è spezzato a fine riga e la prima sillaba è minuscola. · «à fondare, Colleggio e Casa» — virgola fra verbo e oggetto, anomala e conservata. · «essa compagnia» minuscolo a c. 5r accanto a «Compagnia di Gesù» maiuscolo a c. 4v: oscillazione nella medesima unità, conservata come «fu»/«fù» a cc. 3v-4r. · «Ignatio» con *I*, non «Ygnatio» (verificato sull'originale). · «Colleggio» con geminata; «perficione» con ‑ci‑, non «perfetione» né «perfezione» (verificati sull'originale): forma del testimone, come «segne». · «fuor delli primi», non «furo»; «le parenti» con articolo femminile. · Latinismi grafici conservati: «instituto», «concurso», «commune», «exortattioni», «aggiutare».

**cc. 5v-6r** — **Il segno di a capo.** Questa mano segna con «=» la parola spezzata a fine riga: otto occorrenze nell'unità, nessuna nelle sei precedenti, dove il fenomeno era presente ma non era stato riconosciuto come segno. A fine riga la trascrizione lo rende con la barra attaccata e il TEI con `lb break="no"`; dentro il richiamo, dove non c'è cambio di riga che possa sostituirlo, resta vergato: `Bene=`. · **Richiami.** `disse` fra c. 5v e c. 6r è anticipazione piena di parola intera, come `Gesù`: la parola è scritta due volte e al livello A si conservano entrambe le occorrenze. Lo stesso vale ora per `Madre` fra c. 5r e c. 5v, che l'unità 6 aveva dovuto lasciare non classificato. `Bene=` resta non classificato finché la c. 6v non è trascritta. · «Iuenale Botero» — nome del gesuita, con *I* iniziale. · «Exaudilla Dio» — forma verbale con pronome enclitico, conservata. · Latinismi grafici conservati: «exercitij», «exa/minarse». · Nessuna abbreviazione, nessun titulus, nessun fenomeno genetico in tutta l'unità: è il primo tratto del testimone che ne sia privo.

## Regime editoriale del livello B

Normalizzata la sola veste grafica, secondo le nove classi `N1`–`N9` della [*Nota al testo*](../../docs/Nota_al_testo.md) 1.0, nell'ordine da essa fissato; **maiuscola reverenziale abolita**.

Conservati morfologia, lessico e le oscillazioni del testimone: `Immaculata`, l'alternanza `Giesù`/`Gesù`, `delli`, `dui`, `de' principali`, `avea`, `Giovan`, `suoro`, `doppo`, `fratre`, `monasterio`, `offizio` (non *ufficio*), `colleggio`, `perficione`.

Al confine di carta **il richiamo cade sempre**. Quando la carta seguente riprende dal compimento di una parola spezzata, la parola si ricompone e si colloca nella carta in cui comincia (`Vin` + `cenzo` → *Vincenzo*). Quando invece il richiamo anticipa una parola che la carta seguente riporta intera (`Rigl:` → *Riglione*), non c'è nulla da ricomporre: il richiamo si elimina e basta. Il Prompt B v2.2 descrive solo il primo caso, e tutte e quattro le passate dell'unità 5 si sono fermate sul secondo.

Quando la parola risulta scritta **due volte** — nel richiamo e nel corpo della carta seguente — la norma deve dire anche quale delle due è testo. Il richiamo è nota di servizio del copista: la parola che resta è quella del corpo scritto, che sta sulla carta seguente, e il **marcatore di carta la precede** («essa Compagnia di **/ (c. 5r)** Gesù», non «essa Compagnia di Gesù, **/ (c. 5r)**»). Il Prompt B v2.2 non lo diceva, e all'unità 6 Gemini ha invertito testo e nota di servizio; la regola è ora scritta nel **Prompt B v2.3**, § 2, 6° N7.

## Registro delle decisioni di lettura (N7, N8, N9)

Delle nove classi, sei si **rigenerano** dal diplomatico applicando la Nota, `N1` (abbreviazioni), `N2` (u/v, i/j),
`N3` (*h* etimologica), `N4` (nessi latinizzanti), `N5` (`et`) e `N6` (accenti): chi ha i due testi può rifarle e
controllarle, e non si registrano. Tre no. `N7` (unione e separazione), `N8` (maiuscole di istituzioni e toponimi) e
`N9` (punteggiatura nei luoghi in cui il segno decide il senso) comportano una decisione di **lettura**, non di
grafia, e dal testo normalizzato non si risale a ciò che l'editore ha deciso: si registrano qui una per una, perché
altrimenti sparirebbero. È il criterio di reversibilità applicato all'apparato — si scrive ciò che non è rigenerabile.

Nel lotto 2 anche `N6` richiede quattro decisioni di lettura, dove l'accento distingue due parole e la forma
vergata non basta a scegliere: `si` → *sì* (c. 5v), `ne` → *né* e `se` → *sé* (c. 6v), `ritiro` → *ritirò* (c. 8r).

Le voci segnate *(verifica documentaria)* sono le **sole che restino aperte**: identificare un'istituzione o un
toponimo richiede riscontri fuori dal testo. Tutte le altre sono decise, e il diplomatico le documenta.

- **N7 · cc. 1v–2r** — `Vin` + richiamo `cenzo` + c. 2r `cenzo` → **Vincenzo** (ricomposizione al confine di carta).
- **N7 · cc. 2r–2v** — `Francesco la` + richiamo `Croce.` + c. 2v `Croce` → **Francesco La Croce** (ricomposizione; articolo del cognome a maiuscola).
- **N7 · c. 1v** — `o vero` → **overo** (univerbazione).
- **N7 · cc. 2r, 2v** — `gentil'uomo`/`gentiluomo` → **gentil uomo** (separazione; apocope *gentil* conservata).
- **N8 · c. 1r** — **San Giovanni del Riglione**: denominazione istituzionale individuata (= San Giovanni dell'Origlione), maiuscola; *monasterio* minuscolo. *(verifica documentaria)*
- **N8 · più luoghi** — **Compagnia di Giesù / di Gesù**: istituzione individuata, maiuscola uniforme. *(verifica documentaria)*
- **N8 · più luoghi** — **Immaculata Concezione**: specificazione individuante maiuscola; *monasterio* minuscolo. *(verifica documentaria)*
- **N8 · frontespizio** — **Casa Professa**: nome proprio dell'istituzione gesuitica, maiuscola introdotta. *(verifica documentaria)*
- **N7 · cc. 3v–4r** — `del` + richiamo `Rigl:` + c. 4r `Riglione` → **del Riglione**: il richiamo anticipa una parola intera, cade senza ricomposizione.
- **N8 · c. 4r** — **del Riglione**: toponimo che individua il monastero, maiuscola mantenuta. *(verifica documentaria)*
- **N8 · c. 4r** — `Città di Palermo` → **città di Palermo**: il nome comune va minuscolo anche davanti al toponimo, per prescrizione esplicita della Nota.
- **N7 · cc. 4r–4v** — `nel` + richiamo `Monas:` + c. 4v `Monasterio` → **nel monasterio**: richiamo abbreviato che anticipa una parola intera, cade senza ricomposizione.
- **N7 · cc. 4v–5r** — `di` + richiamo `Gesù` + c. 5r `Gesù` → **di / (c. 5r) Gesù**: il richiamo cade e resta la parola del corpo scritto, sulla carta seguente; il marcatore di carta la precede.
- **N8 · c. 4v** — **Santa Caterina** maiuscola come specificazione che individua il monastero; *vergine e martire* minuscoli, appellativi che qualificano la santa e non l'istituzione.
- **N8 · c. 4v** — **padri Predicatori**: nome comune minuscolo, specificazione individuante maiuscola, come *monasterio della Concezione*. *(verifica documentaria)*
- **N8 · c. 5r** — `Colleggio e Casa` → **colleggio e casa**: nomi comuni di istituzione non individuata, per elenco esplicito della Nota.
- **N9 · c. 4v** — `santo Ignazio capo e fondatore` → **`santo Ignazio, capo e fondatore`**: virgola introdotta davanti all'apposizione, assente nel testimone, accolta in validazione.
- **N9 · cc. 3r–3v** — `e fu la prima abbadessa.` → **`e fu la prima abbadessa` / (c. 3v) `triennale.`**: il punto chiudeva una frase che proseguiva sulla carta seguente con il suo aggettivo.

**Dal lotto 2 le decisioni di lettura stanno in `decisioni/A31/`**, un file per carta, ancorate alla riga e alla parola, e l'edizione le applica nella generazione. Sono 59 in 17 carte: 33 di maiuscola (N8), 22 di punteggiatura (N9), 4 di accento (N6). Ciascuna porta la classe e una nota che dice che cosa il motore renderebbe senza di lei. Alla prima stesura erano 67; ne sono state tolte 8, che il motore rende già da sé quando le altre sono al loro posto. L'elenco qui sopra resta il registro del lotto 1.

## Lotto 2: le decisioni dell'editore

Le decisioni prese sul lotto 2, cc. 5v-10r, che cambiano la lettura del testo o il modo di trascriverlo. Le quattro decisioni di regime stanno in `decisioni/A31/regime.json`, ciascuna con data, motivazione, esempi e fonte.

**Lo scioglimento e il siglum (R1).** Al livello A le quattro passate cieche del lotto 2, su due modelli, sciolgono fra parentesi tonde la parola a cui mancano lettere interne, mentre le dieci facciate del lotto 1 non portano nessuna parentesi. L'editore ne fa la regola del lotto: si scioglie la contrazione, `P(ad)re`, `P(ad)ri`, `Pal(er)mo`, `Sig(no)re`, e si conserva il siglum, il segno convenzionale che sta per sé, `S.`, anche dove le due forme stanno nella stessa riga (c. 9v r. 10: `dell'ordine del P(ad)re S. Bene=`). Il lotto 1 resta com'è, e la differenza è dichiarata. Le conseguenze sui prodotti sono tre. Le carte del lotto 2 portano la forma sciolta, e la forma vergata di quelle abbreviazioni non è nel repository; nel TEI diplomatico gli scioglimenti sono `expan` con `ex`, senza `abbr`. Al livello B la Nota al testo vale invariata, e N1 dà *padre*, *padri*, *Palermo*, *Signore* e *san* davanti al nome del santo. Il siglum delle cc. 5v-10r resta `S.` anche nella diplomatica, per decisione dell'editore del 2026-12-21: il markdown e il TEI diplomatico lo rendono come sta nelle carte, mentre quelli del lotto 1 continuano a scioglierlo. Sul piano della misura lo scioglimento fra tonde è un intervento sistematico nuovo: per questo il lotto 2 si chiude come lotto di ricalibrazione, e il confronto con il lotto 1 si fa per classe, escluso lo scioglimento (decisione D1, 2026-12-19).

**Il richiamo (R2 e R3).** Il segno `=` dentro il richiamo appartiene al richiamo: al livello A si trascrive nella forma vergata, `<richiamo: Bene=>`, e al livello B cade con il richiamo. Della parola vergata due volte, nel richiamo e in testa alla carta seguente, il livello B tiene quella del corpo scritto, e il marcatore di carta la precede: *Esaudilla Dio* `/ (c. 6v)` *benedetto*. Il Prompt B v2.5 stampava in quel luogo *Exaudilla Dio* `/ (c. 6v)` *Benedetto*, contro N4 e N8, e le passate copiavano l'esempio; la v2.6 lo corregge.

**La punteggiatura nella collazione (R4).** Fra i modelli la divergenza del livello B è quasi tutta punteggiatura, e N9 è la sola classe per cui il Prompt B dà soltanto un criterio. La collazione applica perciò il criterio N9 della Nota al testo, che nessuna maggioranza di fonti sostituisce: i 49 luoghi in cui Claude aggiunge virgole di struttura restano fuori, e i punti fermi del testimone restano punti fermi dove il periodo si chiude.

**ritirò (c. 8r r. 4).** Il diplomatico ha `si ritiro in camera sola`, senza accento, contro `pigliò`, `pregò`, `recusò`, `auuisò`, `andò`, `testò`, `leuò`, `ritrouò` accentati nello stesso lotto. Il riferimento del livello B portava *ritiro*; Claude e Gemini, concordi, *ritirò*. L'editore accoglie *ritirò*, passato remoto accentato per N6 come gli altri della mano. La scelta è una decisione di lettura, `decisioni/A31/008r.json`, che vale per quel luogo solo: una voce del lessico varrebbe per ogni occorrenza di `ritiro`, e il lessico è congelato per tutto il lotto 3.

**Iuenale (c. 5v).** Il nome del gesuita, «il padre Iuenale Botero», è attestato così in tutte e cinque le passate del livello A. Al livello B tre passate su quattro lo rendono *Iuvenale*, emendando verso il latino *Iuvenalis*; solo la prima passata di Claude si ferma e lo segnala come non delegabile. L'editore conserva *Iuenale*: il nome resta come nel manoscritto, e *Iuvenale* è un'integrazione. Nella convalida del livello B i due punti passano da `grafia_errata` a `normalizzazione_indebita`. Con un consenso a maggioranza la forma integrata sarebbe entrata nel testo tre a uno.

**1555, 1576 e 42 (cc. 9v-10r).** I tre luoghi chiudono un numero con il punto, e le passate del livello B, concordi, li rendono con la virgola. L'editore li decide sul periodo intero.
- `1555. sotto` (c. 9v r. 16): resta il punto fermo, *1555. Sotto*, perché lì il periodo cambia soggetto, e la maiuscola segue per N8.
- `1576. essendo` (c. 10r r. 17): *1576, essendo*. Il periodo prosegue a c. 10v con la principale «Venne à fondare», e il punto è quello della cifra; la decisione del 2026-12-14, che lo teneva punto fermo, è rivista. La data stessa è fissata per via interna: la sessione primaria leggeva `1556`, le quattro cieche `1576`, e la c. 10v dice che Benedetta entrò al Riglione a ventuno anni e vi stette altri ventuno; con la professione del 1555 e i quarantadue anni della riga la data è 1576.
- `anni 42.` (c. 10r, ultima riga prima del richiamo `hauen=`): *42,*, per la stessa ragione.

**Le decisioni di lettura.** Dove il testo B convalidato decide ciò che le nove classi non decidono da sole, la decisione è scritta in `decisioni/A31/`: 59 decisioni in 17 carte. Sono queste, con le decisioni di regime, a rendere l'edizione identica al testo convalidato; la generazione si ferma su una parola o un segno di differenza.

## Confronto dei modelli e non-determinismo (V7)

Misura della variabilità a **K = 2**, livello B: le due passate **Claude** coincidono al 100%; le due passate **Gemini** coincidono, salvo una parola nella motivazione del registro.

Fra **Claude validato** e **Gemini**: testo di fondo concorde, **16 differenze**, di cui circa dieci di sola punteggiatura (Gemini preferisce il punto e virgola). Scostamenti sostanziali di Gemini rispetto all'esito: `o vero` non univerbato, `gentiluomo` univerbato, `san Giovanni` minuscolo, `Francesco la / Croce` con la ricomposizione mancata al confine di carta. Tutti corretti nell'esito validato e registrati nel log (`B-001`–`B-006`).

### Livello A, unità cc. 3v-4r

Prima misura di variabilità al **livello A**, su 36 righe di testo.

| | righe divergenti fra le proprie due passate | scostamenti dall'esito validato |
|---|---|---|
| **Claude** | 16 | K1: 13 · K2: 11 |
| **Gemini** | 9 | K1: 11 · K2: 12 |

**Gemini è quasi il doppio più stabile di Claude nella lettura dall'immagine, ma in accuratezza i due si equivalgono.** Stabilità e accuratezza non si implicano, e la stessa unità lo mostra in un colpo solo. Al livello B, sulle unità 1-4, il rapporto era rovesciato: Claude ripeteva identico al 100%.

Il dato che pesa di più riguarda il consenso:

- in **16 righe su 36** la lezione di maggioranza era sbagliata;
- in **3 righe nessuna** delle quattro passate aveva ragione — il richiamo, `segne` con `Santità`, e `fu` senza accento;
- in **5 righe** aveva ragione una sola passata, e ogni volta una diversa: `Santa Zia.` e `Riglione.` solo Claude K1, `Secolo` e `mesa` solo Claude K2, `Monas:` solo Gemini K2.

Una forma di consenso a maggioranza avrebbe prodotto un testo sbagliato in almeno otto punti. È la verifica sul campo della scelta di un **K pari**, in cui nessuna lezione viene accolta per voto.

### Due meccanismi d'errore distinti

L'oscillazione paleografica si segnala da sé: l'iniziale del toponimo cambia a ogni passata — sesta variante registrata — e chiunque si insospettisce.

La **regolarizzazione verso il previsto** no. `fù` per `fu` lo fanno tutte e quattro le passate dei due modelli; `segno` per `segne` lo fa Gemini stabilmente, due volte su due. In entrambi i casi il modello non è incerto: è sicuro, e completa la forma attesa. Nessun controllo di coerenza può intercettarli, perché l'errore è esattamente ciò su cui i modelli concordano.

È il senso preciso di **stabilità non è accuratezza**, già visibile nelle unità 1-4 con «Biata» per *Riata* e con l'iniziale di *Riglione*, che sopravvivono alla ripetizione e all'accordo fra i due modelli.

### Livello B, unità cc. 3v-4r

Quattro passate, 216 parole ciascuna.

| | divergenze | coincidenza |
|---|---|---|
| Gemini K1 vs Gemini K2 | 1 | 99,8% |
| Claude K1 vs Gemini K1 | 1 | 99,5% |
| Claude K1 vs Gemini K2 | 2 | 99,3% |
| Claude K2 vs Gemini K1 | 2 | 99,1% |
| Claude K2 vs Gemini K2 | 3 | 98,8% |
| Claude K1 vs Claude K2 | 3 | 98,6% |

**Tolti i tre punti in cui il prompt tace, le quattro passate producono un testo identico parola per parola.** E la coppia più divergente sono le due passate dello stesso modello: Claude concorda con Gemini più di quanto concordi con sé stesso.

Il confronto fra i due livelli sulla stessa unità è netto:

| | divergenza interna |
|---|---|
| livello A, lettura dall'immagine | Claude 16 righe su 36 · Gemini 9 su 36 |
| livello B, applicazione della norma | da 1 a 3 punti su 216 parole |

Le tre divergenze cadono tutte dove il Prompt B non prescrive: la virgola facoltativa di `molto devota, umile` (N9 la consente), il richiamo `Rigl:` — fermarsi o risolvere — e che fare del richiamo `Monas:` non risolto, su cui i quattro comportamenti sono quattro. Zero divergenze su tutto il resto: nove classi, ordine di applicazione, eccezione di lingua, criterio-limite.

**La variabilità al livello B non misura il modello: misura i buchi del prompt.** Dove la norma è scritta i modelli convergono al punto di essere indistinguibili; dove tace divergono anche da sé stessi.

Il controllo che più contava è passato quattro volte su quattro: `segne`, `mesa`, `tenino`, `doppo`, `monasterio` (non *monastero*), `avea` (non *aveva*), `etiam`, `infancia`, `obediente`, `giuochi`, `nelli`, `venerabil` sono arrivati intatti al testo di lettura. Nessuna modernizzazione silenziosa.

### Livello A, unità cc. 4v-5r

Cinque passate da **tre fonti**: Claude cieco (K = 2), Gemini cieco (K = 2) e la sessione primaria a contesto esteso. 36 righe, 194 parole.

| | righe divergenti fra le proprie passate | scostamenti dall'esito validato |
|---|---|---|
| **Claude** | **0** | K1: 6 · K2: 6 |
| **Gemini** | 3 | K1: 6 · K2: 5 |
| **sessione primaria** | — (passata unica) | 4, di cui uno è il solo marcatore di dubbio |

**Claude ha ripetuto identico, carattere per carattere, in due chat indipendenti**, e Gemini è scesa a 3 righe su 36 contro le 9 dell'unità 5. Entrambi i modelli, su questa unità, si sono comportati quasi deterministicamente. Il risultato non è rassicurante: le due passate coincidenti di Claude concordano anche su `Collegio`, `un altra` e `La` maiuscolo, cioè su tre dei suoi sei errori. **La coincidenza fra passate non è un indizio di correttezza, e il ramo "deterministico" del loop è quello in cui l'errore stabile passa in silenzio.**

Delle 11 righe non unanimi:

- in **2** nessuna delle cinque passate aveva ragione — i due punti sottodeterminati `fuor delli` e `le parenti`;
- in **1** la lezione giusta stava in una sola passata, la primaria: `à fondare, Colleggio`, dove la virgola era in Claude e la geminata in Gemini, ma nessuna delle due le aveva entrambe;
- in **2** la sessione primaria era l'unica in errore: `Ygnatio` per `Ignatio` e `essa Compagnia` per `essa compagnia`.

### L'inversione del bias e l'indipendenza delle fonti

I due errori esclusivi della sessione primaria hanno la stessa forma: **hanno prodotto più irregolarità di quanta ce ne sia sulla pagina.** È l'immagine speculare della regolarizzazione registrata nell'unità 5.

| | attesa | esito |
|---|---|---|
| sessione cieca | la lingua standard | `Collegio` per `Colleggio`, `un altra`, `perfezione` per `perficione` |
| sessione a contesto esteso | l'idioletto del testimone | `Ygnatio` per `Ignatio`, `Compagnia` per `compagnia` |

Il meccanismo è uno: **l'attesa che prevale sull'immagine.** Il contesto non lo elimina, ne inverte il verso. Ne segue che la sessione di addestramento primario non è un correttore delle passate cieche: è una terza fonte con un bias proprio e opposto, da dichiarare come parte in causa. Ha il minor numero di errori ed è la sola che abbia segnalato con `[?]` i due punti sottodeterminati; ed è anche la sola che le passate cieche abbiano dovuto correggere in due righe.

Questo cambia la lettura del consenso rispetto all'unità 5, e va detto con precisione. Su 11 righe non unanimi la maggioranza semplice delle cinque passate sarebbe stata **giusta in 8** e in **3 non si sarebbe formata affatto** (2 contro 2): nessuna lezione falsa, a differenza dell'unità 5, dove la maggioranza sbagliava in 16 righe su 36. La ragione non è il numero delle passate, è la direzione dei bias. Nell'unità 5 le due fonti regolarizzavano entrambe verso lo standard, i loro errori si allineavano e il voto li ratificava; nell'unità 6 la terza fonte sbaglia nel verso opposto, gli errori non si sommano più e il voto o risolve o si blocca.

**La variabile decisiva non è K, è l'indipendenza dei bias fra le fonti.** Ripetere lo stesso modello non aggiunge informazione — Claude K1 e K2 sono una sola osservazione ripetuta — mentre aggiungere una fonte che sbaglia in un'altra direzione ne aggiunge molta. E resta vero che il voto non ha prodotto il testo: le tre righe in cui si è bloccato sono esattamente quelle che hanno richiesto l'originale, e un pareggio non è un esito.

### Livello B, unità cc. 4v-5r

Quattro passate dalla diplomatica validata, 191 parole.

| | ClaudeB1 | ClaudeB2 | GeminiB1 | GeminiB2 |
|---|---|---|---|---|
| **ClaudeB1** | — | 2 · 98,95% | 18 · 90,77% | 14 · 92,02% |
| **ClaudeB2** | | — | 17 · 91,29% | 12 · 93,09% |
| **GeminiB1** | | | — | 5 · 97,05% |

Divergenza interna: **Claude 2, Gemini 5.** All'unità 5 era Claude 3 e Gemini 1; al livello A di questa stessa unità Claude 0 e Gemini 3. **Nessuna graduatoria di stabilità regge da un'unità all'altra:** la stabilità non è una proprietà del modello, e va misurata unità per unità invece di essere attribuita una volta per tutte.

Scostamenti dal testo validato: ClaudeB1 3, ClaudeB2 3, GeminiB2 11, GeminiB1 16. **Nessuna passata lo contiene.** È la quarta volta di fila — unità 5 livello A, unità 6 livello A, ora unità 6 livello B — e la prima in cui il testo nasce da sei fonti diverse per sei punti contesi.

### Che cosa misura la variabilità del livello B, rivisto

All'unità 5 le tre divergenze cadevano tutte dove il Prompt B **tace**. All'unità 6 cadono tutte dove il Prompt B **si contraddice o è ambiguo**, e non è la stessa cosa: una norma silenziosa lascia il modello senza risposta, una norma contraddittoria gliene offre due entrambe legittime. Si riparano in modi diversi — una lacuna si colma aggiungendo una regola, una contraddizione si chiude togliendo uno dei due enunciati — e la seconda è peggio, perché nasconde il difetto dietro un'apparenza di completezza.

I tre difetti trovati dall'unità 6, in ordine di gravità:

1. **Una contraddizione interna.** Il § 1 vieta l'emendamento che cambia la qualità di una vocale e «prevale su tutte»; la riga `ci` per `zi` della tabella N4 prescrive `perficione` → *perfezione*, che cambia `i` in `e`. Tre passate su quattro hanno seguito la tabella, una si è fermata riconoscendo il conflitto. L'esempio della tabella è il difetto e va sostituito nella v2.3 con uno che non cambi vocale (`devocione` → *devozione*).
2. **Una sotto-specificazione.** `Padri Predicatori` sta sia nell'elenco dei nomi comuni religiosi da minuscolare sia fra le denominazioni istituzionali individuate. Il **criterio** di N8 la risolve — «è la specificazione a individuare» — ma i due elenchi, letti da soli, no. Gemini ha applicato il criterio (`padri Predicatori`), Claude K1 l'elenco sbagliato e Claude K2 si è fermato.
3. **Una lacuna vera.** Il prompt dice che il richiamo cade, non dice quale delle due occorrenze sia testo quando la parola è scritta due volte. Gemini ha tenuto come parola il contenuto del richiamo, invertendo testo e nota di servizio.

E un rilievo sulla garanzia **V6**, che tratta la non-delegabilità come esito valido. L'unità 6 mostra che **l'arresto ha un costo, e che il costo dipende dalla norma, non dalla cautela del modello**. Le due passate Claude si sono fermate in due punti diversi: K1 su `perficione`, dove il § 1 del prompt e la tabella N4 si contraddicono davvero, e K2 su `Padri Predicatori`, dove il criterio di N8 — «è la specificazione a individuare» — decide. **Entrambi gli arresti erano autorizzati** dal § 6, punto 8, che copre il caso «in cui applicare una regola richieda di violarne un'altra»: il secondo è un conflitto *apparente*, perché i due elenchi di N8 sembravano contraddirsi mentre il criterio della classe lo risolveva. Il primo arresto ha fatto emergere un difetto, il secondo ha restituito all'editore un lavoro già fatto. La riparazione non sta dunque nel chiedere al modello meno prudenza, ma nel **rendere visibile il criterio dove gli elenchi lo nascondono**: il Prompt B v2.3 lo scrive in N8, aggiunge in § 6 la verifica della gerarchia prima dell'arresto, e riformula R10 di conseguenza.

Infine un dato che attraversa i due livelli. Lo stesso modello ha ridotto la geminata di `Colleggio` **due volte nella stessa unità**: al livello A leggendo dall'immagine (`A-044`) e al livello B applicando la norma (`B-012`), con due prompt diversi e in sessioni separate. Non è un errore di lettura né un errore di norma: è la stessa attesa che agisce due volte, su due compiti diversi, verso la stessa forma standard.

### Livello A, unità cc. 5v-6r

Cinque passate dalle stesse tre fonti dell'unità 6. 35 righe di testo e due richiami, 215 parole.

| | divergenza interna fra le proprie passate | scostamenti dal testo validato |
|---|---|---|
| **Claude** | 8 | K1: 26 · K2: 23 |
| **Gemini** | 13 | G1: 17 · G2: 14 |
| **sessione primaria** | — (passata unica) | 5 |

**Il numero della sessione primaria non è comparabile con gli altri, e va detto prima di leggerli.** Il testo validato è stato prodotto annotando la passata primaria: l'editore ha corretto ciò che vedeva su quel testo, mentre le altre quattro sono state confrontate meccanicamente con un testo ancorato a una di esse. I cinque luoghi misurano anche l'ancoraggio, non soltanto la qualità della lettura. Dal lotto seguente la validazione si conduce sulla matrice di collazione e non su una passata: è registrato in NORME_EMERGENTI.

Depurato di questo, il dato che resta è l'inversione della stabilità. All'unità 6 la divergenza interna era Claude 0 e Gemini 3; qui è Claude 8 e Gemini 13. **È la terza unità di fila in cui la graduatoria cambia**, e conferma quanto rilevato al livello B dell'unità 6: la stabilità non è una proprietà del modello.

#### Due errori che la collazione non può trovare

In due luoghi **tutte e cinque** le passate hanno sbagliato, e nessuna ha segnalato un dubbio.

| | tutte leggevano | è |
|---|---|---|
| c. 5v, r. 1 | `si ben` | **`sì ben`** |
| c. 5v, r. 8 | `fù delle prime` | **`Fù delle prime`** |

La collazione vede soltanto i disaccordi. Dove le fonti concordano nell'errore non produce alcun segnale, e il luogo attraversa la procedura senza nulla che lo distingua da un luogo corretto. **È il limite strutturale del metodo, non un difetto della sua esecuzione:** nessun numero di passate lo elimina, perché il consenso è precisamente ciò che il metodo misura. Lo trova soltanto l'originale.

Il rilievo va letto insieme al suo opposto, registrato all'unità 6: là la maggioranza non produsse alcuna lezione falsa, qui due ne produce. Fra le due unità non è cambiato il numero delle fonti né il loro bias, è cambiata la natura del luogo — un accento e una maiuscola di inizio periodo, cioè due tratti minimi che un lettore esperto integra senza accorgersene, e che un modello normalizza nella stessa direzione per la stessa ragione.

#### Il segno di a capo

Il riscontro dell'editore ha annotato `(trascrizione: =)` su otto fine-riga, ed erano esattamente gli otto in cui la parola è spezzata. Il dato che ne esce non riguarda l'unità 7 soltanto: **il segno di a capo di questa mano è «=»**, e il profilo del testimone non lo registrava.

La conseguenza immediata è sul richiamo. A fine riga il segno è sostituito dalla barra della trascrizione e dal `lb` del TEI; dentro `<richiamo: >` non c'è cambio di riga che possa sostituirlo, e il segno resta nella forma vergata: `Bene=`. **Nessuna delle quattro passate cieche lo aveva conservato** — due lo sopprimono, una lo legge come due punti, una lo stacca dalla parola — ma la lacuna è del Prompt A, che non lo prevede, non dei modelli.

### Lotto 2, cc. 5v-10r

**Livello A.** Cinque passate per unità: Claude e Gemini ciechi, due ciascuno, e la sessione primaria. Due passate cieche dello stesso modello, sulle dodici facciate delle unità `img012-017`, divergono in 37 luoghi per Claude e in 40 per Gemini: la coincidenza carattere per carattere delle due passate di Claude all'unità 6 era un fatto di quell'unità, non del modello. Fra i modelli ci sono diciassette luoghi di blocco, con le due passate di Claude da una parte e le due di Gemini dall'altra, sei dei quali sono lezioni vere: il secondo modello è la sola fonte che li veda. Su 124 luoghi di divergenza la sessione primaria sta sola contro le quattro cieche in 34, e dodici sono errori di lettura (`haueua` per `hauea` quattro volte, `hui` per `lui` due volte, `1556` per `1576`): il contesto esteso, che dà un vantaggio sulla norma, non ne dà sulla lettura. Lo scioglimento fra tonde sta nelle sole passate cieche, nove scioglimenti a passata; la primaria non ne porta.

| fonte | passate | CER | WER | D | intoccabili conservate |
|---|---|---|---|---|---|
| Gemini | 2 | 1,08% | 5,19% | 76,7 | 18 su 22 |
| Claude | 2 | 1,16% | 5,98% | 64,4 | 12 su 22 |
| primaria | 1 | 0,90% | 4,25% | 38,8 | 11 su 11 |

Gemini legge meglio di Claude per caratteri e per parole, e lascia più lavoro all'editore: CER e WER contano quanto la fonte ha letto male, D quanto lavoro editoriale resta. Nessuna fonte ammoderna di sua iniziativa. Rispetto al lotto 1, per classe e per modello, le maiuscole di Claude scendono da 21,7 a 5,7, unico punto in cui il profilo del testimone ha prodotto l'effetto atteso; gli accenti di Claude salgono da 3,1 a 24,6, per la passata che non ha trascritto nessun accento grave; per Gemini salgono tutte le classi principali.

**Livello B.** Quattro passate cieche sotto Prompt B v2.5. Le due passate dello stesso modello divergono in 5 luoghi per Gemini e in 16 per Claude, contro i 37 e 40 del livello A: l'instabilità del loop sta nella lettura dell'immagine, e al livello B, che legge un testo, `K = 2` misura quasi niente. Fra i modelli gli incroci danno da 51 a 59 luoghi, da 43 a 49 di sola punteggiatura; sulle altre classi i due modelli concordano quasi dappertutto. D sulle passate cieche vale 61,4 per Claude e 8,9 per Gemini, e la sola classe ricorrente è `punteggiatura_errata`, per le virgole di struttura che Claude aggiunge. Il caso *Iuenale*, emendato in *Iuvenale* da tre passate su quattro, mostra perché il consenso a maggioranza resta escluso.
