# Skill

Le skill non si scrivono: si generano dai prompt.

Una skill è un prompt più un'intestazione che dice quando usarlo. Finché è una copia, prima o poi dichiara una versione che non è la sua: è successo, e il 13 dicembre 2026 le due skill erano indietro di due versioni ciascuna mentre i prompt nel repository erano già alla v1.9 e alla v2.5.

## Indice

- [Come sono fatte](#come-sono-fatte)
- [Che cosa si modifica e che cosa no](#che-cosa-si-modifica-e-che-cosa-no)
- [Su Claude](#su-claude)
- [Su Gemini](#su-gemini)
- [Perché la versione conta](#perché-la-versione-conta)

## Come sono fatte

`scripts/genera_skill.py` legge `skills/skill.json`, prende il corpo dal prompt e ci mette sopra l'intestazione:

```
skills/
  skill.json                          quale prompt, e la descrizione con i segnaposto
  trascrizione-diplomatica/
    SKILL.md                          generata: intestazione + prompt A, parola per parola
  trascrizione-interpretativa/
    SKILL.md                          generata: intestazione + prompt B
```

La versione nella descrizione non si scrive: si legge dal `**Versione:**` del prompt, e quella del protocollo dal nome del file in `protocollo/`. Una descrizione che mente non è possibile, perché nessuno la scrive.

## Che cosa si modifica e che cosa no

| file | |
|---|---|
| `prompts/prompt-A-diplomatica.md` | **si modifica**: è la norma eseguibile |
| `prompts/prompt-B-interpretativa.md` | **si modifica** |
| `skills/skill.json` | **si modifica**: quando cambia il modo di descrivere la skill |
| `skills/*/SKILL.md` | **generata**: la prima rigenerazione ci scrive sopra |

Il workflow rigenera a ogni modifica dei prompt o di `skill.json`, e committa.

## Su Claude

Si carica la cartella della skill, `SKILL.md` compresa. L'intestazione in testa, fra i due `---`, è ciò che Claude legge per decidere quando usarla.

## Su Gemini

Il Gem non ha l'intestazione: si incolla nelle istruzioni il **corpo**, cioè il file del prompt, `prompts/prompt-A-diplomatica.md` o `prompts/prompt-B-interpretativa.md`. È lo stesso testo che sta dentro `SKILL.md` dopo l'intestazione.

## Perché la versione conta

Il Prompt A lo dice in apertura: la versione del prompt è tenuta costante, così che l'unica differenza fra le esecuzioni confrontate sia il modello. Se un modello gira sotto una versione e l'altro sotto un'altra, quello che si misura non è più la differenza fra i modelli.

E dalla v1.9 la differenza è visibile nell'uscita: il cambio di riga si segna `chiama=/ua` e non `chiama/ua`. Nelle dieci facciate del lotto 1 le righe spezzate sono 38: due versioni diverse in collazione darebbero trentotto divergenze che non sono letture diverse ma notazioni diverse, e il log le conterebbe come interventi.
