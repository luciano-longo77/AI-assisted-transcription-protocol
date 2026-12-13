# Protocollo

Documento normativo: [`Protocollo_v1.3.md`](Protocollo_v1.3.md).

## Che cosa prescrive, e che cosa invece registra

Il documento fa due cose diverse, e conviene saperlo prima di leggerlo.

**Prescrive**, e queste parti non cambiano da un'applicazione all'altra: i sei principi, la metrica, le sette garanzie di validità, la procedura in sei passi, i componenti del dispositivo. Una modifica a questi incrementa la versione.

**Registra**, e queste parti cambiano man mano: lo stato di applicazione di ciascun testimone (§ 4) e l'esito delle ipotesi dichiarate (§ 5). Un'ipotesi smentita resta scritta con il suo esito, perché una previsione cancellata dopo i dati non è una previsione.

## Dove cercare

| se vuoi sapere | leggi |
|---|---|
| che problema risolve e perché non basta l'HTR | § 1 |
| i principi e le garanzie, cioè che cosa rende valida un'applicazione | § 3 |
| come si misura: densità di intervento, soglia, finestra, criterio di stabilizzazione | § 3, *Metrica* |
| i quattordici campi del log, e perché due di essi reggono la metrica | § 3, *Componenti* |
| a che punto è il lavoro su ciascun testimone | § 4 |
| che cosa ci si aspettava, e che cosa è venuto fuori | § 5 |
| perché serve un modello addestrato e non un LLM per il livello A | § 7 |

## Valori dichiarati a priori

`θ` = 5 interventi per mille parole · `N` = 10 facciate consecutive · `K` = 3 ripetizioni per modello.

Sono fissati dal 23 agosto 2026 e non sono stati toccati da nessuna versione successiva. I valori operativi e il loro stato corrente sono in [`../docs/PARAMETRI.md`](../docs/PARAMETRI.md).

## Che cosa non trovi qui

- La **norma editoriale del livello B**, cioè le nove classi di normalizzazione con i loro esempi: è in [`../docs/Nota_al_testo.md`](../docs/Nota_al_testo.md). Il protocollo vi rinvia e non la ripete.
- I **prompt**, che della norma sono la forma eseguibile: in [`../prompts/`](../prompts/).
- I **dati**: log, trascrizioni, profilo del testimone, misure.

## Versioni

| | | |
|---|---|---|
| **1.3** | dicembre 2026 | Registra gli esiti delle ipotesi sul lotto 1, ne aggiunge una quarta prima del lotto 2, introduce il corpus di prova esterno, precisa la divisione dei compiti fra modello addestrato e LLM. |
| 1.2 | novembre 2026 | Definizione dell'unità digitale; il regime del livello B è rinviato alla norma del testimone invece di essere ripetuto. |
| 1.0 | agosto 2026 | Prima redazione. |

Nessuna versione ha modificato principi, metrica, garanzie o schema del log: **le applicazioni condotte sotto una versione precedente restano conformi.**

## Come si cita

Il protocollo si cita con la sua versione, e ogni applicazione dichiara sotto quale versione è stata condotta. Il lotto 1 di BCP 2 Qq A 31 è stato eseguito sotto la v1.2, il lotto 2 sotto la v1.3.
