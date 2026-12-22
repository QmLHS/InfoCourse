# Autovalutazione — matplotlib

**Lezione coperta:** `L11` — visualizzare i dati: il tipo del dato, le estetiche, il colore, la scelta del grafico, che cosa evitare, la coerenza di un gruppo; matplotlib: Figure, Axes e Axis, i tipi di grafico, rifinire e salvare

**Quando farla.** Da solo, **prima** della sessione `A06`. In aula la commentiamo insieme: chi arriva avendola fatta sa già su che cosa chiedere.

**Come funziona.** Due parti.

- **Otto domande a risposta multipla.** Sotto ciascuna trovi la risposta giusta **e il motivo per cui le altre sono sbagliate**: quelle spiegazioni sono la parte che insegna, quindi leggile anche quando hai indovinato. Rispondi **senza eseguire** il codice: la domanda è proprio prevedere che cosa disegna.
- **Cinque programmi da scrivere.** Ognuno finisce con un grafico salvato in un file. Il **controllo** dà i numeri che il programma deve stampare e dice che cosa si deve vedere nel grafico: **apri il file e guardalo**, perché un grafico sbagliato non dà errori.

**Non è un voto.** Serve a scoprire che cosa non sai prima che te lo chieda qualcun altro. Se sbagli, segna il numero e portalo in aula.

## I dati

Gli stessi quattro file del Ministero dell'Istruzione di `A05`, anno scolastico 2017/18, scuole statali, in `~/InfoCourse/03_FocusOnData/data/`. La descrizione delle colonne è in `A05_L10_autovalutazione.md`. Caricarli era l'oggetto di `A05`; qui il caricamento è dato, e si parte da questo blocco, in testa a ogni programma:

```python
import pathlib as pl
import pandas as pd
import matplotlib.pyplot as plt

dati = pl.Path.home() / "InfoCourse" / "03_FocusOnData" / "data"
dfClassi = pd.read_csv(dati / "ALUCORSOINDCLASTA20171820180831.csv.gz", dtype={"ANNOSCOLASTICO": str})
dfClassi["ALUNNI"] = dfClassi["ALUNNIMASCHI"] + dfClassi["ALUNNIFEMMINE"]
dfClassi["PERCLASSE"] = dfClassi["ALUNNI"] / dfClassi["CLASSI"]
dfCittadinanza = pd.read_csv(dati / "ALUITASTRACITSTA20171820180831.csv.gz", dtype={"ANNOSCOLASTICO": str})
dfAnagrafe = pd.read_csv(dati / "SCUANAGRAFESTAT20171820170901.csv.gz", dtype=str, na_values=["Non Disponibile"])
dfEta = pd.read_csv(dati / "ALUCORSOETASTA20171820180831.csv.gz", dtype={"ANNOSCOLASTICO": str})
lOrdini = ["SCUOLA PRIMARIA", "SCUOLA SECONDARIA I GRADO", "SCUOLA SECONDARIA II GRADO"]
print(dfClassi.shape, dfCittadinanza.shape, dfAnagrafe.shape, dfEta.shape)
```

```
(119106, 9) (122477, 9) (51216, 20) (326304, 6)
```

---

# Parte 1 — Domande

## 1 — L'età in prima superiore

```python
dfPrima = dfEta[(dfEta["ORDINESCUOLA"] == "SCUOLA SECONDARIA II GRADO") & (dfEta["ANNOCORSO"] == 1)]
sEta = dfPrima.groupby("FASCIAETA")["ALUNNI"].sum()

fig = plt.figure(figsize=(8, 3.5))
ax = fig.add_subplot(1, 1, 1)
ax.bar(sEta.index, sEta)
fig.savefig("eta.pdf")
```

Le fasce d'età del file, per la prima superiore, sono `< di 14 anni`, `14 anni`, `15 anni`, `16 anni`, `17 anni`, `18 anni`, `> di 18 anni` e `Non Classificabile`. In che ordine compaiono sull'asse x?

- **A** dalla più giovane alla più vecchia: `< di 14 anni`, `14 anni`, ..., `> di 18 anni`, `Non Classificabile`
- **B** `14 anni`, `15 anni`, ..., `18 anni`, `< di 14 anni`, `> di 18 anni`, `Non Classificabile`
- **C** dalla più numerosa alla meno numerosa
- **D** nell'ordine in cui le fasce compaiono la prima volta nel file

<details>
<summary>Mostra la risposta</summary>

**B**. `groupby` ordina i gruppi per chiave, e le chiavi qui sono **stringhe**: si confrontano carattere per carattere, e le cifre vengono prima di `<` e `>`, che vengono prima delle maiuscole. `< di 14 anni` finisce fra `18 anni` e `> di 18 anni`, e chi legge il grafico da sinistra a destra vede l'età salire, scendere e risalire.

Le fasce d'età sono un dato **qualitativo ordinato**, e l'ordine giusto non lo ricava pandas dai caratteri: lo si scrive in una lista e lo si impone con `sEta.loc[lFasce]` (`L11_a`, «Il tipo decide la scala»; è il programma 4).

- *A* — è l'ordine che serve, e non viene da solo;
- *C* — è l'ordine di `value_counts()`, non di `groupby`; e per un dato ordinato non sarebbe giusto comunque;
- *D* — `groupby` ordina, a meno di chiedergli `sort=False`. E l'ordine del file non ha niente a che fare con l'età.

</details>

---

## 2 — Quale grafico

La domanda è: **gli alunni per classe sono distribuiti in modo diverso nella primaria, nella secondaria di primo grado e in quella di secondo grado?** La colonna `PERCLASSE` ha un valore per scuola e anno di corso, 119106 in tutto. Quale grafico risponde?

- **A** tre barre, con la media di `PERCLASSE` di ciascun ordine
- **B** un box plot o un violin plot, un gruppo per ordine
- **C** una torta con tre fette, una per ordine
- **D** una linea che unisce le tre medie

<details>
<summary>Mostra la risposta</summary>

**B**. La domanda è sulla **distribuzione**, cioè su come sono sparsi i valori dentro ogni gruppo, e il box plot e il violin plot la mostrano un gruppo accanto all'altro: la mediana, la metà centrale dei valori, le code, i valori lontani (`L11_a`, «La distribuzione, gruppo per gruppo»).

- *A* — tre barre mostrano tre numeri: 18,1, 19,4 e 19,8. Dicono che le medie si somigliano, e niente sulla distribuzione: la primaria ha classi da 1 a 46 alunni, la secondaria di secondo grado una da 77. È il programma 2;
- *C* — una torta mostra le parti di un tutto, e le classi dei tre ordini non sono parti di niente: le tre medie sommate non vogliono dire nulla;
- *D* — la linea dice che fra un punto e l'altro c'è continuità, e fra la primaria e la secondaria di primo grado non c'è un «mezzo». E le medie restano tre numeri, come in *A*.

</details>

---

## 3 — Chi salva

``` python
fig = plt.figure(figsize=(6, 4))
ax = fig.add_subplot(1, 1, 1)
ax.hist(dfClassi["PERCLASSE"], bins=40)
ax.set_title("Alunni per classe")
ax.savefig("perclasse.pdf")
```

Che cosa succede?

- **A** viene salvato il grafico, con il titolo
- **B** viene salvato un file vuoto
- **C** `AttributeError: 'Axes' object has no attribute 'savefig'`
- **D** viene salvato solo l'istogramma, senza il titolo

<details>
<summary>Mostra la risposta</summary>

**C**. `savefig` è un metodo della **Figure**, non dell'**Axes**: il file è la Figure intera, con tutti gli Axes che contiene, e un Axes non sa salvarsi da solo. La riga giusta è `fig.savefig("perclasse.pdf")`.

La regola per non sbagliare: **disegnare e mettere etichette si fa su `ax`**, perché riguarda un grafico; **sistemare i margini e salvare si fa su `fig`**, perché riguarda il foglio (`L11_b`, «Figure, Axes, Axis»).

- *A*, *D* — il programma si ferma all'ultima riga, e non salva niente;
- *B* — un file vuoto è il risultato di un altro errore: `plt.savefig` chiamato **dopo** `plt.show()`, quando la figura è già stata chiusa.

</details>

---

## 4 — La regione in cima

```python
dfScuole = pd.merge(dfClassi, dfAnagrafe[["CODICESCUOLA", "REGIONE"]],
                    on="CODICESCUOLA", how="inner", validate="m:1")
sRegioni = dfScuole.groupby("REGIONE")["ALUNNI"].sum().sort_values(ascending=False)

fig = plt.figure(figsize=(6, 5))
ax = fig.add_subplot(1, 1, 1)
ax.barh(sRegioni.index, sRegioni)
fig.savefig("regioni.pdf")
```

Quale regione compare **in cima** al grafico?

- **A** la Lombardia, che ha più alunni
- **B** il Molise, che ne ha meno
- **C** l'Abruzzo, la prima in ordine alfabetico
- **D** il Veneto, l'ultima in ordine alfabetico

<details>
<summary>Mostra la risposta</summary>

**B**. `sort_values(ascending=False)` mette la Lombardia nella prima riga e il Molise nell'ultima; `barh` disegna la prima riga **in basso**, vicino all'origine dell'asse y, e sale. La classifica esce capovolta: il Molise in cima, la Lombardia in fondo.

Per avere la regione più grande in cima si ordina in modo **crescente**, `sort_values()`, oppure si lascia l'ordine decrescente e si aggiunge `ax.invert_yaxis()` (`L11_b`, «Barre orizzontali»).

- *A* — è quello che si voleva, e che il codice non fa;
- *C*, *D* — l'ordine alfabetico è quello di `groupby`, ma `sort_values` lo ha sostituito con quello per valore.

</details>

---

## 5 — La scatola che manca

Gli alunni per classe, calcolati unendo la cittadinanza alle classi. Nel file delle classi l'anno di corso si chiama `ANNOCORSOCLASSE`, e lo si rinomina:

```python
dfC = dfClassi.rename(columns={"ANNOCORSOCLASSE": "ANNOCORSO"})
dfUnione = pd.merge(dfCittadinanza, dfC[["CODICESCUOLA", "ANNOCORSO", "CLASSI"]],
                    on=["CODICESCUOLA", "ANNOCORSO"], how="left", validate="1:1")
dfUnione["PERCLASSE"] = dfUnione["ALUNNI"] / dfUnione["CLASSI"]

lGruppi = []
for sOrdine in lOrdini:
    lGruppi.append(dfUnione.loc[dfUnione["ORDINESCUOLA"] == sOrdine, "PERCLASSE"])

fig = plt.figure(figsize=(7, 4))
ax = fig.add_subplot(1, 1, 1)
ax.boxplot(lGruppi, tick_labels=["primaria", "sec. I grado", "sec. II grado"])
fig.savefig("unione.pdf")
```

Il grafico mostra due scatole: la primaria ha l'etichetta, ma non la scatola. Perché?

- **A** la primaria ha troppe righe, e `boxplot` non la disegna
- **B** nella primaria `PERCLASSE` ha dei mancanti, e `boxplot` non disegna un gruppo che contiene un `NaN`
- **C** `boxplot` disegna al massimo due gruppi
- **D** nella primaria `PERCLASSE` vale sempre lo stesso numero, e la scatola è schiacciata in una riga

<details>
<summary>Mostra la risposta</summary>

**B**, e il `NaN` viene dal merge. Nella cittadinanza la primaria ha gli anni di corso da 1 a 5; nel file delle classi ha anche il **7**, le pluriclassi (`A05`). Gli alunni delle pluriclassi, nella cittadinanza, sono divisi fra gli anni da 1 a 5, e per 4651 righe della primaria non c'è una riga delle classi con lo stesso anno di corso: con `how="left"` restano, con `CLASSI` mancante, e `PERCLASSE` diventa `NaN`.

`boxplot` non dà errore e non avvisa: lascia il posto vuoto (`L11_b`, «Box plot»). Due correzioni, che rispondono a due domande diverse: `dropna()` su ogni gruppo disegna la scatola con le righe che hanno le classi; `how="inner"` toglie le righe senza classi già nel merge. In tutti e due i casi le pluriclassi restano fuori, e va detto.

- *A* — 72553 righe sono poche per `boxplot`, che ne disegna milioni;
- *C* — `boxplot` disegna tanti gruppi quanti sono gli elementi della lista;
- *D* — una scatola schiacciata si vedrebbe, come una riga orizzontale; qui non c'è niente.

</details>

---

## 6 — Le alunne

```python
sFemmine = dfClassi.groupby("ORDINESCUOLA")["ALUNNIFEMMINE"].sum()
sTotale = dfClassi.groupby("ORDINESCUOLA")["ALUNNI"].sum()
sPerc = sFemmine / sTotale * 100
print(sPerc.round(2).tolist())

fig = plt.figure(figsize=(5, 4))
ax = fig.add_subplot(1, 1, 1)
ax.bar(["primaria", "sec. I grado", "sec. II grado"], sPerc)
ax.set_ylim(48, 49)
ax.set_ylabel("alunne (%)")
fig.savefig("femmine.pdf")
```

```
[48.42, 48.15, 48.78]
```

Che cosa vede chi guarda il grafico, e che cosa bisogna fare?

- **A** niente da cambiare: `set_ylim` ingrandisce le differenze e le rende leggibili
- **B** la barra della secondaria di secondo grado è cinque volte quella di primo grado, e la differenza è di 0,6 punti: le barre devono partire da zero, e se interessa la differenza si usano dei punti
- **C** sono percentuali, quindi serve una torta
- **D** le barre vanno orizzontali, con `barh`

<details>
<summary>Mostra la risposta</summary>

**B**. Una barra si legge dalla sua **lunghezza**, e con l'asse che parte da 48 le lunghezze sono 0,42, 0,15 e 0,78: la terza è più di cinque volte la seconda, per una differenza di 0,63 punti percentuali. Le barre partono da zero, sempre (`L11_a`, «Le barre partono da zero»).

Se la domanda è proprio la differenza fra 48,15 e 48,78, si usano dei **punti**: un punto si legge dalla **posizione**, e la posizione non ha bisogno dello zero.

- *A* — rendere leggibile una differenza piccola facendola sembrare grande è il modo più comune di mentire con un grafico, anche senza volerlo;
- *C* — le tre percentuali non sono le parti di un tutto: sommate fanno 145, non 100;
- *D* — con `barh` l'asse che non parte da zero è lo stesso errore, girato di novanta gradi.

</details>

---

## 7 — Il colore

Si vuole colorare ogni provincia italiana, su una mappa, secondo **la percentuale di alunni non italiani** delle sue scuole. Quale scala di colore?

- **A** `jet`, l'arcobaleno: ha molti colori, e si distinguono bene valori vicini
- **B** una scala sequenziale, come `viridis`: dal chiaro allo scuro al crescere della percentuale
- **C** una scala divergente, con il bianco al 50%
- **D** una scala qualitativa, un colore diverso per provincia

<details>
<summary>Mostra la risposta</summary>

**B**. La percentuale è un dato **quantitativo**, con un più e un meno, e va su una scala che ha un più e un meno: la luminosità. `viridis` è anche **percettivamente uniforme**, cioè passi uguali nei dati sono passi uguali nel colore, e si legge anche in bianco e nero e con la deuteranopia (`L11_a`, «Il colore»).

- *A* — l'arcobaleno non ha un ordine che l'occhio legga da solo, il giallo sembra più chiaro del verde e dell'azzurro che gli stanno intorno, e il passaggio da un colore all'altro disegna **confini che nei dati non ci sono**;
- *C* — una scala divergente serve quando un valore di mezzo ha un significato, e i due lati sono due cose diverse. Il 50% qui non vuol dire niente: le province vanno dall'1,4% del Medio Campidano al 26,1% di Prato. Sarebbe giusta per **lo scarto dalla media nazionale**, con il bianco allo zero;
- *D* — una scala qualitativa distingue le categorie senza ordinarle: due province con il 10% avrebbero due colori diversi.

</details>

---

## 8 — Due grafici, un report

Due grafici dello stesso report:

``` python
fig = plt.figure(figsize=(10, 4))
ax1 = fig.add_subplot(1, 2, 1)
ax2 = fig.add_subplot(1, 2, 2)
ax1.plot(lAnni, lFemminePrimaria, label="femmine")
ax1.plot(lAnni, lMaschiPrimaria, label="maschi")
ax2.plot(lAnni, lMaschiSecondaria, label="maschi")
ax2.plot(lAnni, lFemmineSecondaria, label="femmine")
ax1.legend()
ax2.legend()
```

Nessun colore è indicato. Che cosa c'è che non va?

- **A** niente: ogni grafico ha la sua legenda, e la legenda dice quale linea è quale
- **B** nel primo grafico le femmine sono blu, nel secondo sono arancio: matplotlib assegna i colori nell'ordine delle chiamate, e l'ordine è cambiato
- **C** i due grafici hanno colori uguali, perché matplotlib usa sempre gli stessi
- **D** manca `sharey=ax1`, ed è l'unico problema

<details>
<summary>Mostra la risposta</summary>

**B**. Senza `color=`, ogni Axes dà alla prima linea il primo colore della sua sequenza, blu, alla seconda il secondo, arancio. Nel primo grafico la prima linea sono le femmine, nel secondo i maschi: lo stesso colore vuol dire due cose diverse a pochi centimetri di distanza. Il lettore impara i colori dal primo grafico e li applica al secondo, e sbaglia (`L11_a`, «Un grafico in un gruppo»).

La correzione è scrivere le scelte **una volta sola**, in un dizionario di dizionari, e leggerle da lì in tutti e due i grafici (`L11_b`, «Le scelte in un dizionario»; è il programma 5):

```
dStile = {"femmine": {"colore": "#E69F00", "marker": "o"},
          "maschi": {"colore": "#0072B2", "marker": "s"}}
```

- *A* — la legenda è giusta in tutti e due, ma chi guarda non la rilegge a ogni grafico: guarda il colore;
- *C* — i colori della sequenza sono sempre gli stessi, ma vanno alle linee nell'ordine in cui le si disegna;
- *D* — `sharey` darebbe la stessa scala, e servirebbe se i due grafici si dovessero confrontare; ma i colori resterebbero scambiati.

</details>

---

# Parte 2 — Programmi

Ogni programma va scritto in un suo file, per esempio `a06_p1.py`, con in testa il blocco dei dati, ed eseguito con `python3 a06_p1.py`. Dove il programma chiede di spiegare qualcosa, la risposta va scritta come commento nel codice.

Ogni grafico ha titolo e nomi degli assi con l'unità, `fig.tight_layout()` prima di salvare, e va **aperto e guardato** dopo il salvataggio.

## Programma 1 — Le regioni

1. Aggiungi a `dfClassi` la regione della scuola, con un merge con l'anagrafe, e controlla che nessuna riga sia andata persa.
2. Somma gli alunni per regione e disegnali con barre orizzontali: **la regione con più alunni in cima**, i valori in migliaia.
3. Stampa quante barre ci sono. Quali regioni mancano, e perché?

**Controllo:** **119106** righe dopo il merge, come prima; **18** barre, con la Lombardia in cima, **1059,8** migliaia, e il Molise in fondo, **32,8**.

<details>
<summary>Mostra la soluzione</summary>

```python
dfScuole = pd.merge(dfClassi, dfAnagrafe[["CODICESCUOLA", "REGIONE"]],
                    on="CODICESCUOLA", how="inner", validate="m:1")
sRegioni = dfScuole.groupby("REGIONE")["ALUNNI"].sum().sort_values()
iBarre = len(sRegioni)
print(dfScuole.shape[0], iBarre)
print(sRegioni.iloc[[-1, 0]].to_dict())

fig = plt.figure(figsize=(7, 5.5))
ax = fig.add_subplot(1, 1, 1)
ax.barh(sRegioni.index, sRegioni / 1000)
ax.set_title("Alunni delle scuole statali per regione, 2017/18")
ax.set_xlabel("alunni (migliaia)")
fig.tight_layout()
fig.savefig("a06_p1.pdf")

# Mancano Valle d'Aosta e Trentino-Alto Adige: le loro scuole dipendono dalla Regione
# e dalle Province autonome, e non sono nei dati del Ministero (A05, programma 4).
```

```
119106 18
{'LOMBARDIA': 1059793, 'MOLISE': 32785}
```

![](images/L11_a06_p1.png)

Tre punti dove si sbaglia:

- **il controllo del merge**: `how="inner"` toglie le righe senza corrispondenza **senza dirlo**. Confrontare il numero di righe prima e dopo è il modo di sapere che non è successo; `validate="m:1"` controlla che ogni scuola abbia una sola riga nell'anagrafe;
- **l'ordine**: crescente, perché `barh` mette la prima riga in basso (domanda 4);
- **le migliaia**: dividere per mille i valori e scriverlo nel nome dell'asse. Senza, matplotlib scrive `1e6` in un angolo dell'asse, e quasi nessuno lo vede.

</details>

---

## Programma 2 — Alunni per classe

1. Disegna l'istogramma di `PERCLASSE` per la **primaria**, con classi larghe un alunno: `bins=range(0, 48)`.
2. Stampa quante righe della primaria hanno meno di 10 alunni per classe.
3. In una seconda figura, disegna affiancati il box plot e il violin plot di `PERCLASSE` per i tre ordini di scuola, **con la stessa scala**, e i nomi degli ordini sotto ciascun gruppo.
4. Quale ordine ha la mediana più alta? Dove si vede la classe da 77 alunni di `A05`?

**Controllo:** **4362** righe della primaria sotto i 10 alunni per classe; mediane **19,0**, **20,4** e **20,0**; massimi **46**, **33,7** e **77**.

<details>
<summary>Mostra la soluzione</summary>

```python
sPrimaria = dfClassi.loc[dfClassi["ORDINESCUOLA"] == "SCUOLA PRIMARIA", "PERCLASSE"]
iPiccole = (sPrimaria < 10).sum()
print(iPiccole)

fig = plt.figure(figsize=(7, 3.5))
ax = fig.add_subplot(1, 1, 1)
ax.hist(sPrimaria, bins=range(0, 48))
ax.set_title("Scuola primaria: alunni per classe, 2017/18")
ax.set_xlabel("alunni per classe")
ax.set_ylabel("scuole e anni di corso")
fig.tight_layout()
fig.savefig("a06_p2_hist.pdf")

lNomi = ["primaria", "sec. I grado", "sec. II grado"]
lGruppi = []
for sOrdine in lOrdini:
    sGruppo = dfClassi.loc[dfClassi["ORDINESCUOLA"] == sOrdine, "PERCLASSE"]
    lGruppi.append(sGruppo.dropna())
    print(sOrdine, round(sGruppo.median(), 1), round(sGruppo.max(), 1))

fig = plt.figure(figsize=(10, 4))
ax1 = fig.add_subplot(1, 2, 1)
ax2 = fig.add_subplot(1, 2, 2, sharey=ax1)
ax1.boxplot(lGruppi, tick_labels=lNomi)
ax2.violinplot(lGruppi)
ax2.set_xticks(range(1, 4), lNomi)
ax1.set_title("box plot")
ax2.set_title("violin plot")
ax1.set_ylabel("alunni per classe")
fig.suptitle("Alunni per classe, per ordine di scuola, 2017/18")
fig.tight_layout()
fig.savefig("a06_p2_box.pdf")
```

```
4362
SCUOLA PRIMARIA 19.0 46.0
SCUOLA SECONDARIA I GRADO 20.4 33.7
SCUOLA SECONDARIA II GRADO 20.0 77.0
```

![](images/L11_a06_p2_hist.png)

![](images/L11_a06_p2_box.png)

**L'istogramma non è simmetrico**: un picco attorno ai 20–22 alunni, una coda lunga verso sinistra, fatta di classi piccole, e quasi niente oltre i 28. La media, 18,1, sta a sinistra del picco proprio per quella coda: è il motivo per cui un numero solo, come nella domanda 2, non basta.

**La mediana più alta è della secondaria di primo grado**, 20,4, di poco. La classe da 77 alunni è il cerchio più in alto della secondaria di secondo grado, staccato da tutti gli altri. Nel violin plot è soltanto la fine della linea verticale: il violino mostra bene **la forma** della parte centrale, ma i valori estremi li riduce a una linea sottile, e i molti cerchi sopra i 32 alunni del box plot spariscono. Un buon motivo per guardarli tutti e due.

`dropna()` qui non toglie niente, perché `PERCLASSE` non ha mancanti; ma è l'abitudine giusta (domanda 5).

</details>

---

## Programma 3 — La cittadinanza, anno dopo anno

1. Dalla cittadinanza togli il sesto anno della secondaria di secondo grado, e spiega in un commento perché.
2. Calcola, per ogni ordine di scuola e anno di corso, la percentuale di alunni con cittadinanza non italiana.
3. Disegna tre linee sullo stesso grafico, una per ordine, con l'anno di corso sull'asse x e la legenda.
4. In una seconda figura, metti i tredici anni di scuola su **un asse solo**: aggiungi la colonna `ANNOSCUOLA`, l'anno di corso più 0 per la primaria, 5 per la secondaria di primo grado e 8 per quella di secondo grado, con lo scarto preso da un dizionario. Tre linee, una per ordine, sullo stesso asse da 1 a 13.
5. Che cosa dice il secondo grafico che il primo nascondeva?

**Controllo:** **12,6%** in prima elementare, **10,9%** in quinta elementare e in prima media, **9,6%** in terza media, **9,4%** in prima superiore, **5,5%** in quinta superiore.

<details>
<summary>Mostra la soluzione</summary>

```python
# Il sesto anno esiste solo in pochi istituti, 251 alunni in Italia: non e' un anno di corso
# confrontabile con gli altri, e su 251 alunni una percentuale non vuol dire molto.
dfCitt = dfCittadinanza[dfCittadinanza["ANNOCORSO"] <= 5]
dfPerc = dfCitt.groupby(["ORDINESCUOLA", "ANNOCORSO"], as_index=False)[
    ["ALUNNI", "ALUNNICITTADINANZANONITALIANA"]].sum()
dfPerc["PERC"] = dfPerc["ALUNNICITTADINANZANONITALIANA"] / dfPerc["ALUNNI"] * 100
print(dfPerc["PERC"].round(1).tolist())

dNomi = {"SCUOLA PRIMARIA": "primaria", "SCUOLA SECONDARIA I GRADO": "secondaria di I grado",
         "SCUOLA SECONDARIA II GRADO": "secondaria di II grado"}

fig = plt.figure(figsize=(6, 4))
ax = fig.add_subplot(1, 1, 1)
for sOrdine in lOrdini:
    dfO = dfPerc[dfPerc["ORDINESCUOLA"] == sOrdine]
    ax.plot(dfO["ANNOCORSO"], dfO["PERC"], marker="o", label=dNomi[sOrdine])
ax.set_xticks(range(1, 6))
ax.set_title("Alunni non italiani, per anno di corso, 2017/18")
ax.set_xlabel("anno di corso")
ax.set_ylabel("alunni non italiani (%)")
ax.legend()
fig.tight_layout()
fig.savefig("a06_p3_a.pdf")

dScarto = {"SCUOLA PRIMARIA": 0, "SCUOLA SECONDARIA I GRADO": 5, "SCUOLA SECONDARIA II GRADO": 8}
dfPerc["ANNOSCUOLA"] = dfPerc["ANNOCORSO"] + dfPerc["ORDINESCUOLA"].map(dScarto)

fig = plt.figure(figsize=(8, 4))
ax = fig.add_subplot(1, 1, 1)
for sOrdine in lOrdini:
    dfO = dfPerc[dfPerc["ORDINESCUOLA"] == sOrdine]
    ax.plot(dfO["ANNOSCUOLA"], dfO["PERC"], marker="o", label=dNomi[sOrdine])
ax.set_xticks(range(1, 14))
ax.set_ylim(0, 14)
ax.set_title("Alunni non italiani, nei tredici anni di scuola, 2017/18")
ax.set_xlabel("anno di scuola, dalla prima elementare")
ax.set_ylabel("alunni non italiani (%)")
ax.legend()
fig.tight_layout()
fig.savefig("a06_p3_b.pdf")
```

```
[12.6, 11.8, 11.8, 11.4, 10.9, 10.9, 10.4, 9.6, 9.4, 7.9, 7.3, 6.3, 5.5]
```

![](images/L11_a06_p3_a.png)

![](images/L11_a06_p3_b.png)

**Il primo grafico mette uno sopra l'altro anni che non si confrontano**: la prima elementare, la prima media e la prima superiore sono tutte in «1», e l'occhio legge tre andamenti separati. **Il secondo mostra un andamento solo**, che scende senza salti per tredici anni, dal 12,6% al 5,5%, e i tre ordini si raccordano: la quinta elementare e la prima media hanno lo stesso 10,9%.

Il grafico dice **che cosa** succede, non **perché**. Le spiegazioni possibili sono diverse: le classi più giovani hanno più figli di genitori stranieri, chi cresce in Italia prende la cittadinanza, chi non è italiano lascia la scuola prima. Distinguerle richiede altri dati, e il grafico serve a fare la domanda.

`set_ylim(0, 14)` qui è una scelta, non un obbligo: con le linee l'asse può non partire da zero, ma partendo da zero si vede che la percentuale si **dimezza**.

</details>

---

## Programma 4 — L'età in prima superiore

1. Somma gli alunni per fascia d'età, per il primo anno della secondaria di secondo grado.
2. Disegnali con barre verticali, **nell'ordine delle età**, da `< di 14 anni` a `> di 18 anni`, lasciando fuori `Non Classificabile`. L'ordine va scritto in una lista.
3. Stampa la percentuale di alunni con l'età regolare, 14 anni, quella dei più giovani e quella dei più grandi, sul totale degli alunni del primo anno.

**Controllo:** **579015** alunni, di cui uno non classificabile; **73,2%** di 14 anni, **7,5%** più giovani, **19,2%** più grandi.

<details>
<summary>Mostra la soluzione</summary>

```python
dfPrima = dfEta[(dfEta["ORDINESCUOLA"] == "SCUOLA SECONDARIA II GRADO") & (dfEta["ANNOCORSO"] == 1)]
sEta = dfPrima.groupby("FASCIAETA")["ALUNNI"].sum()
iTotale = sEta.sum()
print(iTotale, sEta["Non Classificabile"])

lFasce = ["< di 14 anni", "14 anni", "15 anni", "16 anni", "17 anni", "18 anni", "> di 18 anni"]
sOrdinata = sEta.loc[lFasce]
sPerc = sOrdinata / iTotale * 100
fRegolari = sPerc["14 anni"]
fGiovani = sPerc["< di 14 anni"]
fGrandi = sPerc.loc[["15 anni", "16 anni", "17 anni", "18 anni", "> di 18 anni"]].sum()
print(round(fRegolari, 1), round(fGiovani, 1), round(fGrandi, 1))

fig = plt.figure(figsize=(7, 3.8))
ax = fig.add_subplot(1, 1, 1)
ax.bar(sOrdinata.index, sOrdinata / 1000)
ax.set_title("Prima superiore: l'età degli alunni, 2017/18")
ax.set_ylabel("alunni (migliaia)")
fig.tight_layout()
fig.savefig("a06_p4.pdf")
```

```
579015 1
73.2 7.5 19.2
```

![](images/L11_a06_p4.png)

**`sEta.loc[lFasce]`** prende le righe nell'ordine della lista: è il modo di imporre l'ordine di un dato qualitativo ordinato (domanda 1). Se nella lista ci fosse una fascia che non esiste, `loc` si fermerebbe con un `KeyError`, ed è un controllo in più.

**Il totale comprende il non classificabile**: la domanda è sul totale degli alunni, e le tre percentuali sommano a 99,99, non a 100. Con un alunno su mezzo milione la differenza non si vede; con un file meno pulito potrebbe essere il 5%, e andrebbe detto.

Le barre qui sono giuste anche se le fasce sono categorie, perché ciascuna è un conteggio. Un istogramma non si potrebbe fare: le fasce `< di 14 anni` e `> di 18 anni` non hanno una larghezza.

</details>

---

## Programma 5 — Dall'immagine al codice

Riproduci questo grafico:

![](images/L11_a06_p5.png)

1. Prima di scrivere codice, descrivi il grafico in un commento: quanti Axes, che cosa c'è sugli assi, che cosa dicono colore e forma, che cosa condividono i pannelli.
2. Scrivi le scelte di colore, forma e nome delle due serie **una volta sola**, in un dizionario di dizionari, e usale in tutti e tre i pannelli.
3. Le pluriclassi (anno di corso 7) e il sesto anno delle superiori sono esclusi: spiega in un commento perché.
4. In quale anno le alunne superano gli alunni? Di quanto calano gli uni e le altre dalla prima alla quinta superiore?

**Controllo:** in quinta superiore **226259** alunne e **222821** alunni; dalla prima alla quinta superiore gli alunni calano del **27%**, le alunne del **17%**.

<details>
<summary>Mostra la soluzione</summary>

```python
# Tre Axes affiancati, uno per ordine di scuola, con la stessa scala sull'asse y.
# Sull'asse x l'anno di corso, sull'asse y gli alunni in migliaia.
# Due serie per pannello, alunne e alunni: il colore e la forma dei punti distinguono le serie,
# e sono gli stessi nei tre pannelli.
# Le pluriclassi raccolgono piu' anni di corso in una classe: non hanno un posto sull'asse.
# Il sesto anno ha 251 alunni: una serie di un punto solo, schiacciata sullo zero.
dfAnni = dfClassi[(dfClassi["ANNOCORSOCLASSE"] != 7) & (dfClassi["ANNOCORSOCLASSE"] <= 5)]
dfSesso = dfAnni.groupby(["ORDINESCUOLA", "ANNOCORSOCLASSE"], as_index=False)[
    ["ALUNNIFEMMINE", "ALUNNIMASCHI"]].sum()

dStile = {
    "ALUNNIFEMMINE": {"etichetta": "alunne", "colore": "#E69F00", "marker": "o"},
    "ALUNNIMASCHI": {"etichetta": "alunni", "colore": "#0072B2", "marker": "s"},
}
dTitoli = {"SCUOLA PRIMARIA": "primaria", "SCUOLA SECONDARIA I GRADO": "secondaria di I grado",
           "SCUOLA SECONDARIA II GRADO": "secondaria di II grado"}

fig = plt.figure(figsize=(11, 3.8))
ax1 = fig.add_subplot(1, 3, 1)
ax2 = fig.add_subplot(1, 3, 2, sharey=ax1)
ax3 = fig.add_subplot(1, 3, 3, sharey=ax1)
dAx = {"SCUOLA PRIMARIA": ax1, "SCUOLA SECONDARIA I GRADO": ax2, "SCUOLA SECONDARIA II GRADO": ax3}
for sOrdine in lOrdini:
    dfO = dfSesso[dfSesso["ORDINESCUOLA"] == sOrdine]
    ax = dAx[sOrdine]
    for sColonna in dStile:
        dS = dStile[sColonna]
        ax.plot(dfO["ANNOCORSOCLASSE"], dfO[sColonna] / 1000, label=dS["etichetta"],
                color=dS["colore"], marker=dS["marker"])
    ax.set_xticks(dfO["ANNOCORSOCLASSE"])
    ax.set_title(dTitoli[sOrdine])
    ax.set_xlabel("anno di corso")
ax1.set_ylabel("migliaia")
ax1.legend()
fig.suptitle("Alunne e alunni delle scuole statali, 2017/18")
fig.tight_layout()
fig.savefig("a06_p5.pdf")

dfSup = dfSesso[dfSesso["ORDINESCUOLA"] == "SCUOLA SECONDARIA II GRADO"]
sPrimo = dfSup[dfSup["ANNOCORSOCLASSE"] == 1].iloc[0]
sQuinto = dfSup[dfSup["ANNOCORSOCLASSE"] == 5].iloc[0]
print(sQuinto["ALUNNIFEMMINE"], sQuinto["ALUNNIMASCHI"])
fCaloMaschi = (1 - sQuinto["ALUNNIMASCHI"] / sPrimo["ALUNNIMASCHI"]) * 100
fCaloFemmine = (1 - sQuinto["ALUNNIFEMMINE"] / sPrimo["ALUNNIFEMMINE"]) * 100
print(round(fCaloMaschi), round(fCaloFemmine))
```

```
226259 222821
27 17
```

**Le alunne superano gli alunni solo in quinta superiore**, l'unico punto in cui le due linee si incrociano. In tutti gli altri anni gli alunni sono di più, come nelle nascite. Dalla prima alla quinta superiore escono dal conto **un alunno su quattro** e **un'alunna su sei**: il grafico lo fa vedere come due linee che scendono con pendenze diverse, la tabella come due colonne di numeri.

**Un dizionario per gli Axes e uno per lo stile**, come in `L11_esercizi`, esercizio 14: il ciclo esterno sceglie il pannello, quello interno disegna le due serie con le stesse scelte. La legenda basta in un pannello solo, perché le scelte sono le stesse in tutti e tre: è il vantaggio della coerenza.

**`sharey`** fa vedere che le superiori partono più in alto e finiscono più in basso di tutti gli altri anni. Senza, ogni pannello avrebbe la sua scala, e le tre coppie di linee sembrerebbero della stessa altezza.

</details>

---

## Che cosa portare in aula

Segna i numeri che hai sbagliato, e i programmi che non danno il controllo. Se sono raggruppati, dicono qualcosa:

| se hai sbagliato | rivedi |
|:---|:---|
| 1, programma 4 | il tipo del dato e l'ordine: un dato ordinato si ordina con una lista, non con i caratteri — `L11_a` *Il dato* |
| 2, 7 | dalla domanda al grafico, e il colore che segue il tipo del dato — `L11_a` *Scegliere* e *Colore* |
| 3 | Figure, Axes e Axis: che cosa si fa su `fig` e che cosa su `ax` — `L11_b` *Struttura* |
| 4, programma 1 | `barh` e l'ordine delle righe — `L11_b` *Grafici*; `L11_esercizi`, esercizio 5 |
| 5, programma 2 | il box plot, il violin plot e i mancanti; i mancanti che nascono da un merge — `L11_b` *Grafici*; `L10_d` |
| 6 | le barre partono da zero — `L11_a` *Evitare* |
| 8, programmi 3 e 5 | un gruppo di grafici: le stesse scelte, un dizionario, `sharey` — `L11_a` *Insieme*, `L11_b` *Rifinire* |
