# Note editoriali - BCP 2 Qq A 31

Documento di supporto alle trascrizioni `A31_diplomatica.md` (livello A) e `A31_interpretativa.md` (livello B). Raccoglie ciò che non appartiene al testo: provenienza, esiti validati unità per unità, regime applicato, decisioni interpretative, confronto fra i modelli.

---

## Indice

- [Provenienza e versioni](#provenienza-e-versioni)
- [Esiti validati, unità per unità](#esiti-validati-unità-per-unità)
- [Regime editoriale del livello B](#regime-editoriale-del-livello-b)
- [Registro delle decisioni interpretative (N7, N8)](#registro-delle-decisioni-interpretative-n7-n8)
- [Confronto dei modelli e non-determinismo (V7)](#confronto-dei-modelli-e-non-determinismo-v7)

---

## Provenienza e versioni

Nuova applicazione del protocollo **v1.2**, contatori di densità ripartiti da zero (la prima applicazione è in `Archive/`).

| | |
|---|---|
| Livello A, unità 1-4 | **Prompt A v1.4**, sessione del 2026-11-16 |
| Livello A, unità 5-6 | **Prompt A v1.5**, sessioni del 2026-12-04 |
| Livello B, unità 1-4 | **Prompt B v2.1**, regime della *Nota al testo* **1.0**, sessione del 2026-11-17 |
| Livello B, unità 5 | **Prompt B v2.2**, stesso regime, sessione del 2026-12-04 |
| Modelli, unità 1-4 | **Claude** `claude-opus-4-8` (Opus 4.8), passate in contesti indipendenti (sub-agenti), e **Gemini** Hydrogen Thinking |
| Modelli, unità 5-6 | **Claude** Opus 5 e **Gemini** Hydrogen Thinking, passate in chat indipendenti |
| Fonti, unità 6 | tre: Claude cieco (K = 2), Gemini cieco (K = 2), sessione primaria a contesto esteso |
| Loop | **K = 2** (pilota), scostamento tracciato dal K = 3 dichiarato |

Le versioni qui indicate sono quelle **con cui ciascun tratto è stato prodotto**. Le correzioni emerse dalle prime quattro unità — R6 sul confine di carta (**Prompt A v1.5**) e trattamento del richiamo al livello B (**Prompt B v2.2**) — valgono dall'unità 5. Non azzerano i contatori: la *Nota al testo* 1.0 e le nove classi non sono cambiate, quindi le unità restano comparabili dentro la stessa finestra di misura. La dichiarazione d'ambiente completa, prescritta dalla garanzia V1, è nel foglio PARAMETRI di `../LOG_editoriale_AI.xlsx`.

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
| livello B, unità 1-4 | **Claude** | passata Gemini tenuta a confronto |
| livello B, cc. 3v-4r | **consenso delle quattro passate** | il testo coincide parola per parola nei due modelli; all'editore sono rimasti soltanto i tre punti in cui il prompt non prescrive |

Letture fissate in validazione, unità 1-4: **Riata**, **Riglione**, «13 di maggio», «1534» (la cifra 4 corregge una 9 precedente), `Gio(uan)`, *fratre*, *faceua*.

Unità 5, fissate sull'originale: **`osserua(n)za`** (titulus sopra la vocale, non fine riga) · **`segne`** (forma medio-dialettale, non errore per *segno*) · **`mesa`** (scempia per geminata, oscillazione meridionale) · **`fu`** senza accento accanto a **`fù`** accentato nella stessa facciata, oscillazione che si conserva · **`Secolo`** maiuscolo · **`Santa Zia.`** col punto · richiami nella forma vergata, **`Rigl:`** e **`Monas:`**, non sciolti.

Unità 6, fissate sull'originale: **`Ignatio`** con *I*, non `Ygnatio` · **`Colleggio`** con geminata · **`perficione`** con ‑ci‑, non `perfetione` né `perfezione`: forma del testimone, come `segne` · **`fuor delli primi`**, non `furo` · **`le parenti`** con articolo femminile · **`à fondare, Colleggio`** con la virgola fra verbo e oggetto, anomala e conservata · **`la Beata Vergine`** e **`la uita`** minuscoli dopo virgola · **`un'altra`** con l'elisione vergata · **`essa compagnia`** minuscolo accanto a `Compagnia di Gesù` maiuscolo nella stessa unità.

## Regime editoriale del livello B

Normalizzata la sola veste grafica, secondo le nove classi `N1`–`N9` della [*Nota al testo*](../../docs/Nota_al_testo.md) 1.0, nell'ordine da essa fissato; **maiuscola reverenziale abolita**.

Conservati morfologia, lessico e le oscillazioni del testimone: `Immaculata`, l'alternanza `Giesù`/`Gesù`, `delli`, `dui`, `de' principali`, `avea`, `Giovan`, `suoro`, `doppo`, `fratre`, `monasterio`, `offizio` (non *ufficio*).

Al confine di carta **il richiamo cade sempre**. Quando la carta seguente riprende dal compimento di una parola spezzata, la parola si ricompone e si colloca nella carta in cui comincia (`Vin` + `cenzo` → *Vincenzo*). Quando invece il richiamo anticipa una parola che la carta seguente riporta intera (`Rigl:` → *Riglione*), non c'è nulla da ricomporre: il richiamo si elimina e basta. Il Prompt B v2.2 descrive solo il primo caso, e tutte e quattro le passate dell'unità 5 si sono fermate sul secondo.

## Registro delle decisioni interpretative (N7, N8)

Delle nove classi, sette sono verificabili contro la Nota da chiunque. Due no: `N7` (unione e separazione) e `N8` (maiuscole, nella parte che riguarda istituzioni e toponimi) comportano una decisione di **lettura**, non di grafia, e il testo normalizzato da solo le nasconderebbe. Sono elencate qui, e codificate in `../../tei/A31_interpretativa.xml` come `<div type="registro">`.

- **N7 · cc. 1v–2r** — `Vin` + richiamo `cenzo` + c. 2r `cenzo` → **Vincenzo** (ricomposizione al confine di carta).
- **N7 · cc. 2r–2v** — `Francesco la` + richiamo `Croce.` + c. 2v `Croce` → **Francesco La Croce** (ricomposizione; articolo del cognome a maiuscola).
- **N7 · c. 1v** — `o vero` → **overo** (univerbazione).
- **N7 · cc. 2r, 2v** — `gentil'uomo`/`gentiluomo` → **gentil uomo** (separazione; apocope *gentil* conservata).
- **N8 · c. 1r** — **San Giovanni del Riglione**: denominazione istituzionale individuata (= San Giovanni dell'Origlione), maiuscola; *monasterio* minuscolo.
- **N8 · più luoghi** — **Compagnia di Giesù / di Gesù**: istituzione individuata, maiuscola uniforme.
- **N8 · più luoghi** — **Immaculata Concezione**: specificazione individuante maiuscola; *monasterio* minuscolo.
- **N8 · frontespizio** — **Casa Professa**: nome proprio dell'istituzione gesuitica, maiuscola introdotta.
- **N7 · cc. 3v–4r** — `del` + richiamo `Rigl:` + c. 4r `Riglione` → **del Riglione**: il richiamo anticipa una parola intera, cade senza ricomposizione.
- **N8 · c. 4r** — **del Riglione**: toponimo che individua il monastero, maiuscola mantenuta.
- **N8 · c. 4r** — `Città di Palermo` → **città di Palermo**: il nome comune va minuscolo anche davanti al toponimo, per prescrizione esplicita della Nota.
- **N9 · cc. 3r–3v** — `e fu la prima abbadessa.` → **`e fu la prima abbadessa` / (c. 3v) `triennale.`**: il punto chiudeva una frase che proseguiva sulla carta seguente con il suo aggettivo.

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
