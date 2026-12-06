# manink — distinzione di mani e inchiostri su riproduzioni digitali

Strumento a riga di comando che, su una o più immagini di un manoscritto, **propone**:

1. quanti **inchiostri** sono presenti, di che colore, e dove (mappa pixel per pixel, uno strato per inchiostro);
2. quante **mani** (grafie) scrivono, riga per riga, con il punto in cui la mano cambia;
3. i luoghi da guardare: righe interlineari, tratti in altro inchiostro dentro una riga, cambi di mano.

Coerente con il protocollo: la macchina **accelera**, l'editore **decide**. Ogni attribuzione ha una confidenza e una colonna `DECISIONE_EDITORE` vuota da compilare. Nulla di ciò che produce è codifica definitiva.

## Indice

- [Installazione](#installazione)
- [Uso](#uso)
- [Che cosa produce](#che-cosa-produce)
- [Come funziona](#come-funziona)
- [Tarature](#tarature)
- [Limiti dichiarati](#limiti-dichiarati)
- [Test](#test)

## Installazione

Python ≥ 3.10.

```bash
pip install -r strumenti/mani-inchiostri/requirements.txt
```

## Uso

Dalla cartella `strumenti/mani-inchiostri/`:

```bash
python -m manink ../../data/immagini/ -o risultati/
```

Le immagini passate insieme sono analizzate **come un unico lotto**: gli inchiostri e le mani ricevono gli stessi identificativi (`ink1`, `h1`, …) su tutte le carte, così che `ink2` a c. 3r e `ink2` a c. 12v siano lo stesso gruppo cromatico.

Opzioni principali:

| opzione | effetto |
|---|---|
| `--inchiostri K` | numero di inchiostri, se già noto (altrimenti stimato) |
| `--mani N` | numero di mani, se già noto (altrimenti stimato) |
| `--riferimenti DIR` | attribuzione **supervisionata**: `DIR/` contiene una sottocartella per mano (es. `DIR/Teresa/`, `DIR/T3/`) con ritagli già attribuiti dall'editore; ogni riga del ritaglio vale un esempio |
| `--regioni FILE.json` | righe o regioni tracciate a mano, quando la segmentazione automatica non basta (marginalia, colonne, righe molto inclinate) |
| `--fusione G` | sotto questa distanza (gradi) due gruppi di colore sono lo stesso inchiostro (default 4) |
| `--separabilita S` | separazione minima fra inchiostri in unità di dispersione (default 2) |
| `--lato-max PX` | riduzione delle immagini (default 3000 px sul lato maggiore) |

Formato di `--regioni`:

```json
{"c3r.jpg": [{"x0": 120, "y0": 300, "x1": 1800, "y1": 360, "etichetta": "1"},
             {"x0": 1850, "y0": 280, "x1": 2300, "y1": 900, "etichetta": "marg. dx"}]}
```

## Che cosa produce

Nella cartella di uscita:

| file | contenuto |
|---|---|
| `analisi.json` | inchiostri (L\*a\*b\*, colore, quota, firma ottica), matrici di distanza, segmenti con mano e confidenza |
| `segmenti.csv` | una riga per segmento (riga di testo × inchiostro), con colonna `DECISIONE_EDITORE` da compilare |
| `proposte_tei.xml` | `handDesc` con un `handNote` per mano, elenco degli inchiostri, punti candidati per `handShift` / `add` / `subst` |
| `<carta>_inchiostri.png` | la pagina con ogni inchiostro in falsa tinta (palette leggibile anche da daltonici) |
| `<carta>_strato_inkN.png` | solo i tratti di quell'inchiostro, nel loro colore: utile per leggere uno strato alla volta |
| `<carta>_mani.png` | riquadri per segmento colorati per mano, con riga e confidenza |

Le righe sono numerate come nel testimone; una banda stretta fra due righe è un **interlineo** e prende il numero della riga che la precede con `+` (`3+` = fra r. 3 e r. 4), così non altera la numerazione.

**Le immagini prodotte non sono versionate** (`.gitignore` esclude png/jpg/tif per i diritti della biblioteca): tenere la cartella di uscita fuori dal repository o non aggiungerla.

## Come funziona

**1. Carta e inchiostro.** Il colore locale della carta è stimato per chiusura morfologica (cancella i tratti) e diviso via dall'immagine (*flat-field*): ingiallimento e luce non uniforme si annullano, e ogni pixel diventa una riflettanza relativa alla carta. La maschera dell'inchiostro è una soglia adattiva di Sauvola.

**2. Inchiostri.** Per ciascun pixel interno al tratto si calcola la densità ottica `OD = −log R` sui tre canali. Per un inchiostro traslucido (Beer-Lambert) il vettore OD si allunga o si accorcia con il carico della penna, ma **non cambia direzione**: la direzione è la *firma cromatica* dell'inchiostro, quasi indipendente da pressione, spessore e bordo sfumato (lo stesso principio della *color deconvolution*). Le firme sono raggruppate con una miscela gaussiana (numero scelto per BIC); poi si fondono i gruppi troppo vicini (`--fusione`) o non separabili rispetto alla propria dispersione (`--separabilita`), e quelli esigui. Il colore riportato è quello del tratto a pieno carico, in CIELAB, con un nome descrittivo (bruno, nero, rosso, …) e le distanze ΔE2000.

**3. Segmenti.** Le righe si trovano col profilo di proiezione orizzontale. Ogni componente connessa prende l'inchiostro di maggioranza; dentro una riga, i tratti in un inchiostro diverso e abbastanza estesi diventano un segmento a sé: è il caso tipico di correzioni e aggiunte posteriori.

**4. Mani.** Per ciascun segmento si calcolano descrittori indipendenti dal testo, consolidati nell'identificazione degli scriventi: istogramma *hinge* della curvatura del contorno (Bulacu & Schomaker 2007), direzioni del contorno, inclinazione, spessore relativo del tratto, rapporto corpo/riga, ampiezza delle componenti (grado di legatura). Senza riferimenti: clustering gerarchico (Ward) con numero di mani scelto per silhouette — **si dichiara più di una mano solo se la separazione è netta** (silhouette ≥ 0,25). Con `--riferimenti`: attribuzione al centroide più vicino; una riga lontana da tutte le mani note resta «non attribuita».

## Tarature

Le soglie di default sono tarate su dati sintetici. Prima di usare lo strumento su un testimone:

1. scegliere 2–3 carte in cui mani e inchiostri sono già noti all'editore;
2. lanciarlo e confrontare `segmenti.csv` con l'attribuzione nota;
3. se un inchiostro è spezzato in due, alzare `--fusione` o `--separabilita`; se due inchiostri distinti sono fusi, abbassarli o fissare `--inchiostri`;
4. per le mani, preferire appena possibile la modalità `--riferimenti` con ritagli validati: è molto più affidabile del clustering non supervisionato;
5. dichiarare nel log i parametri usati (garanzia di riproducibilità).

## Limiti dichiarati

- **Il colore è quello della riproduzione**, non dell'inchiostro: dipende da fotocamera, illuminazione, profilo colore, compressione JPEG. Confrontare solo immagini della stessa campagna fotografica; meglio TIFF con target colore.
- **Non distingue la natura chimica** (ferrogallico, carbone, ecc.): inchiostri diversi con lo stesso colore in RGB restano indistinguibili. Per quello servono immagini multispettrali (UV, IR) — la pipeline accetta qualsiasi immagine a tre canali, ma non è tarata su di esse.
- **Lo stesso inchiostro può cambiare colore** (carica diversa del calamaio, degrado, corrosione): due gruppi cromatici non sono necessariamente due campagne di scrittura.
- **La mano non è l'inchiostro**: la stessa mano può scrivere con inchiostri diversi, e mani diverse con lo stesso. Le due analisi sono indipendenti e vanno lette insieme.
- **Righe**: la segmentazione automatica presuppone righe quasi orizzontali a piena giustezza; per marginalia, colonne e righe curve usare `--regioni`.
- **Mani**: su segmenti brevi (poche parole) i descrittori sono instabili; le confidenze sotto 0,15 sono segnalate. Mani molto simili (stesso scriptorium, stessa scuola) possono non separarsi.

## Test

```bash
python -m pytest -q tests
```

I test generano pagine sintetiche con mani e inchiostri noti (carta ingiallita, luce non uniforme, carico d'inchiostro variabile): due mani nello stesso inchiostro, un'aggiunta interlineare in rosso, attribuzione con riferimenti, e controllo che una carta omogenea non venga spezzata.
