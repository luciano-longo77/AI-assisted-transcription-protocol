# 6. Strutturare: AI, XML e TEI

**Durata**: 2 settimane, circa 7 ore

> **Domanda guida.** Come si trasforma un testo trascritto in dati che un altro studioso può interrogare, e che cosa può fare un modello in questo passaggio senza diventare un decisore?

## Obiettivi

Alla fine del modulo sai:

- leggere un file TEI e distinguere buona formazione e validità;
- riconoscere nel tuo [TEI diplomatico](../../tei/A31_diplomatica.xml) gli elementi usati e la ragione di ciascuno;
- usare un modello per proporre marcatura (persone, luoghi, istituzioni) e verificarla con lo schema e con l'originale;
- spiegare perché le due trascrizioni di A 31 stanno in due file e non in uno.

## Lezione

### XML in cinque minuti

XML è testo con **etichette**. Un elemento si apre e si chiude (`<p>…</p>`) o è vuoto (`<lb/>`). Gli elementi si annidano senza accavallarsi. Gli attributi danno informazioni sull'elemento (`<pb n="1r"/>`). Un file è **ben formato** se rispetta queste regole sintattiche; è **valido** se rispetta anche uno **schema**, cioè la grammatica che stabilisce quali elementi possono stare dove. Uno strumento verifica la prima cosa in un istante, la seconda in pochi secondi. Nessuno strumento verifica che la marcatura sia *giusta*.

### TEI: un vocabolario condiviso

La TEI (*Text Encoding Initiative*) definisce centinaia di elementi per i testi delle scienze umane. Il tuo file diplomatico ne usa pochi, scelti bene:

| elemento | che cosa codifica in A 31 | esempio |
|---|---|---|
| `teiHeader` | i metadati: chi, che cosa, come | autore, responsabilità per modello, `editorialDecl` |
| `pb` | cambio di carta | `<pb n="2r"/>` |
| `lb` | cambio di riga | `Bene<lb/>detta` |
| `choice` + `abbr` + `expan` + `ex` | abbreviazione e scioglimento | `P.re` / `P<ex>ad</ex>re` |
| `am` | il segno abbreviativo, il titulus | `osserua<am>¯</am>` |
| `fw type="catch"` | il richiamo di fine carta | `<fw type="catch">Rigl:</fw>` |
| `note type="genetica"` | fenomeno materiale descritto dall'editore | la cifra «4» di 1534 su un «9» |
| `head type="rubrica"` | la rubrica del capitolo | «Capitolo primo. Della nascita…» |

Il `teiHeader` del tuo file è un buon esempio di **dichiarazione**: `respStmt` dice quale modello, sotto quale versione del prompt, ha prodotto quale tratto; `editorialDecl` descrive le convenzioni, compresi i tre comportamenti del richiamo; `revisionDesc` data le letture fissate sull'originale. È la garanzia V1 tradotta in XML.

### Due livelli, due file

La TEI permette di tenere più livelli in un solo file, con `<choice>`: `<orig>Concettione</orig><reg>Concezione</reg>`. Il tuo progetto li tiene invece in due file, `A31_diplomatica.xml` e `A31_interpretativa.xml`. Le ragioni sono di metodo: i due livelli sono **due prodotti** citabili separatamente (*Nota al testo*, § 1), hanno regimi diversi, e il livello B è stato rifatto senza toccare l'A. Il prezzo è che l'allineamento fra i due va mantenuto a mano. È una scelta da dichiarare, non un errore.

### Persone, luoghi, istituzioni

Il **riconoscimento di entità** (NER, *Named Entity Recognition*) individua nel testo nomi di persona, di luogo, di organizzazione. In TEI diventano `<persName>`, `<placeName>`, `<orgName>`, collegati con `@ref` a un elenco (`<listPerson>`, `<listPlace>`) dove ogni entità ha un identificatore. Nei testi storici il NER è difficile: grafie oscillanti (`Laurea` e `Lauria`), nomi religiosi che sostituiscono quelli di battesimo (*Giulia* diventa *suor Benedetta*), istituzioni con molti nomi (*Riglione*, *Origlione*).

Un LLM è bravo a **proporre** marcatura: legge il contesto, riconosce che *frà Urbano di Palermo* è una persona e non un luogo. Ma l'**identificazione**, cioè dire *chi* è e collegarlo a una fonte esterna, è conoscenza storica: va all'editore. Nel tuo registro questa linea è già tracciata dalla classe N8 e dalla marca *verifica documentaria*.

### Il principio: l'AI propone, lo schema verifica, l'editore decide

Tre controlli a tre livelli diversi:

1. lo **schema** verifica la forma: elementi permessi, attributi obbligatori;
2. uno **script** può verificare regole del progetto: ogni `pb` ha un `@n`, ogni `fw type="catch"` è seguito da un `pb`, nessun `<supplied>` nel livello A;
3. l'**editore** verifica il contenuto: che quella persona sia quella persona.

Un file valido può essere pieno di errori di interpretazione. Un modello che marca in TEI produce quasi sempre XML ben formato, e proprio per questo i suoi errori di contenuto sono difficili da vedere.

## Concetti chiave

`XML` · `elemento e attributo` · `ben formato` · `valido` · `schema` · `TEI` · `teiHeader` · `editorialDecl` · `choice` · `NER` · `persName, placeName, orgName` · `identificazione`

## Letture

- [TEI P5 Guidelines](https://tei-c.org/guidelines/p5/): capitoli 3 (elementi comuni, compresi `choice`, `abbr`, `expan`), 11 (trascrizione di fonti primarie: `fw`, `am`, `ex`, `gap`) e 13 (nomi e date).
- Ehrmann e altri, *Named Entity Recognition and Classification in Historical Documents: A Survey*, «ACM Computing Surveys», 2023.
- Nel repository: [TEI diplomatica](../../tei/A31_diplomatica.xml) e [interpretativa](../../tei/A31_interpretativa.xml); [Nota al testo](../../docs/Nota_al_testo.md), §§ 5-6 e N8.

## Esercizi su A 31

### Esercizio 6.1 — Censimento del file diplomatico

**Materiale**: [TEI diplomatica](../../tei/A31_diplomatica.xml); un terminale con `xmllint`, oppure la skill `xmlq-tei`.

1. Verifica che il file sia ben formato.
2. Conta le occorrenze di `pb`, `lb`, `choice`, `fw`, `note`.
3. Elenca tutti i richiami (`fw type="catch"`) con la carta che li segue, e assegna a ciascuno uno dei tre comportamenti descritti nell'`editorialDecl`.
4. Perché l'ultimo richiamo, «Madre», non si può ancora classificare?

<details>
<summary>Soluzione</summary>

Comandi utili: `xmllint --noout tei/A31_diplomatica.xml` per la buona formazione; `grep -o "<pb " tei/A31_diplomatica.xml | wc -l` per un conteggio rapido (10 `pb`: frontespizio e cc. 1r-5r).

Nove richiami: `si` (1r → 1v), `cenzo` (1v → 2r), `Croce.` (2r → 2v), `dell'` (2v → 3r), `trien` (3r → 3v), `Rigl:` (3v → 4r), `Monas:` (4r → 4v), `Gesù` (4v → 5r), `Madre` (fine 5r).

Secondo l'`editorialDecl`: tipo (1), compimento, per `cenzo`, `trien`, `dell'`, `si`; tipo (2), anticipazione abbreviata, per `Rigl:` e `Monas:`; tipo (3), anticipazione piena, per `Gesù`. `Croce.` non è nominato nell'`editorialDecl`; le note editoriali lo trattano come ricomposizione (`Francesco la` + `Croce`). `Madre` non è classificabile, perché il comportamento si determina solo confrontando il richiamo con l'inizio della carta seguente, e c. 5v non è ancora trascritta. È il compito del progetto finale.

**Domanda di approfondimento.** `si` e `dell'` sono parole intere, non tronconi: la carta precedente non finisce con una parola spezzata. Perché allora stanno nel tipo (1) e `Gesù` nel tipo (3)? Prova a formulare il criterio che li separa (la sintassi? la presenza di una parola spezzata? il fatto che la parola sia già cominciata sulla carta precedente?) e verifica se regge su tutti e nove i casi. Se non regge, hai trovato un punto da chiarire nell'`editorialDecl` e nel Prompt B.
</details>

### Esercizio 6.2 — L'albero genealogico di cc. 1r-3v

**Materiale**: [testo interpretativo](../../data/trascrizioni/A31_interpretativa.md), §§ 1-4; c. 4v.

Leggi i paragrafi 1-4 e costruisci l'albero genealogico della famiglia Riggio e La Croce. Poi elenca ogni persona con il suo `xml:id`, le forme del nome nel testo e il ruolo. Infine rispondi: la *Laurea* di c. 2r e la *Lauria* di c. 4v sono la stessa persona?

<details>
<summary>Soluzione</summary>

- Gio(van) Luigi Riggio ∞ Giovanna d'Afflitto. Figli:
  - **Giulia**, poi **suor Benedetta Riggio**, nata a Palermo nel 1534, fondatrice;
  - Pietro, Carlo, Vincenzo: gesuiti;
  - Stefano: «gentil uomo», protettore del monastero dell'Immaculata Concezione;
  - **Laurea** ∞ Francesco La Croce. Figli:
    - frà Urbano di Palermo, cappuccino e predicatore;
    - Giovan Luigi La Croce, gesuita;
    - don Francesco La Croce, prete secolare;
    - una figlia maritata, senza nome;
    - suor Benedetta La Croce, prima abbadessa triennale dell'Immaculata Concezione.

*Laurea* e *Lauria*: il contesto di c. 4v («un'altra sua sorella chiamata Lauria», da maritare insieme a Giulia) rende l'identità molto probabile, ma non certa. In diplomatica e in interpretativa le due forme restano: è un'oscillazione del testimone (*Nota*, § 4). L'identificazione va in apparato, e nella marcatura le due occorrenze possono puntare allo stesso `@ref` con una nota che lo giustifichi. Nota infine che le due donne si chiamano entrambe *suor Benedetta*: un NER automatico che unisce i nomi uguali le fonderebbe in una sola persona.
</details>

### Esercizio 6.3 — Fai marcare c. 2v a un modello, poi controllalo

**Materiale**: c. 2v della [diplomatica](../../data/trascrizioni/A31_diplomatica.md); un modello a tua scelta.

Chiedi al modello di marcare in TEI persone (`persName`), luoghi (`placeName`) e istituzioni (`orgName`) di c. 2v, partendo dal testo diplomatico. Poi:

1. verifica la buona formazione;
2. conta gli errori di **forma** (elementi inesistenti, annidamenti sbagliati) e quelli di **interpretazione** (entità mancate, confini sbagliati, tipi sbagliati);
3. controlla in particolare: «frà Vrbano di Palermo», «compagnia di Gesù» (minuscolo nel testimone), «Dio nostro Sig(no)re», «Don francesco La/Croce».

<details>
<summary>Che cosa osservare</summary>

Punti critici attesi:
- *frà Vrbano di Palermo*: un solo `persName` che contiene un `placeName`? La TEI lo permette, ma è una decisione da dichiarare. *di Palermo* qui fa parte del nome religioso.
- *compagnia di Gesù*: il modello potrebbe correggere la minuscola. In diplomatica non si tocca, si marca soltanto `orgName`.
- *Dio nostro Signore*: persona? Molti progetti non marcano i nomi divini, o li marcano con un tipo apposito. Decidi e dichiara.
- *Don francesco La / Croce*: l'entità attraversa un `lb`. Il modello deve tenere il `lb` dentro il `persName`, senza spostarlo né cancellarlo.

Se il modello «migliora» il testo mentre marca, hai trovato la deriva più pericolosa: la marcatura come pretesto per normalizzare.
</details>

### Esercizio 6.4 — Scrivi un controllo automatico

**Materiale**: [TEI diplomatica](../../tei/A31_diplomatica.xml); Python, oppure un agente come Claude Code.

Scrivi, o fai scrivere e poi leggi riga per riga, uno script che verifichi tre regole del progetto:

1. ogni `fw type="catch"` è seguito, prima di altro testo, da un `pb`, tranne l'ultimo;
2. nel livello A non c'è nessun `supplied` né `reg`;
3. ogni `expan` contiene almeno un `ex`.

<details>
<summary>Indicazioni</summary>

Con la libreria standard di Python bastano `xml.etree.ElementTree` e lo spazio dei nomi `{http://www.tei-c.org/ns/1.0}`. Il punto non è lo script in sé ma la divisione del lavoro: lo schema TEI non sa nulla delle *tue* regole. Le regole di progetto si scrivono una volta e si eseguono a ogni modifica: in un secondo momento possono diventare uno schema Schematron o un controllo automatico su GitHub.
</details>

## Autoverifica

<details><summary>Se il file XML è valido, la marcatura è corretta?</summary>

No. La validità garantisce la forma, non che una persona sia stata riconosciuta come tale né che il testo non sia stato alterato.
</details>

<details><summary>Che cosa ci guadagni a dichiarare in `respStmt` quale modello ha prodotto quale tratto?</summary>

Chi usa il file sa da dove viene ogni parte e può valutarla: un tratto prodotto con un prompt superato, per esempio, si riconosce senza leggere il log.
</details>

<details><summary>Perché l'identificazione di un'istituzione non si delega al modello?</summary>

Perché richiede riscontri fuori dal testo, e un modello può produrre con sicurezza un'identificazione plausibile e falsa. «Origlione» è l'esempio.
</details>
