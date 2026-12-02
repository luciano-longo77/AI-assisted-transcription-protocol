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
| Livello A (diplomatico) | **Prompt A v1.4**, sessione del 2026-11-16 |
| Livello B (interpretativo) | **Prompt B v2.1**, regime della *Nota al testo* **1.0**, sessione del 2026-11-17 |
| Modelli a confronto | **Claude** `claude-opus-4-8` (Opus 4.8) e **Gemini** Hydrogen Thinking |
| Loop | **K = 2** (pilota), scostamento tracciato dal K = 3 dichiarato |

Le versioni dei prompt qui indicate sono quelle **con cui le trascrizioni sono state prodotte**. Le correzioni emerse da questo pilota — R6 sul confine di carta (**Prompt A v1.5**) e trattamento del richiamo al livello B (**Prompt B v2.2**) — si applicano dalle unità successive. La dichiarazione d'ambiente completa, prescritta dalla garanzia V1, è nel foglio PARAMETRI di `../LOG_editoriale_AI.xlsx`.

## Esiti validati, unità per unità

Quale lezione l'editore ha accolto, e perché.

| Unità | Esito validato | Motivo |
|---|---|---|
| frontespizio | **Claude** | passata A validata senza correzioni di fondo |
| c. 1r | **Claude** | passata A validata senza correzioni di fondo |
| cc. 1v-2r | **Gemini** | su questa unità Gemini non ha richiesto correzioni; Claude aveva più errori di maiuscola e accento |
| cc. 2v-3r | **Gemini** | più fedele su maiuscole e accenti, coerente con cc. 1v-2r, con due letture riprese da Claude: `Gio(uan)` (non `Gio(vanni)`) e `di` nei due «di/dà» |
| livello B, tutte le unità | **Claude** | passata Gemini tenuta a confronto |

Letture fissate in validazione: **Riata**, **Riglione**, «13 di maggio», «1534» (la cifra 4 corregge una 9 precedente), `Gio(uan)`, *fratre*, *faceua*.

## Regime editoriale del livello B

Normalizzata la sola veste grafica, secondo le nove classi `N1`–`N9` della [*Nota al testo*](../../docs/Nota_al_testo.md) 1.0, nell'ordine da essa fissato; **maiuscola reverenziale abolita**.

Conservati morfologia, lessico e le oscillazioni del testimone: `Immaculata`, l'alternanza `Giesù`/`Gesù`, `delli`, `dui`, `de' principali`, `avea`, `Giovan`, `suoro`, `doppo`, `fratre`, `monasterio`, `offizio` (non *ufficio*).

Al confine di carta la parola spezzata è ricomposta e collocata nella carta in cui comincia; il richiamo cade.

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

## Confronto dei modelli e non-determinismo (V7)

Misura della variabilità a **K = 2**, livello B: le due passate **Claude** coincidono al 100%; le due passate **Gemini** coincidono, salvo una parola nella motivazione del registro.

Fra **Claude validato** e **Gemini**: testo di fondo concorde, **16 differenze**, di cui circa dieci di sola punteggiatura (Gemini preferisce il punto e virgola). Scostamenti sostanziali di Gemini rispetto all'esito: `o vero` non univerbato, `gentiluomo` univerbato, `san Giovanni` minuscolo, `Francesco la / Croce` con la ricomposizione mancata al confine di carta. Tutti corretti nell'esito validato e registrati nel log (`B-001`–`B-006`).

Il risultato da tenere presente è che **stabilità non è accuratezza**: al livello A errori stabili — «Biata» per *Riata*, l'iniziale di *Riglione* — sopravvivono alla ripetizione e perfino all'accordo fra i due modelli, e li intercetta solo la validazione umana.
