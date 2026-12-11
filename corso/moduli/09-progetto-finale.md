# Progetto finale: l'unità cc. 5v-6r

**Durata**: 2-3 settimane

> **Il compito.** Applicare da solo tutto il corso a un'unità **nuova** della nuova applicazione di A 31, cc. 5v-6r, e documentarla in modo che un collega possa ripetere ogni passaggio.

È un esercizio e insieme lavoro vero: l'unità 7 del pilota. Alla fine avrai una carta in più nell'edizione e la prova di saper condurre il metodo dall'inizio alla fine.

## Perché proprio cc. 5v-6r

- è la prima unità dopo il tratto validato, quindi ha tutto il contesto già pronto (profilo del testimone, registro, note);
- chiude un punto aperto: il richiamo `Madre` a fine c. 5r non è ancora classificabile (esercizio 6.1);
- è la prima unità sotto Prompt A v1.7 e Prompt B v2.3: misura l'effetto delle correzioni nate dalle unità 5 e 6.

## Le otto consegne

### 1. Dichiarazione preliminare (modulo 7)

Prima di eseguire qualsiasi passata scrivi in `PARAMETRI` e nelle note: modelli e versioni esatte, versioni dei prompt (verifica che README, PARAMETRI e profilo coincidano), K, modalità (sotto-agenti o chat indipendenti), data. Decidi in anticipo che cosa farai delle divergenze.

### 2. Ground truth parziale (modulo 5)

Trascrivi a mano, sull'originale e **prima** di vedere le passate, almeno 15 righe dell'unità. Ti servono per misurare il CER e per non farti guidare dalle bozze.

### 3. Livello A (moduli 2, 3, 4)

Esegui le passate con il Prompt A v1.7. Validale sull'originale riga per riga. Per ogni riga non unanime registra quale passata aveva ragione, come nelle note delle unità 5 e 6. Controlla in particolare:

- il confine 5r/5v e il comportamento del richiamo `Madre`;
- le forme che il [profilo del testimone](../../profili/BCP-2-Qq-A-31.md) segnala come a rischio;
- i fenomeni materiali, da descrivere in `note type="genetica"`.

### 4. Misura (modulo 5)

Calcola con [`strumenti/cer.py`](../strumenti/cer.py) il CER di ogni passata sulle righe di ground truth. Calcola la divergenza interna di ciascun modello. Confronta con le unità 5 e 6: la graduatoria di stabilità regge?

### 5. Livello B (moduli 2 e 3)

Esegui le passate con il Prompt B v2.3 dalla diplomatica validata. Per ogni divergenza decidi se cade dove la norma **tace**, dove **si contraddice** o dove è **sotto-specificata**. Se trovi un difetto nuovo, proponi la correzione del prompt e registra la norma emergente.

### 6. Log (modulo 1 e 5)

Registra ogni intervento nel `LOG_editoriale_AI.xlsx` con il vocabolario controllato. Usa `non_delegabile` dove serve e descrivi il perché.

### 7. TEI (modulo 6)

Estendi `tei/A31_diplomatica.xml` e `tei/A31_interpretativa.xml` alle cc. 5v-6r. Aggiorna `revisionDesc` e, se necessario, l'`editorialDecl` (per esempio la classificazione del richiamo `Madre`). Verifica la buona formazione e le regole di progetto (esercizio 6.4).

### 8. Una pagina di sintesi (modulo 8)

Scrivi una pagina, come se fosse un paragrafo dell'articolo sul protocollo: che cosa ha fatto la macchina, che cosa hai deciso tu, che cosa hai imparato dall'unità 7 che le unità precedenti non mostravano, e che cosa di questo risultato **non** si può generalizzare.

## Griglia di autovalutazione

| criterio | sufficiente | buono | ottimo |
|---|---|---|---|
| dichiarazione | modelli e prompt indicati | anche date, K, modalità | coerente in tutti i documenti del repository |
| ground truth | presente | fatta prima delle passate | con verifica di un secondo lettore (V2) |
| livello A | validato | ogni divergenza attribuita a una passata | i due meccanismi d'errore distinti e discussi |
| misura | CER calcolato | confronto con unità 5 e 6 | interpretazione di stabilità e accuratezza |
| livello B | validato | divergenze classificate per tipo di difetto | correzione del prompt proposta e motivata |
| TEI | ben formato | regole di progetto verificate | `editorialDecl` aggiornata con le nuove decisioni |
| sintesi | descrive | spiega | individua un risultato nuovo e i suoi limiti |
