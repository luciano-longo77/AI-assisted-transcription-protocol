 # Parametri dichiarati a priori

**Protocollo:** v1.3 · **Parametri fissati il:** 2026-08-23 · **Stato:** attivo · **Ultima revisione redazionale:** 2026-12-21

> I valori di θ, N e K sono invariati dal 23 agosto 2026. Le revisioni successive a quella data riguardano gli strumenti dichiarati e la definizione operativa della metrica, non le soglie.

Questi parametri sono dichiarati **prima** dell'avvio della Fase 1 (verifica sulle immagini) e valgono per l'intero esperimento. La loro dichiarazione anticipata è una scelta metodologica: garantisce che le soglie non siano ritagliate a posteriori sui risultati. Ogni modifica successiva comporta un incremento di versione del protocollo, documentato nel [CHANGELOG](../CHANGELOG.md) con la motivazione.

---

## Indice

- [Valori](#valori)
- [Metrica](#metrica)
- [Ruolo del loop K](#ruolo-del-loop-k)
- [Modelli confrontati](#modelli-confrontati)
- [Dove sono registrati anche](#dove-sono-registrati-anche)
- [Regola di modifica](#regola-di-modifica)
- [Stato operativo](#stato-operativo)

---

## Valori

| Parametro | Valore | Definizione operativa |
|-----------|--------|-----------------------|
| **θ** (soglia) | 5 interventi / 1000 parole | Soglia di stabilizzazione: sotto questo valore la densità di intervento è considerata assestata. |
| **N** (finestra) | 10 facciate consecutive | Ampiezza su cui la densità deve restare ≤ θ perché una classe sia dichiarata stabilizzata. Si conta in facciate: due immagini contigue condividono una carta. |
| **K** (loop) | 3 ripetizioni per modello | Numero di esecuzioni della stessa unità per modello, per misurare il non-determinismo e prendere la forma di consenso. Valore **dichiarato** del protocollo: un'esecuzione che adotti un K diverso lo dichiara come scostamento tracciato (cfr. *Stato operativo*). |

## Metrica

Densità di intervento:

**D = interventi ÷ (parole / 1000)**

calcolata sul totale, per modello e per classe. Il denominatore (parole) è raccolto nel foglio `COPERTURA` del log.

**Il numeratore è l'intervento editoriale distinto, non l'evento registrato nel log.** Il log registra un
evento per modello: quando i due modelli sbagliano nello stesso punto ci sono due righe e un solo
intervento. Si deduplica per `LUOGO` + `TIPO_ERRORE` + `CORREZIONE_UMANA` e si somma il campo
`N_INTERVENTI`, che dice quante correzioni distinte una riga aggrega. I due campi sono stati introdotti
il 2026-12-05, a chiusura del lotto 1, perché senza di essi `D` è ambiguo e **M4 non è applicabile**: sul
lotto 1 le due letture divergono sensibilmente: livello A 54 eventi, 75 interventi, 68 su punti
distinti; livello B 21, 26, 22. Il formato dei due campi è in [`schema/data-dictionary.md`](../schema/data-dictionary.md).

**Dal lotto 2 il livello B non misura più la stessa grandezza.** Fino al lotto 1 il testo interpretativo
era prodotto da un modello, e `D` contava gli interventi dell'editore su quella normalizzazione: 22
interventi su punti distinti, `D` = 23,2. Dal 2026-12-13 il livello B lo genera
[`scripts/normalizza.py`](../scripts/normalizza.py), che è deterministico: non legge, quindi non commette
errori di lettura, e non ammoderna di nascosto, perché dichiara i luoghi che non sa decidere. Il numeratore
cambia natura: non sono più gli errori di una fonte, sono i **rinvii della norma all'editore**. Sulle
stesse dieci facciate il motore ne dichiara 38 su 979 parole, cioè 38,8 per mille, con **zero errori
ciechi**: nessun luogo in cui cambi una parola sbagliando senza segnalarlo. I due numeri, 23,2 e 38,8,
**non sono confrontabili**, e la serie del livello B riparte dal lotto 2. Il livello A non è toccato: lì
la fonte è ancora un modello e `D` significa quello che ha sempre significato.

Il log classifica ogni intervento con **`TIPO_ERRORE`**, che ne descrive il **modo di fallimento**: lettura errata, omissione o duplicazione di testo, scioglimento errato, normalizzazione mancata o indebita, stratificazione non segnalata, latino normalizzato, lacuna integrata. È su questo campo che si calcola la densità per classe.

Le nove classi di normalizzazione della [*Nota al testo*](Nota_al_testo.md), `N1` abbreviazioni, `N2` u/v e i/j, `N3` h etimologica, `N4` nessi latinizzanti, `N5` `et`, `N6` accenti e diacritici, `N7` unione e separazione, `N8` maiuscole, `N9` punteggiatura, sono il vocabolario con cui l'editore nomina e motiva l'intervento nel campo `DECISIONE_EDITORIALE`, non un asse della misura.

Una **classe** è **stabilizzata** quando **D ≤ θ per N facciate consecutive** senza intervento sistematico; altrimenti è ricorrente. La classe di riferimento è il valore di `TIPO_ERRORE`: la stabilizzazione si dichiara per tipo di errore e per modello, non sul solo totale, perché un tipo può essere assestato mentre un altro non lo è.

È **sistematico** l'intervento che ricorre nella finestra su più unità con la stessa causa e la stessa correzione; un'occorrenza isolata non lo è, quale che ne sia la gravità. Le due condizioni sono congiuntive: finché un intervento sistematico persiste, la classe resta ricorrente anche con D sotto soglia (protocollo, M4).

## Ruolo del loop K

In interfaccia chat la temperatura di decodifica spesso non è impostabile. Il controllo della variabilità (non-determinismo del modello) non è quindi affidato alla temperatura ma al **loop K**: K passate della stessa unità per modello, dalle quali si ricava la forma di consenso. K non elimina la variabilità: la rende **misurabile**.

**Il consenso richiede K dispari.** Con K = 3 la lezione di maggioranza è la forma di consenso e va in `FORMA_AI`; se le tre passate divergono tutte, consenso non c'è e il caso torna all'editore come `non_delegabile`. Con un **K pari** la maggioranza non esiste mai: le passate coincidono, e l'esecuzione è deterministica per quell'unità, oppure divergono, e ogni divergenza è `non_delegabile`. Un K pari misura dunque la stabilità senza delegare alcuna lezione a un voto, al prezzo di non sapere quale forma il modello preferisca.

In nessun caso il consenso misura l'accuratezza: passate concordi possono essere concordemente errate, e la forma accolta resta soggetta alla validazione umana.

**Che cosa ha misurato il lotto 1: K non è la variabile decisiva.** All'unità 6, livello A, le due passate
cieche di Claude sono risultate **identiche carattere per carattere, 36 righe su 36**, e concordi su tre
dei propri sei errori: una passata spesa per zero informazione, e il ramo «deterministico» del loop che
si rivela il ramo in cui l'errore stabile passa in silenzio. Nella stessa unità una terza fonte con bias
**opposto** ha cambiato il quadro: con due fonti dai bias allineati la maggioranza semplice sbagliava in
16 righe su 36 (unità 5), con tre fonti indipendenti non ha prodotto nessuna lezione falsa (8 giuste, 3
in pareggio). **L'unità 7 precisa il limite di questa affermazione.** Lì le due passate cieche di Claude divergono in 8 luoghi e quelle di Gemini in 13: la coincidenza dell'unità 6 non era una proprietà del modello ma un fatto di quell'unità, e non si può contare su di essa né in un senso né nell'altro. Quel che segue vale dunque per le passate che coincidono, non per il loop in generale. **Due passate dello stesso modello che coincidono valgono come una sola osservazione:**
quel che conta è l'indipendenza dei bias fra le fonti, non il numero delle ripetizioni. Il bias si
inverte con il contesto: la sessione cieca regolarizza verso la lingua standard, quella informata verso
l'idioletto del testimone, e il contesto non elimina il meccanismo, ne cambia il verso.

## Modelli confrontati

Gemini e Claude, ai livelli A (diplomatico) e B (interpretativo), con gli stessi prompt incapsulati come skill/Gem versionate, identiche a ogni esecuzione. Versioni correnti: **Prompt A v1.9, Prompt B v2.6**, sotto il **protocollo v1.3**. Il lotto 2 è stato eseguito sotto Prompt B v2.5; la v2.6, alla chiusura del lotto, corregge solo l'esempio del confine di c. 6v (riga 182), che stampava *Exaudilla Dio* `/ (c. 6v)` *Benedetto* contro N4 e N8, e le passate copiavano. Il pilota di novembre è stato eseguito sotto **Prompt A v1.4 e Prompt B v2.1**, superate dalle correzioni che il pilota stesso ha prodotto; le due coppie sono registrate distintamente nel foglio PARAMETRI del log (`Skill` e `Skill (correnti nel repo)`). La versione del prompt è **tenuta costante** dentro una stessa applicazione, così che l'unica differenza fra le esecuzioni confrontate sia il modello: il prompt è la variabile controllata dell'esperimento, il modello la variabile indipendente.

**Dal lotto 2 le fonti sono tre al livello A e due al livello B.** Alle due sessioni cieche per modello
si aggiunge la **sessione primaria a contesto esteso**, che ha in memoria il protocollo, le norme
emergenti e le unità precedenti. Concorre **come fonte, non come arbitro**: ha il bias opposto a quello
delle sessioni cieche, e dunque un'informazione propria, ma è anche la sessione che esegue la collazione.
Il conflitto di ruolo è dichiarato e il suo unico controllo è la validazione dell'editore sull'originale,
che resta la sola autorità sul testo. La via di miglioramento, quando serva una misura pubblicabile
dell'indipendenza, è sostituirla con un terzo fornitore.

Il livello B è governato dalla **[*Nota al testo*](Nota_al_testo.md) v1.0**, che è la norma editoriale dell'esperimento: il Prompt B non è una fonte autonoma ma la sua forma eseguibile, e in caso di divergenza prevale la Nota.

**Un cambio di regime editoriale è un cambio di strumento.** Comporta una nuova versione del prompt e l'azzeramento dei contatori di densità: una stabilizzazione acquisita sotto un regime precedente non è trasferibile al nuovo, perché non misurava gli stessi fenomeni.

**Non ogni nuova versione di un prompt è un cambio di regime.** Le correzioni del 17 novembre, del 2 dicembre e del 5 dicembre, R6 sul confine di carta (A v1.5), trattamento del richiamo al livello B (B v2.2), e poi i tre comportamenti del richiamo, il titulus, il divieto di normalizzazione del livello B al livello A, la prevalenza della prova del § 1 sugli esempi delle classi e la verifica della gerarchia prima dell'arresto (A v1.6, B v2.3), e il riconoscimento del comportamento del richiamo solo dal confronto con la carta seguente (A v1.7), non toccano la *Nota al testo* 1.0 né alcuna delle nove classi: descrivono meglio il testimone e rendono visibile una norma che c'era già, non cambiano ciò che si misura. I contatori **non** si azzerano e gli eventi del pilota restano comparabili con quelli delle unità successive. Resta vero il contrario per un cambio di norma, come quello che separa la prima applicazione dalla seconda. È la ragione per cui gli eventi della prima applicazione, prodotti sotto il Prompt B v1.2 che non conosceva le classi N3, N4 e N5 della Nota, restano in `Archive/` e non alimentano la misura della ripartenza.

**Per Gemini si registra solo la famiglia (deciso dall'editore, 2026-12-21).** L'interfaccia di Gemini ha cambiato nel tempo il modello sottostante, Gemini 3, poi Hydrogen, ora Neon, e la versione non si può fissare dall'utente. Il campo `modello` delle bozze Gemini registra dunque soltanto `gemini`, anche nelle bozze già registrate del testimone A31, ai livelli A e B, che portavano `gemini-3-pro` o `DA-CONFERMARE`; per Gemini la dichiarazione d'ambiente V1 resta incompleta sulla versione. La dichiarazione del lotto 1, Gemini Hydrogen Thinking, resta com'è stata scritta.

## Dove sono registrati anche

- Foglio `PARAMETRI` in `data/LOG_editoriale_AI_template.xlsx` (strumento vuoto); il log popolato della prima applicazione è in `Archive/`
- Foglio `PARAMETRI` in `data/LOG_editoriale_AI.xlsx`: **fermo al lotto 1**, con l'unità 7 sotto Prompt A v1.7 (2026-12-11). Il file è il registro compilato a mano fino ad allora e la fonte da cui `scripts/log_da_xlsx.py` rigenera e verifica `log/A31/storico/`; dal lotto 2 il log vive nei csv di `log/A31/`. Il foglio non si aggiorna, perché riscriverlo farebbe divergere lo storico dalla sua fonte. Per i parametri correnti fanno fede `data/PARAMETRI.csv` e questo documento.
- `schema/data-dictionary.md` (sezione PARAMETRI e Metrica)
- `Archive/.zenodo.json` (metadati di deposito della prima applicazione; il repository attivo non ha ancora metadati di deposito propri)

## Regola di modifica

I parametri sono **congelati**. Qualsiasi cambiamento di θ, N o K non è una modifica silenziosa: si apre una nuova versione del protocollo (es. v1.3), si annota nel CHANGELOG la motivazione e la data, e si dichiara da quale unità la nuova soglia si applica.

Le **versioni dei prompt e della Nota al testo non sono parametri**: si aggiornano senza aprire una versione del protocollo, ma ogni aggiornamento è datato qui e nel [CHANGELOG](../CHANGELOG.md), e comporta le conseguenze sui contatori dichiarate sopra.

**Un caso da tenere d'occhio.** Una correzione del Prompt A che introduca un **segno nuovo per i fenomeni
materiali** non descriverebbe meglio il testimone: cambierebbe ciò che la diplomatica registra, e sarebbe
dunque un cambio di regime con azzeramento dei contatori. È la ragione per cui la codifica TEI di un
tratto validato va fatta **prima** di aprire una finestra nuova: il TEI è l'ultimo consumatore in grado di
rivelare un fenomeno che la trascrizione non registra, e scoprirlo a finestra aperta costerebbe la misura.

## Stato operativo

**Prima applicazione (agosto-settembre 2026): archiviata.** L'applicazione su **BCP 2 Qq A 31**, tratto frontespizio-c. 36r, è stata condotta ai due livelli e con entrambi i modelli sotto le versioni allora vigenti dei prompt, e con **una passata per modello (K = 1)**. I suoi dati, log popolato, denominatori, norme emergenti, trascrizioni TEI, sono conservati e citabili in `Archive/`.

Quei dati **non alimentano la misura della nuova applicazione**. Il livello B è stato prodotto sotto un regime editoriale anteriore alla *Nota al testo* 1.0, che non conosceva le classi `N3`, `N4` e `N5`: non misurava gli stessi fenomeni, e una stabilizzazione acquisita allora non è trasferibile. I contatori di densità **ripartono da zero**; il livello A, che non normalizza, resta valido come trascrizione ma non come misura del regime corrente.

**Nuova applicazione: lotto 1 chiuso (2026-12-05).** Sotto il protocollo v1.2 e la *Nota al testo* 1.0 sono
state processate **6 unità digitali**, frontespizio e cc. 1r-5r, ai due livelli, per **10 facciate su 10
in A e in B**: la finestra N è chiusa e la misura è significativa. Sessioni: livello A il 2026-11-16 (unità
1-4) e il 2026-12-04 (unità 5-6); livello B il 2026-11-17, il 2026-12-04 e il 2026-12-05. Esiti validati e
committati in `data/trascrizioni/`, `tei/` e nel log popolato: **75 eventi** (54 A, 21 B). La dichiarazione
d'ambiente V1 è completa nel foglio PARAMETRI del log, e **spezzata per tratto** là dove la finestra copre
due versioni di Claude: `claude-opus-4-8` in sub-agenti per le unità 1-4, Opus 5 in chat indipendenti per
le unità 5-6; Gemini Hydrogen Thinking su tutto.

**Verdetto di M4 sul lotto 1: nessuna classe stabilizzata, a nessuno dei due livelli.** La colonna `ESITO`
porta `ricorrente` su 64 righe e `non_delegabile` su 11; nessuna `stabilizzato`.

| | parole | interventi su punti distinti | **D** | classi sopra θ |
|---|---|---|---|---|
| livello A | 969 | 68 | **70,2** | `maiuscola_minuscola_errata` 25,8 · `confusione_grafica` 12,4 · `accentazione_errata` 9,3 · `grafia_errata` 8,3 |
| livello B | 949 | 22 | **23,2** | `punteggiatura_errata` 7,4 |

Al livello B tutte le altre classi stanno sotto θ: con la sola condizione sulla densità il livello sarebbe
stato dichiarato stabilizzato mentre la lacuna sui richiami ricorreva nelle unità 5 e 6 con la stessa causa
e la stessa correzione, dunque **sistematica**. È la congiunzione delle due condizioni di M4 ad averlo
impedito, ed è la prova che la seconda condizione non è ornamentale. La classe `punteggiatura_errata` del
livello B è inoltre **sotto-registrata** per le unità 1-5 e il suo D va letto come limite inferiore: la
limitazione è dichiarata in [`schema/data-dictionary.md`](../schema/data-dictionary.md) e la rimisurazione
rientra in V3.

**Una conseguenza sull'architettura.** Un intervento editoriale ogni 22 parole al livello A, uno ogni 63 al
livello B. È la distinzione del § 7 del protocollo, *che cosa è scritto* contro *come deve essere scritto*,
diventata misura: **l'applicazione della norma è delegabile, la lettura dall'immagine no.** Nessun valore
di K la salva, perché all'unità 6 un modello ha ripetuto identico in due chat indipendenti e ha sbagliato
in sei righe su trentasei.

**Valore di K per la nuova applicazione.** **K = 3 resta il valore dichiarato** del protocollo. Ogni esecuzione che adotti un K diverso lo dichiara qui come **scostamento operativo tracciato**, con la sua motivazione e la sua estensione: è ciò che è stato fatto per il rodaggio di agosto, eseguito a K = 1, che ha lasciato non misurata la garanzia V7 sul tratto interessato.

**Pilota: K = 2, dichiarato prima dell'esecuzione.** Il pilota su **BCP 2 Qq A 31** è eseguito a **due passate per modello e per livello**. La scelta è motivata: due passate bastano a distinguere l'unità stabile dall'unità instabile, e quindi a produrre il dato di V7 che manca dal rodaggio, senza il costo di dodici output per unità. L'assenza di maggioranza è deliberata: il probe di agosto aveva mostrato che il consenso a maggioranza può accogliere un errore stabile, e a K = 2 nessuna lezione viene accolta per voto. Il valore applicato è registrato anche nel foglio PARAMETRI dello strumento di log, alla riga `K applicato`. Il K del tratto lungo è deciso sui risultati del pilota e dichiarato nel paragrafo seguente.

**Lotto 2 (unità 7-11, `cc. 5v-10r`): la procedura, dichiarata prima dell'esecuzione.**

- **Fonti.** Tre al livello A, cioè Claude cieco, Gemini cieco, sessione primaria a contesto esteso, e due al
  livello B. La motivazione è nel *Ruolo del loop K*: la variabile decisiva è l'indipendenza dei bias.
- **K = 2 per modello cieco**, su due chat indipendenti per modello, più la sessione primaria a K = 1:
  cinque passate per unità al livello A, quattro al livello B. Resta escluso ogni consenso a maggioranza.
- **Ampiezza del lotto: 5 unità digitali = 10 facciate = una finestra N.** La validazione resta per unità;
  il verdetto è per lotto: D per classe e per modello, applicazione di M4, compilazione di `ESITO`,
  aggiornamento del profilo del testimone, decisione sul lotto seguente.
- **Criteri di ricalibrazione**, al verificarsi dei quali il lotto si chiude in anticipo e si corregge la
  norma invece di proseguire la misura su un regime che si sa difettoso: (a) la D di una classe sale sopra
  il valore della finestra precedente; (b) compare un intervento sistematico nuovo; (c) la stessa causa
  produce due casi non delegabili.
- **Profilo del testimone.** Dal lotto 2 i prompt hanno un terzo input, `profili/BCP-2-Qq-A-31.md`:
  abitudini grafiche della mano, comportamento del richiamo, sistema abbreviativo, oscillazione degli
  accenti, nomi e toponimi fissati sull'originale, punti aperti. La norma generale si scrive una volta; il
  profilo è ciò che ricorre a ogni testimone, e sui 120 manoscritti del corpus è il pezzo che rende il
  lavoro successivo più rapido del precedente. **Ipotesi da verificare sul lotto 2:** il profilo abbassa D
  nelle classi che copre, cioè `maiuscola_minuscola_errata` e `accentazione_errata` in primo luogo, che sono
  le due peggiori del lotto 1 e le due le cui abitudini sono elencabili in anticipo.
- **Il profilo sta fermo per tutta la durata del lotto, e contiene solo lotti chiusi.** È la condizione
  perché l'ipotesi qui sopra sia verificabile: un profilo che cresca con le unità del lotto in corso
  misura se stesso, e un profilo che contenga letture di facciate non validate immette nel prompt un
  testo che nessuno ha controllato. Perciò il profilo dato ai prompt del lotto 2 è quello della finestra
  del lotto 1, frontespizio-c. 5r, e si aggiorna alla chiusura del lotto, non durante. Entrambe le
  violazioni erano presenti nel file il 2026-12-11 e sono state rimosse lo stesso giorno: attestazioni
  delle cc. 5v-6r fra i dati del profilo, e due letture delle cc. 6v e 7v prese dalle passate cieche del
  lotto 2.
- **Il lessico sta fermo come il profilo, e per la stessa ragione.** `norma/A31-lessico.json` ha per il
  livello B il ruolo che il profilo ha per il livello A: è ciò che il motore sa del testimone prima di
  leggere il lotto. Un lessico che impari dalle facciate del lotto in corso misura se stesso. La versione
  che vale per tutto il lotto 3 è quella imparata alla chiusura del lotto 2 sulle venti facciate,
  frontespizio-c. 10r (sha256
  `57cd56cd527329850dde1e4584fe3f12bbd19bfcd58ecd99da2dc5744e6824cd`); si reimpara alla chiusura del lotto, non durante.
  Dentro il lotto i luoghi che la norma non decide da sola diventano decisioni di lettura in
  `decisioni/A31/`, ancorate alla riga e alla parola, e non entrano nel lessico.
- **Il lotto 2 è la ri-validazione prescritta da V3** sotto Prompt A v1.7 e Prompt B v2.3: è la sola prova
  che le correzioni emerse dal lotto 1 abbiano prodotto l'effetto.

**Lotto 2: unità 7 chiusa al livello A (2026-12-11).** Prima unità del lotto, `cc. 5v-6r`, 215 parole,
cinque passate da tre fonti sotto Prompt A v1.7. Misura e apparato sono acquisiti: **17 righe nel log,
A-055…A-071**, più l'apparato e i rilievi di metodo in `data/trascrizioni/A31_note-editoriali.md`. Il
**testo** dell'unità è invece tenuto fuori dall'edizione pubblicata, per la decisione registrata in fondo
a questa sezione, e rientra alla chiusura del lotto. La finestra N è a **2 facciate su 10: aperta**,
e nessun verdetto di M4 è dovuto prima della sua chiusura. Il livello B dell'unità è **rinviato**, da
eseguire in una sola passata per fonte su tutto il tratto arretrato.

| classe | interventi | D sull'unità |
|---|---|---|
| `accentazione_errata` | 25 | 116,3 |
| `maiuscola_minuscola_errata` | 10 | 46,5 |
| `punteggiatura_errata` | 8 | 37,2 |
| `unione_separazione_errata` | 7 | 32,6 |
| `normalizzazione_indebita` | 4 | 18,6 |
| `confusione_grafica` | 3 | 14,0 |
| `omissione_testo` | 2 | 9,3 |
| `caso_limite_testuale` | 1 | 4,7 |
| **totale** | **60** | **279,1** |

**Questo D non è comparabile con i 70,2 del lotto 1, e non va letto come un peggioramento.** Due ragioni,
entrambe di misura e non di testo. La prima: il lotto 1 ha due fonti sulle unità 1-5 e tre sull'unità 6,
l'unità 7 ne ha tre, e ogni fonte in più produce righe di log in più sullo stesso testo. La seconda, più
seria: il denominatore di D è l'**intervento editoriale distinto**, ma il campo `LUOGO` delle righe
dell'unità 7 porta grappoli di luoghi diversi per modello, `c. 5v, rr. 1-5, 8, 9, 15, 17 · c. 6r, rr. 14,
15, 17`, e la deduplicazione su `LUOGO + TIPO_ERRORE + CORREZIONE_UMANA` non può fonderli. Il numeratore
conta perciò gli errori dei modelli, non gli interventi dell'editore, e i due numeri non sono la stessa
cosa. La correzione non è redazionale: richiede che il luogo sia `carta.riga` e non una stringa, cioè lo
script di misura e la sorgente a riga che lo alimenta. **Fino ad allora il D per unità va usato per
confrontare classi fra loro dentro la stessa unità, non unità fra loro.**

Letto così, il dato che resta è la ripartizione: `accentazione_errata` da sola fa il 42% degli interventi,
per una ragione sola e sistematica: una delle due passate Claude non ha trascritto **nessun** accento
grave in tutta l'unità. È il genere di comportamento che il criterio (b) di ricalibrazione prevede, e va
verificato sull'unità seguente prima di decidere se chiudere il lotto in anticipo.

**Tre rilievi dell'unità 7 che toccano il metodo, non il testimone.**

1. **La stabilità non è una proprietà del modello.** Divergenza interna: unità 6 Claude 0 e Gemini 3,
   unità 7 Claude 8 e Gemini 13. Terza unità di fila in cui la graduatoria cambia.
2. **Lo scostamento della sessione primaria non è comparabile con quello delle passate cieche** quando il
   testo validato è prodotto annotando la primaria: l'editore corregge ciò che vede su quel testo, le
   altre fonti sono confrontate meccanicamente con un testo ancorato a una di esse. Dal lotto seguente la
   validazione si conduce sulla matrice di collazione.
3. **La collazione non vede gli errori concordi.** A c. 5v tutte e cinque le passate hanno letto `si` per
   `sì` e `fù` per `Fù`, senza che nessuna segnalasse un dubbio. Dove le fonti sbagliano nella stessa
   direzione il metodo non produce alcun segnale, e il luogo attraversa la procedura indistinguibile da un
   luogo corretto. **È un limite strutturale, non un difetto di esecuzione:** nessun valore di K lo
   elimina, perché il consenso è ciò che il metodo misura. Lo trova soltanto l'originale, ed è una ragione
   indipendente per cui la validazione dell'editore non è delegabile.

**Il segno `=` nel richiamo: non è un cambio di regime (deciso dall'editore, 2026-12-11).** L'unità 7 ha
accertato che il segno di a capo di questa mano è `=` e che dentro il richiamo si conserva:
`<richiamo: Bene=>`. La domanda era se portarlo nel Prompt A costituisse un cambio di regime, con
azzeramento dei contatori. **No, per due ragioni indipendenti.**

La prima è di norma. Dall'unità 3 vale che *il richiamo si trascrive nella forma vergata, due punti
compresi, e non si scioglie*: `Rigl:` e `Monas:` portano già un segno. `Bene=` è quella norma applicata a
un segno che non si era ancora presentato, non una norma nuova. Il Prompt A v1.8 aggiunge un **esempio**,
non una regola, e rientra fra le correzioni che rendono visibile ciò che c'era già, come v1.5, v1.6 e
v1.7.

La seconda è di oggetto. **Il richiamo è nota di servizio del copista, non testo dell'opera**: cade al
livello B e non entra nel testo di lettura. I contatori di densità misurano il testo; un segno che vive
soltanto nell'apparato di servizio non cambia ciò che misurano.

I contatori **non si azzerano** e la finestra del lotto 2 prosegue dalle 2 facciate già percorse. Resta
valida la regola generale del paragrafo *Un caso da tenere d'occhio*: un segno nuovo introdotto **nel
corpo del testo** sarebbe un'altra cosa, e si valuterà caso per caso quando si presenti.

Il fenomeno resta registrato dove è utile e dove non pesa sulla misura: nelle note editoriali come
rilievo sulla mano, e nel log come classe d'errore (`A-060`, `A-068`), che tale era già, perché
sopprimere il segno viola la norma della forma vergata, non una norma introdotta oggi. **Non** nel
profilo del testimone e **non** nell'`editorialDecl` del TEI, dove pure era stato scritto il
2026-12-11: il segno è attestato soltanto nelle cc. 5v-6r, cioè fuori dal tratto pubblicato e dentro il
tratto che il lotto 2 deve misurare. Vi rientra alla chiusura del lotto.

**Il tratto pubblicato segue il livello B, non il livello A (deciso dall'editore, 2026-12-11).** I quattro
file dell'edizione, `data/trascrizioni/A31_diplomatica.md`, `A31_interpretativa.md` e i due TEI, si
fermano tutti a **c. 5r**, 10 facciate, la finestra chiusa del lotto 1. Il livello A dell'unità 7 era stato
pubblicato fino a c. 6r il 2026-12-11 e lo stesso giorno è stato riportato a c. 5r.

La ragione non è che quel testo sia dubbio: è validato. È che un'edizione i cui due livelli dichiarano
tratti diversi obbliga chi la legge a ricostruire quale sia il tratto buono, e un profilo del testimone che
segua il livello A anziché la finestra chiusa diventa inservibile come strumento di misura, che è il modo
in cui il problema si è presentato.

La regola che ne segue, valida dal lotto 2 in avanti: **il livello A può correre avanti nel lavoro, non
nell'edizione.** Si trascrive, si valida, si misura, si registra nel log e nelle note unità per unità; il
testo entra nei file pubblicati quando il livello B ha raggiunto la stessa facciata, e l'unità di
pubblicazione è il lotto, non l'unità digitale. Il testo di un'unità validata ma non ancora pubblicata non
è perduto: sta nella cronologia del repository, e il suo commit è nominato nel `CHANGELOG`.

**Lotto 2 chiuso come lotto di ricalibrazione (2026-12-21).** Il lotto copre le unità 7-11, `cc. 5v-10r`,
10 facciate: la finestra N è piena. Il livello A è misurato su 1056 parole del diplomatico validato, il
livello B su 1010 parole del testo B validato. I prompt sono Prompt A v1.9 e Prompt B v2.5, cambiati a
lotto aperto e dichiarati come tali.

- **Unità 7 e storico.** Le 17 righe A-055…A-071, che misurano l'unità 7 (`cc. 5v-6r`) sotto Prompt A
  v1.7, restano nel log come dato di quell'unità sotto quella versione, ma escono dalla misura del lotto 2.
  Stanno in `log/A31/storico/LOG_ERRORI.csv` insieme alle righe del lotto 1, e `metriche.py` non legge
  quella cartella. Le stesse facciate entrano nella misura una volta sola, con le cinque passate
  dell'unità digitale `img012` sotto v1.9 (righe A-072…A-316 per tutto il lotto). È la risposta al doppio
  conteggio dichiarato aperto il 2026-12-14: le righe nuove sostituiscono le vecchie, non si sommano.
- **Convalida per eccezioni, livello A.** 156 punti distinti, 245 eventi. Il foglio
  `log/A31/convalida-lotto-2.xlsx` ne ha messi da verificare 35, cioè:
  - 4 casi dubbi;
  - 21 punti delle classi interpretative;
  - un campione casuale di 10 punti delle classi meccaniche, con seme 20261221.

  Gli altri 121 erano accettabili in blocco. L'editore ne ha verificati altri 51, per un totale di 86
  verificati e 70 accettati in blocco. Le classi corrette sono 6: i 4 dubbi, un punto interpretativo e
  un punto del campione, tutti ricondotti a `grafia_errata`. **Esito del campione: 1 correzione su 10.**
  Nessun punto è stato dichiarato non delegabile.
- **Convalida per eccezioni, livello B.** 70 punti distinti, 118 eventi delle quattro passate cieche
  contro il testo B validato fino a c. 10r. Il foglio `log/A31/convalida-lotto-2-B.xlsx` ne ha messi
  da verificare 15, cioè:
  - un caso dubbio, Claude e Gemini concordi contro il riferimento, risolto a favore del riferimento
    («1555. Sotto»);
  - 4 punti delle classi interpretative;
  - un campione di 10 punti delle classi meccaniche, con lo stesso seme.

  Gli altri 55 sono accettati in blocco. Le classi corrette sono 3: «Iuvenale» per «Iuenale» in due
  punti, da `grafia_errata` a `normalizzazione_indebita` (il testo B conserva la u del nome); «corpo,
  acciochè» in un punto, da `grafia_errata` ad `accentazione_errata`. **Esito del campione: nessuna
  correzione su 10.** Nessun punto è non delegabile. La convalida del testo B di riferimento ha preceduto
  quella del foglio: 21 luoghi decisi sull'immagine, registrati in
  `carte/A31/livello-B/B-lotto-2-da-convalidare.md`. Quattro di quei luoghi hanno cambiato il
  riferimento: «ritirò», «1555. Sotto», «1576, essendo», «42,». «Ritirò» è una decisione di lettura
  ancorata al luogo, in `decisioni/A31/008r.json`, e non una voce del lessico.
- **Verdetto di M4.** Al livello A, D = 147,7. Tutte le classi sono ricorrenti (lo scioglimento mancato per
  decisione dell'editore, al punto seguente), e lo sono per intervento
  sistematico `confusione_grafica`, `accentazione_errata`, `grafia_errata` e
  `scioglimento_abbreviazione_errato`. Per modello, D vale 76,7 per Gemini, 64,4 per Claude e 38,8 per la
  sessione primaria. Sono stabilizzate soltanto `unione_separazione_errata` per Gemini (2,8) e, per la
  primaria, `accentazione_errata` (4,7) e `grafia_errata` (3,8). Il verdetto è scritto in `ESITO`, riga
  per riga, per la classe e il modello della riga, ai due livelli. Al livello B, passate cieche, D = 69,3.
  `punteggiatura_errata` è ricorrente per intervento sistematico (55,4, tutta di Claude, che aggiunge
  virgole di struttura); tutte le altre classi stanno sotto θ e sono stabilizzate, per entrambi i
  modelli. Per modello, D vale 61,4 per Claude e 8,9 per Gemini. Il testo B dell'edizione, generato da
  `normalizza.py`, lascia all'editore 37 luoghi non decisi su 10 facciate (35,0 per mille).
- **`scioglimento_abbreviazione_mancato` è ricorrente per decisione dell'editore (2026-12-21).** Il
  verdetto di M4 è «stabilizzato»: D = 3,8, quattro punti, tutti della sessione primaria (A-251, A-260,
  A-312, A-313). L'editore lo muta in «ricorrente» per due ragioni. La classe nasce con la regola dello
  scioglimento introdotta nel lotto 2, quindi non ha un lotto precedente rispetto a cui dirsi
  stabilizzata. I quattro casi hanno inoltre una causa sola. Le quattro righe portano nella nota il
  verdetto di M4 accanto alla decisione, e `metriche.py --esito` non le riscrive.
- **Ricalibrazione e verifica della frase di D1.** La decisione D1 (2026-12-19) chiude il lotto come lotto
  di ricalibrazione per il criterio (b), perché lo scioglimento fra parentesi tonde è un intervento
  sistematico nuovo. Il confronto della D con il lotto 1 si fa per classe, escludendo lo scioglimento.
  La decisione regge, ma la frase che la motivava va corretta: diceva «tutte e quattro le passate cieche
  del livello B», e non è esatto. **Le quattro passate cieche del livello B non portano nessuna
  parentesi tonda.** Le tonde stanno nelle quattro passate cieche del **livello A**, Claude e Gemini, due
  passate ciascuno, con 9 scioglimenti a passata sulle unità `img012-016`: `P(ad)ri`, `P(ad)re`,
  `Pal(er)mo`, `Sig(no)re`, e cinque volte `S(an)`, che la regola del lotto conserva come siglum. La
  sessione primaria non ne porta nessuna. La frase corretta è dunque: *tutte e quattro le passate cieche
  del livello A, su due modelli*. Il confronto per classe col lotto 1, escluso lo scioglimento, dà per il
  livello A D = 138,3 contro 70,2. Questo numero non va letto come peggioramento, perché il lotto 2 somma
  tre fonti dove il lotto 1 ne aveva due. Il confronto che regge è quello per modello, anche se il lotto
  2 ha due passate per modello dove il lotto 1 ne aveva una:
  - **Claude:** `maiuscola_minuscola_errata` scende da 21,7 a 5,7; `accentazione_errata` sale da 3,1 a
    24,6, per la passata che non ha trascritto gli accenti gravi; `unione_separazione_errata` sale da
    1,0 a 8,5; `punteggiatura_errata` da 0 a 5,7.
  - **Gemini:** salgono tutte le classi principali: `confusione_grafica` da 8,3 a 25,6,
    `punteggiatura_errata` da 2,1 a 19,9, `accentazione_errata` da 6,2 a 9,5, `grafia_errata` da 2,1 a
    6,6, `maiuscola_minuscola_errata` da 5,2 a 6,6.

  Il criterio (a) è dunque scattato anch'esso. L'ipotesi dichiarata per il lotto 2, che il profilo del
  testimone abbassi D su maiuscole e accenti, è confermata soltanto per le maiuscole di Claude. Per il
  livello B le due cifre non sono confrontabili: nel lotto 1 la punteggiatura era sotto-registrata e il
  testo B era prodotto dai modelli.

Con il testo B validato fino a c. 10r, il livello B raggiunge la facciata del livello A. Per la regola
del 2026-12-11 il testo delle `cc. 5v-10r` entra nell'edizione con il lotto.

**Lotto 2: accuratezza al livello A, accanto a D (2026-12-21).** `scripts/accuratezza.py` sulle unità
`img012-016`, ogni bozza contro le carte validate, 1011 parole e 6214 caratteri per passata. CER e WER
sono pesati sui caratteri e sulle parole di tutte le passate della fonte; D è quella del verdetto di M4.

| fonte | passate | CER | WER | intoccabili conservate | D |
|---|---|---|---|---|---|
| Gemini | 2 | 1,08% (0,97 · 1,19) | 5,19% (4,65 · 5,74) | 18 su 22 | 76,7 |
| Claude | 2 | 1,16% (1,11 · 1,21) | 5,98% (5,93 · 6,03) | 12 su 22 | 64,4 |
| primaria | 1 | 0,90% | 4,25% | 11 su 11 | 38,8 |

Nessuna fonte ammoderna di sua iniziativa: zero forme ammodernate in tutte e cinque le passate. Le due
grandezze ordinano Gemini e Claude in modo opposto: Gemini legge meglio per caratteri e per parole, e
costa di più all'editore. È la ragione per cui vanno lette accanto: CER e WER contano quanto la fonte ha
letto male, D quanto lavoro editoriale resta. La sessione primaria è prima per tutte le misure. Le passate cieche portano `// (c. ?)`, perché la fonte non
conosce la segnatura: prima di questa misura `accuratezza.py` non le riconosceva, e misurava la sola
primaria; ora le carte senza segnatura prendono, nell'ordine, quelle dichiarate nel `.json` della bozza.
