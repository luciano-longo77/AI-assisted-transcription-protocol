# Bozze

Qui stanno le trascrizioni **come le ha restituite la fonte**, prima che l'editore le tocchi.

Non sono una copia di servizio: sono il dato grezzo dell'esperimento. Senza, la misura di un lotto si può solo leggere nel log, non rifare. Le bozze delle prime dieci facciate non ci sono, perché la cartella non esisteva: quel lotto resta l'unico non verificabile da terzi, ed è dichiarato fra i limiti.

## Indice

- [Che cosa ci sta e che cosa no](#che-cosa-ci-sta-e-che-cosa-no)
- [Come è disposto](#come-è-disposto)
- [La provenienza](#la-provenienza)
- [Le tre regole](#le-tre-regole)
- [Come si registra e come si verifica](#come-si-registra-e-come-si-verifica)

## Che cosa ci sta e che cosa no

**Ci sta** il testo che la fonte ha prodotto, con i suoi errori, nella notazione del Prompt A: `/` per il cambio di riga, `=/` dove la parola prosegue, `// (c. Nr)` per il cambio di carta, `<richiamo: X>` per il richiamo.

**Non ci sta** nulla di corretto. Una bozza ritoccata non è più una bozza: è già il lavoro dell'editore, e quello va in `carte/`. Se la correggi qui, il confronto fra bozza e validato misura zero e il log non si ricava più.

## Come è disposto

```
bozze/
  A31/
    img014/              una cartella per unità digitale, cioè per immagine
      claude-1.txt       la bozza
      claude-1.json      la sua provenienza
      claude-2.txt
      claude-2.json
      gemini-1.txt
      gemini-1.json
      gemini-2.txt
      gemini-2.json
```

Il nome del file dice fonte e passata. Le due passate della stessa fonte servono a `K`: con quattro bozze e cinque fonti si misura il non-determinismo, che è la ragione per cui `K` esiste.

## La provenienza

Ogni bozza ha accanto un `.json` con questi campi.

| campo | che cosa dice |
|---|---|
| `testimone`, `immagine`, `facciate` | dove sta nel manoscritto |
| `fonte`, `passata` | chi l'ha prodotta e alla quale esecuzione |
| `modello` | il nome esatto dichiarato dal servizio, non il nome commerciale |
| `via` | `interfaccia` o `api` |
| `prompt`, `versione_prompt`, `protocollo` | sotto quali regole è stata prodotta |
| `data`, `operatore` | quando e per mano di chi |
| `sha256`, `righe`, `parole` | l'impronta del testo e le sue dimensioni |
| `avvisi` | le irregolarità trovate al momento della registrazione |

Il campo che regge tutto è `sha256`: lega la provenienza a quei byte esatti. Se la bozza viene modificata dopo, il controllo se ne accorge.

## Le tre regole

1. **Una bozza registrata non si sovrascrive.** Se la fonte viene rieseguita è un'altra passata e prende un numero nuovo. Il ripensamento è un dato, non un errore da cancellare.
2. **Si registra com'è uscita.** Anche se ha un preambolo, anche se ha sbagliato la segnatura. Lo script segnala le violazioni e rifiuta, ma con `--forza` la registri lo stesso e l'irregolarità resta scritta in `avvisi`.
3. **Il nome del modello si copia, non si ricorda.** `claude-opus-5`, non «Claude»: fra un anno il nome commerciale indicherà un altro modello e la misura non si potrà più attribuire.

## Come si registra e come si verifica

```bash
python3 scripts/registra_bozza.py A31 014 claude 1 bozza.txt \
        --modello claude-opus-5 --via interfaccia --facciate 006v,007r

python3 scripts/registra_bozza.py --verifica .
```

La prima scrive la bozza e la sua provenienza. La seconda ricalcola tutte le impronte e fallisce se una bozza è stata toccata dopo la registrazione.
