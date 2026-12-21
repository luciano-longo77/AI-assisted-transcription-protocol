# Testo B delle cc. 5v-10r da convalidare - BCP 2 Qq A 31, lotto 2

Il testo di riferimento del livello B per le cc. 5v-10r sta in `B-validato-20-facciate.md`, da `/ **(c. 5v)**` alla fine. È la collazione delle quattro passate cieche del lotto 2 (`collazionata.txt`), con i tre casi «non delegabile» sciolti; la testata del file lo dichiara validato solo fino a c. 5r. Questo documento elenca i luoghi da guardare per dichiararlo validato fino a c. 10r. Fuori da questi luoghi la lezione è sostenuta da due vie indipendenti, la normalizzazione del motore sul diplomatico validato e la collazione delle passate, che coincidono.

**Convalidato dall'editore il 2026-12-21.** Le scelte stanno nella colonna «scelta»; quattro cambiano il riferimento (ritirò, 1555. Sotto, 1576, essendo, 42,) e sono riportate in `B-validato-20-facciate.md`, la cui testata dice ora «frontespizio–c. 10r». Le tabelle e il testo qui sotto restano come erano prima della convalida.

**Luoghi da guardare: 21**, di cui alcuni compaiono in più di una tabella. La posizione `p.` è il numero della parola nella carta del testo di riferimento.

**Come si chiude.** Si controllano i luoghi sul diplomatico (`carte/A31/<carta>.txt`) e sulla *Nota al testo*; dove la lezione cambia si corregge `B-validato-20-facciate.md`; poi si aggiorna la riga della testata a «frontespizio–c. 10r». Se cambia una lezione si rigenerano il log B e il suo foglio:

```bash
python3 scripts/log_dal_diff.py A31 lotto-2 --livello B --segnatura "BCP 2 Qq A 31" --da 22 --scrivi log/A31/B-lotto-2.csv
```

```bash
python3 scripts/convalida.py prepara A31 lotto-2 --livello B --forza
```

## 1. Il motore e il riferimento divergono (16 luoghi)

Il motore riproduce 992 parole su 1010. Ogni divergenza è dichiarata: N8 è la maiuscola, N9 la punteggiatura, «segnalato» una forma che il motore lascia all'editore. Nessun errore cieco.

| luogo | motore | riferimento | classe | scelta |
|---|---|---|---|---|
| c. 5v, p. 1 | Madre, si | madre, sì | segnalato | madre, sì («sì ben», non concessivo) |
| c. 5v, p. 74 | Vita | vita | N8 | vita |
| c. 5v, p. 83 | Compagnia | compagnia | N8 | compagnia (rimanda a «essi padri») |
| c. 6r, p. 8 | Vita | vita | N8 | vita |
| c. 6v, p. 1 | Benedetto, | benedetto, | N8 | benedetto, (aggettivo di Dio) |
| c. 6v, p. 21 | ne | né | segnalato | né |
| c. 6v, p. 36 | Vita | vita | N8 | vita |
| c. 6v, p. 78 | se | sé | segnalato | sé |
| c. 9r, p. 74 | dall'Arcivescovo | dall'arcivescovo | N8 | dall'arcivescovo |
| c. 9v, p. 80 | Sotto | sotto | N8 | Sotto (vedi 1555., tabella 2) |
| c. 9v, p. 85 | San | san | N8 | san (padre san Benedetto) |
| c. 9v, p. 90 | professione: | professione, | N9 | professione, |
| c. 10r, p. 22 | Nostra | nostra | N8 | nostra |
| c. 10r, p. 42 | abbadessa. Nel | abbadessa, nel | N9+N8 | abbadessa, nel (relativa) |
| c. 10r, p. 88 | Nostra | nostra | N8 | nostra |
| c. 10r, p. 91 | Essendo | essendo | N8 | essendo (vedi 1576., tabella 2) |

## 2. Claude e Gemini concordano contro il riferimento (4 luoghi)

Sono i casi dubbi in testa al foglio `log/A31/convalida-lotto-2-B.xlsx` (P-001–P-004): si decidono qui, sul testo, prima della classe.

| luogo | passate | riferimento | modelli | eventi | scelta |
|---|---|---|---|---|---|
| c. 8r, p. 19 | ritirò | ritiro | Claude, Gemini | 3 | ritirò (passato remoto; decisione in `decisioni/A31/008r.json`) |
| c. 9v, p. 79 | 1555, | 1555. | Claude, Gemini | 3 | 1555. Sotto (cambia il soggetto: due periodi) |
| c. 10r, p. 90 | 1576, | 1576. | Claude, Gemini | 4 | 1576, essendo (il periodo prosegue a c. 10v) |
| c. 10r, p. 96 | 42 / 42, | 42. | Claude, Gemini | 4 | 42, (il periodo prosegue a c. 10v) |

## 3. Casi «non delegabile» sciolti nella collazione (3 luoghi)

| luogo | riferimento intorno al segnale | scelta |
|---|---|---|
| c. 5v, p. 78 | … il padre Iuenale Botero padre … | Iuenale (nome come nel manoscritto; «Iuvenale» è integrazione) |
| c. 9v, p. 79 | … del Signore 1555. sotto la … | 1555. Sotto |
| c. 10r, p. 90 | … nostra salute 1576. essendo essa … | 1576, essendo |

## Il testo

**(c. 5v)** madre, sì ben la più che infra le donne fu illustrata da Dio, con grandissime virtù fu essa madre essendo la minor di anni fu la maggior, nello spirito in breve diventò maestra di perfezione, essendo di tutte ammirata e seguita dando segni della sua futura santità. Fu delle prime che pigliò l'esercizi spirituali che donano essi padri con tanta perfezione e profitto che si fece una confessione generale di tutta la sua vita con il padre Iuenale Botero padre di essa compagnia uomo di molta santità. La fece con tanta sottigliezza che spese quattro mesi in esaminarse, con tutto ciò il confessore

**(c. 6r)** disse non trovarci in tutta la sua vita materia di peccato grave. Si diede del tutto a Dio con tanta mortificazione ed astinenza nel mangiare, vestire, ed in tutte le altre cose, che dava ammirazione a tutte quelle ci pratticavano, essendo umilissima data all'orazione, e solitudine, trattando il suo corpo con grande asprezza e rigori, che rare volte mangiava carne; e si racconta, che forzandola una volta suo padre a mangiar una pernice lo fece per obedire a suo padre ma pregò al Signore, che quella pernice le facesse qualche danno al corpo accioché, non la forzassero mai più a mangiar carne. Esaudilla Dio

**(c. 6v)** benedetto, perché le nacque subito una postema nel corpo, che li fece sette bucche e le diede molto che fare, né poteva mai guarirne, se non con molta astinenza. Onde non è meraviglia, che in vita sua non avesse mai tentazione alcuna sensuale, come ella stessa solea dire anzi n'era tanto lontana, che diceva di dubitare, di non poter forse perciò aver da Dio premio della sua castità, non le parendo di meritarlo, per non sentir in sé cosa contraria, a cui con la grazia sua ella potesse far resistenza; con tutto ciò trattava il suo corpo con gran rigore, essendo infiammata dall'amor del suo celeste sposo si voleva ligare

**(c. 7r)** con voto perpetuo in alcun monasterio. Ma vedendo che in Palermo, non se ne trovava nessuno che facesse l'osservanza stritta della loro regola, si mese in pensieri se potesse andare ad alcun romittorio per servire a Dio più strettamente. Scrisse di questi suoi pensieri al padre Pietro suo fratello il quale avea entrato nella sopradetta Compagnia di Gesù, il quale si trovava nella città di Messina. Le lettre dell'uno e l'altro capitarono nelle mani di Luiggi suo padre, li quali occultandole fece svanir ogni cosa. In questo tempo dui gentil uomini nobili di questa città fratelli ricchi, di buona condizione, di virtuosi costumi,

**(c. 7v)** domandaro a Luiggi per spose le sue due figlie cioè Lauria e Benedetta; piacendo il partito a Luiggi ed a tutti li parenti, volea concludere il matrimonio, avvisò le figlie e contentarse delle nozze. Il che inteso da Benedetta recusò gagliardamente dicendo esser più obligata di obedir la vocazione che Dio ci avea fatto chiamandola a sposarsi con lui in perpetua virginità, e non obedire a parenti, pigliando sposo terreno darsi alle vanità del mondo. Intesa questa sua resoluzione il padre, la strinse prima con prieghe, e poi con minaccie, acciò si contentasse, volendo in ogni modo concluder il matrimonio; ma la serva di Dio Benedetta

**(c. 8r)** resistendo fortemente con deliberazione di prima morire, che pigliare per sposo uomo terreno. In questa sua afflizione si ritiro in camera sola consigliandosi con Dio, pregandolo la soccorresse, liberandola da questo travaglio, dandoci grazia di sposarsi con lui in perpetua verginità e darsi tutta al suo servizio, desiderando morte sotto un povero tetto di religione, non pigliando mai sposo terreno come ci comandava suo padre. Fu subito esaudita da Dio venendoci una repentina infermità tanto grave, che la redusse in termino di morte, senza speranza di guarire per via di remedi umani. Stando cossì aggravata dal male, si vidde

**(c. 8v)** all'improviso, dui uomini vestiti di bianco dell'ordine dei padri Predicatori di grave e maestosa presenza, li quali cortesemente si accostaro a lei molto vicino coprendola tutta con un panno bianco in segno di vivere con pura verginità, dicendoci essere uno san Domenico, e l'altro san Vincenzo Ferrera, quello, essi santi ci dissero, lei per la sua umiltà non lo disse a nessuno. Partiti li dui santi subito Benedetta si ritrovò guarita ricevendo la perfetta sanità si levò dal letto infiammata di maggior fervore di farsi religiosa. Con questo miracolo testò il padre di constringerla più a matrimonio. Andò subito Benedetta a

**(c. 9r)** consultar ogni cosa con li padri della Compagnia di Gesù, dicendoci quello, che per la visione avea veduto, e come in confirmazione della verità avea guarito in un subito. Consultato prudentemente dalli padri, videndo il fervore di Benedetta e di altre donzelle vergini che avevano di servire a Dio in perfetto stato di religione, vedendo li monasteri di Palermo non ve ne essere nessuno che facesse la perfetta osservanza della sua regola; ottennero dall'arcivescovo di Palermo e suo vicario alli padri facoltà in luogo suo di proveder a queste donne, che bramavano di servire

**(c. 9v)** a Dio con stretta osservanza di un monasterio. Il che fatta prima una deligente consulta eligero il monasterio di San Giovanne del Riglione di questa città di Palermo quale era dell'ordine del padre san Benedetto pigliando quelle monache quali vi erano dentro, e le spartirono nell'altri monasteri dell'ordine del padre san Benedetto nella stessa città di Palermo. Restando il monasterio del Riglione vacuo. Entrò Benedetta con altre duodeci donne vergini con grandissimo fervore di spirito, nell'anno del Signore 1555. sotto la regola del padre san Benedetto fecero la lor professione, osservando con grandissima strettezza

**(c. 10r)** la regola, con esemplari virtù, sotto lo governo delli padri della Compagnia di Gesù. Sopra tutte fioriva con maraviglioso esempio la nostra Benedetta tanto essendo suddita quanto essendo superiora. Fu più volte maestra di novizi. Tre volte trovamo sia stata madre abbadessa, nel quale officio riluceva in lei l'umiltà, povertà, e confidanza in Dio, con tutte l'altre virtù, dove volava la sua fama per tutto. Concurrendo molte al monasterio mosse dalla devozione di lei. Vivendo in questo fervore e trovandosi nel governo di madre abbadessa nell'anno della nostra salute 1576. essendo essa madre di anni 42.
