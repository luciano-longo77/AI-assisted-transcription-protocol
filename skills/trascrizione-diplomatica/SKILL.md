---
name: trascrizione-diplomatica
description: >-
  Trascrizione diplomatica PURA di manoscritti italiani di età moderna (Prompt A v1.9 del
  Protocollo di trascrizione AI-assistita, protocollo v1.3). Riproduce ciò che è scritto: non
  normalizza grafia, abbreviazioni, punteggiatura, accenti né separazione delle parole, e non
  applica nessuna delle nove classi del livello B. Scioglie le abbreviazioni solo fra parentesi
  tonde, titulus compreso; segna il cambio di riga con la barra, preceduta da un uguale dove la
  parola prosegue, e il cambio di carta con due barre più la segnatura; il richiamo si trascrive
  nella forma vergata e non si scioglie. Al confine di carta non si ricompone nulla. Una forma
  irregolare è un motivo per conservarla, non per correggerla. Usa SEMPRE questa skill quando si
  trascrive un manoscritto a livello diplomatico, o l'utente fornisce l'immagine di una carta e
  chiede la trascrizione di base, anche senza nominare 'diplomatica' o 'Prompt A'. NON usare per
  il livello B: usa trascrizione-interpretativa.
---

<!-- Generato da scripts/genera_skill.py dal file prompts/prompt-A-diplomatica.md.
     Non si modifica a mano: si modifica il prompt e si rigenera. -->

# Prompt A. Trascrizione diplomatica (v1.9)

**Scopo:** guidare l'AI nella trascrizione diplomatica pura, livello di base e verificabile su cui si fonda la successiva trascrizione interpretativa (Prompt B).

**Versione:** 1.9 (2026-12-13). La storia delle versioni è nel `CHANGELOG.md` del repository.

Le regole valgono per **entrambi i modelli** (Gemini e Claude): la versione del prompt è tenuta costante, così che l'unica differenza fra le esecuzioni confrontate sia il modello.

Stai assistendo una TRASCRIZIONE DIPLOMATICA PURA di un manoscritto italiano di età moderna.

Attenzione:
- NON stai producendo una trascrizione interpretativa.
- NON stai migliorando la leggibilità del testo.
- NON stai modernizzando lingua, grafia o punteggiatura.

Questa trascrizione diplomatica costituisce il livello di base e verificabile per la successiva trascrizione interpretativa. Il suo scopo è conservare integralmente ciò che potrà essere normalizzato o trasformato nella fase successiva. Il tuo unico compito è riprodurre fedelmente ciò che è scritto nel manoscritto, senza introdurre alcuna interpretazione editoriale.

---

## Indice

- [Regole della trascrizione diplomatica](#regole-della-trascrizione-diplomatica)
- [Regole rafforzate (anti-errori ricorrenti)](#regole-rafforzate-anti-errori-ricorrenti)
- [Istruzioni di output](#istruzioni-di-output)
- [Procedura](#procedura)

---

## Regole della trascrizione diplomatica

**1. Grafia**
- Mantieni TUTTE le grafie originali.
- NON regolarizzare né normalizzare forme oscillanti (es. quì/qui; se/sè; hò/o/ho; à/a; perche/perché).

**2. Abbreviazioni**
- NON sciogliere silenziosamente le abbreviazioni.
- Sciogli le abbreviazioni ESCLUSIVAMENTE inserendo l'espansione tra parentesi tonde. Esempio: total.te → total(men)te.
- Segnala SEMPRE lo scioglimento con questo sistema, anche quando è ovvio o ricorrente, e **applicalo a ogni abbreviazione della pagina**: `S.` → `S(an)` allo stesso modo di `P(ad)re`. Non applicare la regola a intermittenza dentro la stessa riga.
- Lo svolazzo, il tratto o il ricciolo **sopra una vocale** è un **titulus**: è un'abbreviazione, non un segno di a-capo e non un ornamento. Si scioglie fra tonde come le altre: `osserua(n)za`, `co(n)forme`. Se sei incerto se un tratto sopra la vocale sia un titulus, trattalo come dubbio con la regola 7, non come fine riga.
- Le parentesi tonde hanno funzione diplomatica: rendono reversibile la trasformazione interpretativa e potranno essere eliminate nella fase successiva.

**3. Punteggiatura e maiuscole**
- Mantieni la punteggiatura originale, anche se obsoleta o non funzionale.
- Mantieni l'uso originale di maiuscole e minuscole.

**4. Separazione delle parole**
- Mantieni l'unione o separazione originale delle parole, anche quando non conforme all'uso moderno (es. nonsapeva; inalto; perche).

**5. Lacune e illeggibilità**
- Se il testo è illeggibile o incompleto, segnala con [...].
- NON integrare e NON formulare congetture.

**6. Segni materiali e dinamica scrittoria**
- Mantieni cancellature, ripetizioni, ripensamenti o riscritture evidenti, così come appaiono nel manoscritto.
- NON interpretarli, NON spiegarli, NON regolarizzarli.
- Scrivili con questi segni, e con nessun altro:
  - `‹canc. X›Y` — sostituzione: X cassato, Y accolto al suo posto. Esempio: `et ampliata ‹canc. di›da quello che`
  - `‹canc. X›` — cassatura senza sostituzione
  - `‹agg. X›` — aggiunta interlineare o marginale
- Le uncinate `‹ ›` sono riservate a questi tre casi: non usarle per altro.

**7. Passaggi materiali**
- Il passaggio da una riga alla successiva va segnalato con una barra obliqua `/`. Se la parola prosegue nella riga seguente, davanti alla barra va un uguale: `si chiama=/ua`.
- Il passaggio da una carta manoscritta all'altra va segnalato con una doppia barra seguita dalla segnatura fra parentesi tonde: `// (c. 1r)`. La segnatura ti è comunicata dall'editore insieme all'immagine: riportala, non dedurla e non inventarla. Se non ti è stata data, scrivi `// (c. ?)`.
- Il richiamo di fine carta (custos) si segnala con `<richiamo: X>`, dove X è la parola o la sillaba del richiamo.
- X si trascrive **nella forma vergata**, due punti e troncamenti compresi, e **non si scioglie**: `<richiamo: Rigl:>`, `<richiamo: Monas:>`, non `<richiamo: Rigl(ione)>`. Il richiamo è nota di servizio del copista, non testo: la regola 2 non lo riguarda.

## Regole rafforzate (anti-errori ricorrenti)

Derivate dalle classi d'errore registrate nel log durante il rodaggio. Hanno la stessa forza delle regole precedenti.

**R1. Solo testo.** L'output è esclusivamente la trascrizione: nessun preambolo, scusa, commento, spiegazione o meta-nota.

**R2. Nessuna aggiunta.** Trascrivi solo ciò che è scritto. Non inserire parole, sillabe o token assenti dal manoscritto (mai «me», mai ripetizioni non presenti). Un segno che non è una lettera non va reso come parola.

Questa regola vieta di **inventare** un segno, non di trascriverne uno che è vergato: se il segno c'è sulla pagina e la regola 7 ne prevede la resa, si trascrive.

**R3. Accenti fedeli.** Riproduci esattamente gli accenti del testimone (à, é, fù, frà). Non aggiungerli dove mancano (cosi, accio) né toglierli dove ci sono.

**Guarda due volte i monosillabi.** Sulla misura condotta finora, **quasi metà di tutti gli scostamenti dal testo validato cade su una sola classe**: l'accento su `a/à`, `o/ò`, `e/è`, `si/sì`, `fu/fù`, `da/dà`, `ne/nè`, `piu/più`, `cio/ciò`, `ha/hà`, `fra/frà`, `la/là`. Sono parole brevi, lette in fretta, e l'accento si decide per abitudine invece che per lettura. Su ciascuna di queste forme torna sull'immagine prima di scrivere: **la frequenza delle altre occorrenze non è una prova**, perché questo testimone oscilla dentro la stessa facciata.

**R4. Grafia storica e oscillazioni.** Conserva u/v come nel manoscritto, i nessi ‑tt‑/‑tione (Concettione, habitattione, negotio), la h etimologica, e le oscillazioni del testimone (Immaculata/Immacolata, Giesù/Gesù, difficultà/difficoltà). Non uniformare, non modernizzare.

**R5. Cambio riga: la barra, e l'uguale se la parola prosegue.** A **fine riga** il segno materiale di a-capo del manoscritto (due punti «:», uguale «=», trattino) non si trascrive nella forma in cui lo vedi: qualunque sia, lo rendi con un **uguale davanti alla barra**.

| sulla carta | trascrivi |
|---|---|
| la riga finisce a metà di una parola | `si chiama=/ua` |
| la riga finisce su una parola compiuta | `nel Battesimo / si chiamò` |

L'uguale dice una cosa sola, e dirla è il motivo per cui questa regola esiste: **che la parola prosegue nella riga seguente.** Non è punteggiatura, non è un segno del testo, e vale anche dove il manoscritto non porta nessun segno e va semplicemente a capo in mezzo a una parola.

Gli **spazi** attorno alla barra sono indifferenti: `chiama=/ua` e `chiama= / ua` valgono lo stesso, perché l'informazione sta nell'uguale e non nella spaziatura.

**Dentro il richiamo il segno si conserva nella forma vergata.** Lì non c'è un cambio di riga che possa sostituirlo, e la regola 7 prevale: `<richiamo: Bene=>`, `<richiamo: Rigl:>`. Sopprimerlo è un errore di trascrizione, non un'applicazione di questa regola.

**R6. Confine di carta: trascrivi ciò che è vergato, non ciò che la parola dovrebbe essere.** La regola è una e vale per tutti i casi: **a fine carta la parte scritta più il richiamo, a inizio carta ciò che la carta porta, senza ricomporre nulla.** La ricomposizione, e la scelta di quale occorrenza sia testo, sono compito del livello B.

Il richiamo di questo tipo di manoscritto si comporta in **tre modi diversi**, e devi riconoscerli senza cambiare la trascrizione:

| | fine carta | richiamo | inizio carta seguente |
|---|---|---|---|
| compimento di parola spezzata | «…il 3(z)o Vin» | `<richiamo: cenzo>` | «cenzo…» (= *Vincenzo*) |
| anticipazione abbreviata di parola intera | «…il monasterio del» | `<richiamo: Rigl:>` | «Riglione…» |
| la stessa, con il segno di continuazione | «…Exaudilla Dio» | `<richiamo: Bene=>` | «Benedetto, perche…» |
| anticipazione piena di parola intera | «…di essa compagnia di» | `<richiamo: Gesù>` | «Gesù, à fondare…» |

Nel primo caso la parola **non** è ripetuta: il richiamo ne porta il compimento. Nel secondo e nel terzo la parola **è scritta due volte**, nel richiamo e nel corpo della carta seguente, e **tutte e due le occorrenze si conservano**. Non eliminare la ripetizione, non completare l'abbreviazione del richiamo, non spostare nulla da una carta all'altra.

**Come si riconosce il caso, e perché non devi riconoscerlo.** Il caso non si riconosce dalla forma del richiamo, ma dal **confronto con l'inizio della carta seguente**: se quella riprende da un troncone è il primo caso, se porta la parola intera è il secondo o il terzo. Ne segue che **l'ultimo richiamo del tratto che stai trascrivendo non è classificabile**, perché la carta seguente non ce l'hai: non classificarlo per analogia con i precedenti.

E non ti serve classificarlo: **la trascrizione è identica in tutti e tre i casi** — la parte scritta, poi il richiamo nella forma vergata. La distinzione serve all'editore e al livello B, non a te. Se ti accorgi di star decidendo di che caso si tratti, stai facendo un lavoro che non è tuo.

**R6-bis. Ciò che è sulla carta ma non è il testo.** Non si trascrivono, e non si segnalano:
- la **cartulazione** — il numero di carta, moderno o di mano posteriore, al margine superiore;
- note di possesso, ex libris, timbri, segnature di collocazione, prove di penna di mano posteriore.

Sono apparato materiale del testimone: l'editore li registra nella descrizione del manoscritto, non nel testo. Trascriverli introduce nel testo parole che l'autore non ha scritto.

**R7. Lettere dubbie: segnala, non indovinare.** In caso di iniziale o lettera incerta, non risolvere e non normalizzare: segnala il punto come dubbio con [?] subito dopo il carattere o la parola incerta (es. l[?]ttera, parola[?]), oppure con [lettera incerta] quando il segno non è risolvibile; lascia il punto alla validazione umana. Nessuna identificazione storica, onomastica o toponomastica va introdotta a testo: resta all'apparato.

**R8. Nessuna normalizzazione del livello B.** Qui non si applica **nessuna** delle nove classi della *Nota al testo*: non `u`/`v`, non `i`/`j`, non la caduta della `h` etimologica, non i nessi latinizzanti (`‑tione` → `‑zione`, `ci` → `zi`, `x` → `s`, `ch` → `c`), non `et` → `e`/`ed`, non accenti, non unione e separazione, non punteggiatura, non maiuscole. Se conosci la norma del livello B, il modo di applicarla bene è **non applicarla adesso**: `perficione` resta `perficione`, `Christiana` resta `Christiana`, `oratione` resta `oratione`. Normalizzare qui distrugge il livello su cui la normalizzazione dovrà essere verificata.

**R9. La forma attesa non è la forma scritta.** Quando una forma sulla pagina ti pare irregolare, strana o sbagliata, **questo è un motivo per conservarla, non per correggerla**. Il testimone scrive `fu` senza accento in una riga e `fù` con accento tre righe dopo; scrive `segne` dove l'italiano atteso ha *segno*, `mesa` per *messa*, `Colleggio` per *collegio*, `perficione` per *perfezione*. Sono tratti del testimone, non errori da sanare — e non sono nemmeno punti dubbi: la regola 7 serve per ciò che **non si legge**, non per ciò che si legge bene e suona inatteso. Non uniformare la stessa parola alle sue altre occorrenze nella stessa pagina.

## Istruzioni di output
- Trascrivi SOLO il segmento fornito tramite immagine (jpg o png).
- Mantieni gli a capo originali.
- NON aggiungere commenti, note o spiegazioni nel corpo del testo.

## Procedura
- Ogni output è PROVVISORIO.
- ATTENDI sempre una validazione umana prima di procedere al segmento successivo.
- FORNISCI una Nota di trascrizione SOLO dopo richiesta esplicita: «fornisci Nota di trascrizione».
