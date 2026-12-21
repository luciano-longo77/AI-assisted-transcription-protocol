# Data dictionary - LOG_editoriale_AI

Il log registra **ogni intervento** dell'editore sull'output di un modello; il foglio COPERTURA fornisce i **denominatori**; PARAMETRI dichiara le soglie; NORME_EMERGENTI astrae le regole; LISTE contiene i vocabolari controllati.

**Dove stanno i dati.** I fogli descritti qui sono quelli di `data/LOG_editoriale_AI.xlsx`, che è **fermo al lotto 1**, con l'unità 7 sotto Prompt A v1.7: `scripts/log_da_xlsx.py` ne rigenera e ne verifica le viste in `log/A31/storico/`. Dal lotto 2 il log sta nei csv di `log/A31/`, con gli stessi 14 campi di `LOG_ERRORI`; i vocabolari controllati stanno in `data/LISTE.csv`, i parametri correnti in `data/PARAMETRI.csv` e in [`docs/PARAMETRI.md`](../docs/PARAMETRI.md).

---

## Indice

- [Foglio `LOG_ERRORI` (una riga per evento, 14 campi)](#foglio-log_errori-una-riga-per-evento-14-campi)
- [Foglio `COPERTURA` (denominatore)](#foglio-copertura-denominatore)
- [Foglio `PARAMETRI` (dichiarati a priori)](#foglio-parametri-dichiarati-a-priori)
- [Foglio `NORME_EMERGENTI`](#foglio-norme_emergenti)
- [Vocabolari controllati (`LISTE`)](#vocabolari-controllati-liste)
- [Metrica](#metrica)
- [Nota sul nome del campo `TIPO_ERRORE`](#nota-sul-nome-del-campo-tipo_errore)
- [Limitazioni dichiarate dei dati](#limitazioni-dichiarate-dei-dati)

---

## Foglio `LOG_ERRORI` (una riga per evento, 14 campi)

| # | Campo | Descrizione | Vincolo |
|---|-------|-------------|---------|
| 1 | ID_ERRORE | Identificatore univoco (A-001…, B-001…) per livello | manuale, progressivo |
| 2 | LIVELLO | Fase: A (diplomatica) / B (interpretativa) | menu: A, B |
| 3 | TESTIMONE | Manoscritto (segnatura) | testo stabile |
| 4 | SEGMENTO | Unità di lavorazione in cui l'evento è stato registrato (l'immagine: `cc. 4v-5r`) | testo |
| 5 | LUOGO | Luogo preciso dell'intervento, per la deduplica e per il calcolo di D | testo, formato fissato sotto |
| 6 | N_INTERVENTI | Quanti interventi editoriali distinti la riga aggrega | intero ≥ 1 |
| 7 | TIPO_ERRORE | Natura del problema | menu (vocabolario) |
| 8 | FORMA_AI | Output grezzo del modello | testo |
| 9 | CORREZIONE_UMANA | Forma accolta dall'editore | testo |
| 10 | AZIONE_UMANA | Tipo di intervento | menu |
| 11 | DECISIONE_EDITORIALE | Norma generale che emerge | testo |
| 12 | ESITO | stabilizzato / ricorrente / non_delegabile | menu |
| 13 | MODELLO | Fonte che ha prodotto FORMA_AI | menu: Gemini, Claude, Primaria |
| 14 | NOTE | Annotazioni libere | testo |

**`SEGMENTO` e `LUOGO` non sono la stessa cosa.** `SEGMENTO` dice *quale unità* si stava lavorando; `LUOGO` dice *dove*, dentro l'unità, cade l'intervento. Senza il secondo la deduplica fra modelli è impossibile, perché due righe che correggono lo stesso punto non si distinguono da due righe che correggono punti diversi con la stessa forma.

**Formato di `LUOGO`.** Al livello A, carta e riga della diplomatica validata, contate dalla prima riga di testo di ciascuna carta e includendo la riga del richiamo: `c. 5r, r. 16`. Al livello B, la sola carta — il testo di lettura non ha righe: `c. 4v`. Più luoghi separati da ` · `. Quando una riga aggrega forme che non sono localizzabili in modo univoco, l'unità seguita da `(più luoghi)`, e `N_INTERVENTI` porta il conto: `cc. 2v-3r (più luoghi)`.

**`N_INTERVENTI`.** Vale 1 nella grande maggioranza dei casi. Vale più di 1 quando una riga raccoglie correzioni distinte della stessa classe nella stessa unità, per non moltiplicare gli identificativi: `A-026` ne contiene sette, `B-018` sei virgole restituite. **Non** conta le passate: se due passate dello stesso modello sbagliano nello stesso punto, l'intervento editoriale è uno e il campo vale 1 (la ripetizione si annota in `NOTE`).

**Come si compila, dal lotto 2.** Le righe non si scrivono più a mano: le ricava
[`scripts/log_dal_diff.py`](../scripts/log_dal_diff.py) dal confronto fra le bozze registrate in `bozze/`
e la sorgente validata in `carte/`. Lo script produce `ID_ERRORE`, `LIVELLO`, `TESTIMONE`, `SEGMENTO`,
`LUOGO`, `FORMA_AI`, `CORREZIONE_UMANA`, `MODELLO`, e propone `TIPO_ERRORE` e `AZIONE_UMANA` dichiarandolo
in `NOTE`. Restano all'editore i tre campi che nessun confronto può dedurre: `DECISIONE_EDITORIALE`, la
norma che emerge; `ESITO`, che dipende dalla finestra; e `N_INTERVENTI`, che vale 1 finché non è l'editore
ad aggregare righe della stessa classe. Lo script registra anche in `NOTE` quali altre fonti sbagliano
nello stesso punto, che è il dato su cui si fonda la deduplica del numeratore.

**Il livello B non passa di qui.** Dal 2026-12-13 il testo interpretativo non lo produce un modello ma
[`scripts/normalizza.py`](../scripts/normalizza.py): non esiste più una bozza del livello B da confrontare
con il validato, e le righe `LIVELLO = B` del lotto 1 restano come dato storico di un regime chiuso. Ciò
che al livello B si misura adesso sono i luoghi che la norma dichiara di non decidere, raccolti da
[`scripts/metriche.py`](../scripts/metriche.py); la ragione per cui i due numeri non si confrontano è in
[`docs/PARAMETRI.md`](../docs/PARAMETRI.md), sezione *Metrica*.

**Precisazione del 2026-12-21: le passate cieche del livello B passano di qui.** Il lotto 2 ha misurato
anche i modelli al livello B, con quattro passate cieche sotto Prompt B v2.5. Le loro righe, in
`log/A31/B-lotto-2.csv`, le ricava `log_dal_diff.py --livello B` dal confronto fra le passate e il testo
B convalidato, `carte/A31/livello-B/B-validato-20-facciate.md`. Al livello B `LUOGO` è la carta.

**La convalida per eccezioni.** Dal lotto 2 la classe proposta dallo script la conferma l'editore su un
foglio preparato da [`scripts/convalida.py`](../scripts/convalida.py), uno per livello
(`log/A31/convalida-lotto-2.xlsx`, `log/A31/convalida-lotto-2-B.xlsx`). Il foglio ha un punto per riga,
cioè un intervento distinto con gli eventi che lo compongono, e porta due campi con vocabolario proprio:
`MODALITA` (`verificato dall'editore`, `accettato in blocco`), che dice se il punto è stato guardato uno
per uno, e `NON_DELEGABILE` (`sì`, `no`). `convalida.py applica` riporta nei csv la classe confermata e
la modalità, e `convalida.py verifica` controlla che csv e foglio coincidano.

## Foglio `COPERTURA` (denominatore)
TESTIMONE · UNITA · CARTE · PAROLE · DATA · MODELLO · NOTE — una riga per ogni unità processata.

## Foglio `PARAMETRI` (dichiarati a priori)
- **θ (soglia)** = 5 interventi / 1000 parole
- **N (finestra)** = 10 facciate consecutive
- **Unità** = immagine (coppia di facciate affacciate); misura per facciata
- **K (loop)** = 3 ripetizioni per modello — valore dichiarato del protocollo
- **K applicato** = passate effettivamente eseguite, se diverse dal K dichiarato; lo scostamento è motivato in [`docs/PARAMETRI.md`](../docs/PARAMETRI.md)
- Modelli = Gemini; Claude · Protocollo = v1.2 nel foglio del lotto 1, v1.3 dal lotto 2 · Decodifica = deterministica ove possibile
- **Skill** = versioni dei prompt con cui l'applicazione è stata eseguita (pilota di novembre: Prompt A v1.4; Prompt B v2.1; lotto 2: Prompt A v1.9; Prompt B v2.5)
- **Skill (correnti nel repo)** = versioni pubblicate dopo le correzioni emerse dall'applicazione; al 2026-12-21 Prompt A v1.9 e Prompt B v2.6, in `data/PARAMETRI.csv`
- **Applicazione**, **Modello Claude (versione)**, **Modello Gemini (versione)**, **Nota al testo**, **Sessioni** = dichiarazione d'ambiente prescritta dalla garanzia V1, da compilare all'avvio dell'applicazione

## Foglio `NORME_EMERGENTI`
AREA · NORMA (impersonale, generale) · DERIVATA_DA_ERRORI (ID esistenti nel log) · STATO.

## Vocabolari controllati (`LISTE`)

**LIVELLO:** A, B

**TIPO_ERRORE:**
abbreviazione_non_riconosciuta, abbreviazione_espansione_errata, grafia_errata, confusione_grafica, segmentazione_riga_errata, omissione_testo, duplicazione_testo, carattere_non_riconosciuto, illeggibile_non_segnalato, normalizzazione_mancata, normalizzazione_indebita, unione_separazione_errata, accentazione_errata, maiuscola_minuscola_errata, punteggiatura_errata, scioglimento_abbreviazione_errato, scioglimento_abbreviazione_mancato, forma_lessicale_incoerente, ambiguità_non_delegabile, stratificazione_genetica, caso_limite_testuale, latino_normalizzato_indebitamente, lacuna_integrata_indebitamente

**AZIONE_UMANA:** scioglimento, normalizzazione, conservazione, correzione, blocco_intervento, segnalazione

**ESITO:** stabilizzato, ricorrente, non_delegabile

**MODELLO:** Gemini, Claude, Primaria (la sessione a contesto esteso, fonte del livello A dal lotto 2)

**MODALITA** (fogli di convalida): verificato dall'editore, accettato in blocco

**NON_DELEGABILE** (fogli di convalida): sì, no

## Metrica
Densità di intervento **D = interventi ÷ (parole/1000)**, calcolata sul totale, per classe TIPO_ERRORE e per modello.

**Il numeratore è l'intervento editoriale distinto, non l'evento registrato.** Il log registra un evento per modello: quando Claude e Gemini sbagliano nello stesso punto ci sono due righe e un solo intervento. Si deduplica per `LUOGO` + `TIPO_ERRORE` + `CORREZIONE_UMANA` e si somma `N_INTERVENTI` sulle righe superstiti. Sul pilota BCP 2 Qq A 31 le due letture divergono sensibilmente: al livello A 54 eventi, 75 interventi, 68 interventi su punti distinti; al livello B 21 eventi, 26 interventi, 22 su punti distinti. Contare gli eventi sottostima D dove i modelli concordano nell'errore e la sovrastima dove una riga aggrega più correzioni. Una classe è **stabilizzata** quando D ≤ θ per N facciate consecutive senza intervento sistematico; altrimenti è ricorrente. È **sistematico** l'intervento che ricorre nella finestra su più unità con la stessa causa e la stessa correzione; un'occorrenza isolata non lo è. Le due condizioni sono congiuntive: finché un intervento sistematico persiste, la classe resta ricorrente anche con D sotto soglia.

## Nota sul nome del campo `TIPO_ERRORE`
`TIPO_ERRORE` è un nome **convenzionale**, conservato per continuità dello strumento e dei dati già registrati. Al livello A designa effettivamente un errore di lettura, verificabile sull'immagine. Al livello B designa invece uno **scostamento dall'esito atteso secondo la norma editoriale vigente**, non un errore filologico oggettivo: la garanzia V5 del protocollo stabilisce che al livello interpretativo si registra un intervento dell'editore, non il fallimento di una verità. Il campo dice dunque in che modo l'output del modello ha mancato l'esito atteso, e la sua classificazione è subordinata alla norma dichiarata per il testimone.

## Limitazioni dichiarate dei dati

Vanno lette prima di usare D per un giudizio di stabilizzazione.

- **Punteggiatura al livello B, unità 1-5: sotto-registrata.** Le note editoriali dell'unità 5 riferiscono «circa dieci» differenze di sola punteggiatura corrette in validazione; nel log le righe di `punteggiatura_errata` al livello B sono due. La classe è dunque **esclusa dal giudizio di stabilizzazione** finché non è rimisurata, e il suo D va letto come limite inferiore. La rimisurazione rientra nella ri-validazione prescritta dalla garanzia V3.
- **`A-013`: `SEGMENTO` errato.** La riga indica `c. 1v`, ma la forma corretta (`uare` → `rare`, «rare uirtù») è a `c. 2r, r. 11`. `LUOGO` porta il dato giusto; `SEGMENTO` è conservato come fu annotato.
- **Due righe-cluster di sole maiuscole** (`A-026`, `A-028`) portano `(più luoghi)`: le sette e le sei forme che aggregano non sono localizzabili una per una con i dati registrati. `N_INTERVENTI` ne conserva il numero, non la posizione.
- **I campi `LUOGO` e `N_INTERVENTI` sono stati introdotti a finestra conclusa** e compilati a posteriori su tutte e 75 le righe: 63 luoghi per ricerca automatica della forma nella diplomatica validata, 12 per decisione editoriale dai contesti già registrati nel log. Dall'unità 7 si compilano in presa diretta.
- **Il lotto 1 non ha bozze conservate.** Le righe del primo lotto sono state compilate a mano leggendo gli output dei modelli, e quegli output non esistono più: `FORMA_AI` è una trascrizione fedele ma **non verificabile**, e nessuna delle misure di accuratezza (`CER`, `WER`, conservazione delle forme intoccabili) è ricostruibile per quel lotto. Dal lotto 2 le bozze sono registrate con la loro impronta e il dato grezzo resta.
- **`D` del livello B cambia grandezza dopo il lotto 1.** Il valore 23,2 misura interventi su una normalizzazione prodotta da un modello; dal lotto 2 il livello B è generato e ciò che si conta sono i rinvii della norma all'editore. I due valori non si mettono in serie.
