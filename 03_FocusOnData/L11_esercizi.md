# Esercizi — matplotlib

**Lezione coperta:** `L11` — il tipo del dato, le estetiche, la scelta del grafico, che cosa evitare, la coerenza di un gruppo di grafici; matplotlib: Figure, Axes e Axis, linee, dispersioni, barre, istogrammi, box plot e violin plot, rifinire e salvare

pandas è dato per saputo. Il nuovo è **scegliere prima di scrivere**: che domanda si fa, che tipo di dato si ha, quale grafico risponde. E poi **guardare il risultato**, perché matplotlib non dà errore quando un grafico è sbagliato: disegna quello che gli si chiede.

**Come si lavora.** Tre gradini, come per le schede precedenti: prima **leggere e scegliere**, poi **trovare** l'errore, infine **scrivere**. Le soluzioni sono sotto ogni esercizio: apritele dopo aver provato.

**Il primo gradino lavora su una tabella piccola**, scritta direttamente nel codice: una settimana di febbraio, con la minima, la massima e l'evento del giorno. Con sette righe ogni grafico si controlla a mente. Mettete questo blocco in testa a ogni script:

```python
import pathlib as pl
import pandas as pd
import matplotlib.pyplot as plt

dfSettimana = pd.DataFrame({
    "giorno": ["lun", "mar", "mer", "gio", "ven", "sab", "dom"],
    "minima": [2, 4, 3, -1, 0, 5, 6],
    "massima": [9, 12, 10, 6, 8, 13, 15],
    "evento": ["nebbia", "pioggia", "pioggia", "nessuno", "nebbia", "pioggia", "nessuno"],
})
```

**Il secondo e il terzo gradino lavorano sul meteo di Milano del 2013 e del 2015**: i deck e la dispensa usano il 2014, qui si cambia anno. I due file si caricano una volta, in un dizionario che ha l'anno come chiave:

```python
dati = pl.Path.home() / "InfoCourse" / "03_FocusOnData" / "data"
dMeteo = {}
for iAnno in [2013, 2015]:
    dfAnno = pd.read_csv(dati / f"MeteoMilano{iAnno}.csv")
    dfAnno.columns = dfAnno.columns.str.strip()
    dfAnno["CET"] = pd.to_datetime(dfAnno["CET"])
    dfAnno["mese"] = dfAnno["CET"].dt.month
    dMeteo[iAnno] = dfAnno
    print(iAnno, dfAnno.shape)
lMesi = ["gen", "feb", "mar", "apr", "mag", "giu",
         "lug", "ago", "set", "ott", "nov", "dic"]
```

```
2013 (365, 24)
2015 (350, 24)
```

Il 2015 ha 350 righe, non 365: il file si ferma il 16 dicembre (`L10_esercizi`, esercizio 11). Ricordatevelo quando un grafico mostra dicembre.

**Ogni grafico finisce con `savefig`, e il file salvato si apre e si guarda.** Gli errori di questa scheda si vedono lì, non nel terminale.

---

## Gradino 1 — leggere e scegliere

## Esercizio 1 — Di che tipo è (difficoltà: •)

Per ogni colonna del meteo dite **di che tipo è** (quantitativo continuo o discreto, qualitativo ordinato o non ordinato, data e ora, ciclico) e **quale estetica** le si addice se la si vuole rappresentare con il colore: una scala sequenziale, divergente, ciclica, o colori distinti.

1. `Temperatura minC`
2. `CloudCover`, gli ottavi di cielo coperto
3. `Eventi`
4. `CET`
5. `WindDirDegrees`, la direzione del vento in gradi
6. lo scarto della temperatura media del giorno dalla media del suo mese
7. la stagione, costruita dal mese

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

| Colonna | Tipo | Con il colore |
|:---|:---|:---|
| `Temperatura minC` | quantitativo continuo | scala sequenziale, da chiaro a scuro |
| `CloudCover` | quantitativo discreto: un conteggio, da 1 a 8 | scala sequenziale, con otto gradini |
| `Eventi` | qualitativo non ordinato | colori distinti, uno per evento |
| `CET` | data e ora | di solito non va sul colore: va sull'asse x |
| `WindDirDegrees` | ciclico | scala ciclica: 0 e 360 sono lo stesso nord |
| lo scarto dalla media | quantitativo continuo, con uno zero che conta | scala divergente: sotto la media un colore, sopra l'altro, bianco allo zero |
| la stagione | qualitativo ordinato, e ciclico: dopo l'autunno torna l'inverno | colori distinti, in un ordine fisso |

**Il `dtype` non basta.** `CloudCover` è letto come `float64`, perché ha dei mancanti, ma è un conteggio; `WindDirDegrees` è un numero, ma 350 e 10 sono vicini, non lontani. Il tipo si decide guardando che cosa vuol dire la colonna, non come pandas l'ha letta.

**Lo scarto è il caso della scala divergente**: il valore che separa i due colori, lo zero, ha un significato. Per la temperatura minima, che non ha un punto di mezzo speciale, basta la sequenziale.

</details>

---

## Esercizio 2 — Dalla domanda al grafico (difficoltà: •)

Per ogni domanda sul meteo del 2013 dite **quale grafico** risponde e **con quale metodo** di matplotlib si disegna. Non serve scrivere il codice.

1. Com'è cambiata la temperatura massima giorno per giorno?
2. Nei giorni più umidi fa anche più freddo?
3. Quanti giorni di nebbia, di pioggia, di temporale e di neve ci sono stati?
4. Quali temperature medie sono più frequenti, e quali rare?
5. La massima d'estate varia più o meno di quella d'inverno?
6. La temperatura media di ogni mese, e quanto oscilla attorno a quella media?

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

| Domanda | Il dato | Il grafico | Il metodo |
|:---|:---|:---|:---|
| 1 | quantità nel tempo | linea | `ax.plot(x, y)` |
| 2 | quantità contro quantità | dispersione | `ax.scatter(x, y)` |
| 3 | categorie e un conteggio | barre, ordinate per valore | `ax.bar` o `ax.barh` |
| 4 | una quantità sola | istogramma | `ax.hist(valori, bins=)` |
| 5 | una quantità per gruppo | box plot o violin plot | `ax.boxplot(gruppi)`, `ax.violinplot(gruppi)` |
| 6 | quantità nel tempo, con la variabilità | linea con barre d'errore, o con una banda | `ax.errorbar(x, y, yerr=)`, `ax.fill_between(x, y1, y2)` |

**La 3 non è una torta.** I quattro eventi non sono le parti di un tutto: uno stesso giorno può avere nebbia e pioggia, e molti giorni non ne hanno nessuno. L'esercizio 10 lo fa vedere.

**La 5 non è un istogramma per stagione**, anche se si potrebbe: quattro istogrammi uno sull'altro si confrontano male, quattro scatole affiancate si confrontano a colpo d'occhio.

</details>

---

## Esercizio 3 — Che cosa disegna (difficoltà: •)

Senza eseguirli, dite che cosa disegnano i due blocchi: **quante barre, quanto alte, in che ordine**. Poi eseguiteli e controllate.

```python
sEventi = dfSettimana["evento"].value_counts()
fig = plt.figure(figsize=(4, 3))
ax = fig.add_subplot(1, 1, 1)
ax.bar(sEventi.index, sEventi)
fig.tight_layout()
fig.savefig("es03_a.pdf")
```

```python
fig = plt.figure(figsize=(4, 3))
ax = fig.add_subplot(1, 1, 1)
ax.barh(dfSettimana["giorno"], dfSettimana["massima"])
fig.tight_layout()
fig.savefig("es03_b.pdf")
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

![](images/L11_es03_a.png)\
*Il primo blocco: tre barre, una per evento*

**Tre barre**, perché gli eventi diversi sono tre, e **non sette**: `value_counts()` ha già contato. Alte 3, 2 e 2, con la pioggia a sinistra: `value_counts()` ordina dal più frequente, e `bar` disegna nell'ordine che riceve.

![](images/L11_es03_b.png)\
*Il secondo blocco: sette barre orizzontali, lunedì in basso*

**Sette barre, ma lunedì è in basso e domenica in cima.** `barh` mette il primo valore vicino all'origine dell'asse y, cioè in basso, e sale. Per leggere la settimana dall'alto in basso bisogna capovolgere l'asse, `ax.invert_yaxis()`. È lo stesso comportamento che nell'esercizio 5 capovolge una classifica.

</details>

---

## Esercizio 4 — Figure, Axes, Axis (difficoltà: •)

Leggete il codice senza eseguirlo e rispondete:

1. Quanti Axes contiene la Figure? E quanti posti ci sono nella griglia?
2. Quale posto della griglia resta vuoto?
3. Su quale grafico finisce il titolo «massima»? È quello giusto?
4. Quali righe chiamano un metodo della Figure, e quali di un Axes?

```python
fig = plt.figure(figsize=(7, 5))
ax1 = fig.add_subplot(2, 2, 1)
ax2 = fig.add_subplot(2, 2, 2)
ax3 = fig.add_subplot(2, 2, 4)
ax1.plot(dfSettimana["giorno"], dfSettimana["minima"], marker="o")
ax2.plot(dfSettimana["giorno"], dfSettimana["massima"], marker="o")
ax1.set_title("massima")
ax3.bar(dfSettimana["giorno"], dfSettimana["massima"] - dfSettimana["minima"])
ax3.set_title("escursione")
fig.tight_layout()
fig.savefig("es04.pdf")
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

![](images/L11_es04.png)\
*Tre Axes in una griglia di quattro posti*

1. **Tre Axes**, uno per ogni `add_subplot`, in una griglia di **2 × 2 = 4** posti. La griglia non crea gli Axes: li crea `add_subplot`, uno alla volta.
2. **Il terzo posto, in basso a sinistra.** I posti si contano per righe, da sinistra a destra: 1 e 2 sopra, 3 e 4 sotto. Nessuno ha chiesto il 3.
3. **Sul primo grafico, che disegna la minima**: il titolo va sull'Axes che si nomina, `ax1`, non sull'ultimo usato. È un errore, e il grafico non lo segnala: la riga giusta è `ax2.set_title("massima")`, più un titolo per `ax1`.
4. `fig.add_subplot`, `fig.tight_layout` e `fig.savefig` sono metodi della **Figure**: creano un Axes, sistemano i margini, salvano il file. Tutto il resto, disegnare e mettere il titolo, è un metodo di un **Axes**. Ogni Axes ha due **Axis**, x e y, che qui nessuno ha toccato: matplotlib ha scelto da solo le tacche.

Notate l'asse x: i nomi dei giorni sono testo, e `plot` li dispone nell'ordine in cui arrivano, a distanze uguali.

</details>

---

## Gradino 2 — trovare l'errore

Ogni esercizio è **una mia prima versione**: il codice gira senza errori, il grafico esce, ed è sbagliato. La domanda in testa dice che cosa il grafico doveva mostrare; le richieste numerate, sotto il grafico, guidano dal sintomo alla correzione. Eseguite il codice e lavorate sul file salvato, non sull'immagine della scheda.

## Esercizio 5 — I dieci giorni più caldi (difficoltà: ••)

La domanda: quali sono stati i dieci giorni più caldi del 2013? Il più caldo va in cima.

```python
dfMeteo = dMeteo[2013]
dfCaldi = dfMeteo.sort_values("Temperatura maxC", ascending=False).head(10)

fig = plt.figure(figsize=(6, 4))
ax = fig.add_subplot(1, 1, 1)
ax.barh(dfCaldi["CET"].dt.strftime("%d/%m"), dfCaldi["Temperatura maxC"])
ax.set_title("I dieci giorni più caldi del 2013")
ax.set_xlabel("temperatura massima (°C)")
fig.tight_layout()
fig.savefig("es05_prima.pdf")
```

![](images/L11_es05_prima.png)

1. Nel grafico, dov'è il giorno più caldo? Dove dovrebbe essere?
2. Spiegate perché finisce lì: in che ordine sono le righe di `dfCaldi`, e in che ordine `barh` le disegna?
3. Correggete il codice in modo che il giorno più caldo sia in cima, senza cambiare i dieci giorni scelti.
4. Stampate quante volte compare ciascuna temperatura fra i dieci giorni: la classifica è ben definita?

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

**La classifica è capovolta**: il giorno più caldo è in fondo. `sort_values(ascending=False)` mette il più caldo in prima riga, e `barh` disegna la prima riga in basso. I dati sono giusti, l'ordine sullo schermo è al contrario.

La correzione più semplice è ordinare in modo **crescente** e prendere gli ultimi dieci: il più caldo diventa l'ultima riga, e l'ultima riga va in cima.

```python
dfCaldi = dfMeteo.sort_values("Temperatura maxC").tail(10)

fig = plt.figure(figsize=(6, 4))
ax = fig.add_subplot(1, 1, 1)
ax.barh(dfCaldi["CET"].dt.strftime("%d/%m"), dfCaldi["Temperatura maxC"])
ax.set_title("I dieci giorni più caldi del 2013")
ax.set_xlabel("temperatura massima (°C)")
fig.tight_layout()
fig.savefig("es05.pdf")
print(dfCaldi["Temperatura maxC"].value_counts().to_dict())
```

```
{34: 7, 33: 2, 32: 1}
```

![](images/L11_es05.png)

L'alternativa è lasciare l'ordine decrescente e aggiungere `ax.invert_yaxis()`. Funzionano tutte e due; l'ordinamento crescente ha il vantaggio che `dfCaldi`, stampato, è nello stesso ordine del grafico letto dal basso.

**Un'osservazione sui dati.** Sette giorni hanno 34 °C, due 33 °C, e il decimo posto va a un giorno a 32 °C. Ma i giorni a 32 °C nel 2013 sono quattro: ne entra uno solo, e quale lo decide l'ordinamento, non il dato. Una classifica con molti pari merito va dichiarata, o allargata.

</details>

---

## Esercizio 6 — Le scatole che mancano (difficoltà: ••)

La domanda: com'è la visibilità media, mese per mese, nel 2015? La nebbia d'inverno dovrebbe vedersi.

```python
dfMeteo = dMeteo[2015]
lGruppi = []
for iMese in range(1, 13):
    lGruppi.append(dfMeteo.loc[dfMeteo["mese"] == iMese, "Mean VisibilitàKm"])

fig = plt.figure(figsize=(8, 3.5))
ax = fig.add_subplot(1, 1, 1)
ax.boxplot(lGruppi, tick_labels=lMesi)
ax.set_title("Visibilità media, Milano 2015")
ax.set_ylabel("visibilità (km)")
fig.tight_layout()
fig.savefig("es06_prima.pdf")
```

![](images/L11_es06_prima.png)

1. Contate le scatole: quante dovrebbero essere, e quante sono? Quali mesi mancano?
2. Per ogni mese, contate i valori mancanti della colonna `Mean VisibilitàKm`. Che cosa hanno in comune i mesi senza scatola?
3. Correggete il codice in modo che ci siano tutte e dodici le scatole.
4. Con il grafico corretto rispondete alla domanda: in quali mesi la visibilità è più bassa?

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

**Mancano quattro scatole**: gennaio, marzo, maggio e settembre hanno l'etichetta e nient'altro. Non sono mesi senza dati: ognuno ha **uno o due** giorni senza visibilità, un `NaN`, e `boxplot` con un `NaN` nel gruppo non disegna la scatola di quel gruppo. Senza un avviso.

```python
sMancanti = dfMeteo.groupby("mese")["Mean VisibilitàKm"].count()
print((dfMeteo.groupby("mese").size() - sMancanti).to_dict())
```

```
{1: 1, 2: 0, 3: 2, 4: 0, 5: 1, 6: 0, 7: 0, 8: 0, 9: 1, 10: 0, 11: 0, 12: 0}
```

La correzione è togliere i mancanti **da ogni gruppo**, con `dropna()`:

```python
lGruppi = []
for iMese in range(1, 13):
    sMese = dfMeteo.loc[dfMeteo["mese"] == iMese, "Mean VisibilitàKm"]
    lGruppi.append(sMese.dropna())

fig = plt.figure(figsize=(8, 3.5))
ax = fig.add_subplot(1, 1, 1)
ax.boxplot(lGruppi, tick_labels=lMesi)
ax.set_title("Visibilità media, Milano 2015")
ax.set_ylabel("visibilità (km)")
fig.tight_layout()
fig.savefig("es06.pdf")
```

![](images/L11_es06.png)

La nebbia si vede, ma non dove la si aspettava: gennaio e febbraio sono come l'estate, con la mediana attorno ai 10 km, e la visibilità scende in ottobre e novembre, e soprattutto in dicembre, con la mediana a 3,5 km. Quattro scatole mancanti, e gennaio era una di quelle che dovevano rispondere alla domanda. `violinplot`, invece, i `NaN` li ignora da solo: lo stesso errore, con un violin plot, non si sarebbe visto, e il grafico sarebbe stato giusto. Meglio non contarci: `dropna()` sempre.

</details>

---

## Esercizio 7 — La legenda che non c'è (difficoltà: ••)

La domanda: come sono andate la massima e la minima, giorno per giorno, nel 2013? Due linee sullo stesso grafico, e una legenda che dica quale è quale.

```python
dfMeteo = dMeteo[2013]
fig = plt.figure(figsize=(8, 3.5))
ax = fig.add_subplot(1, 1, 1)
ax.plot(dfMeteo["CET"], dfMeteo["Temperatura maxC"])
ax.plot(dfMeteo["CET"], dfMeteo["Temperatura minC"])
ax.set_title("Milano, 2013")
ax.set_ylabel("temperatura (°C)")
ax.legend()
fig.tight_layout()
fig.savefig("es07_prima.pdf")
```

![](images/L11_es07_prima.png)

1. Eseguite il codice: nel grafico c'è la legenda? Leggete anche che cosa scrive il terminale.
2. Spiegate perché `ax.legend()` non basta.
3. Correggete il codice in modo che la legenda dica quale linea è la massima e quale la minima.

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

**La legenda non c'è**, anche se `ax.legend()` è stato chiamato. La legenda raccoglie le **etichette** delle linee, e nessuna linea ne ha una: `legend()` non ha niente da mostrare, e nel terminale scrive solo un avviso, `No artists with labels found to put in legend`, che si perde facilmente fra le altre righe.

La correzione è dare un `label=` a ogni linea:

```python
fig = plt.figure(figsize=(8, 3.5))
ax = fig.add_subplot(1, 1, 1)
ax.plot(dfMeteo["CET"], dfMeteo["Temperatura maxC"], label="massima")
ax.plot(dfMeteo["CET"], dfMeteo["Temperatura minC"], label="minima")
ax.set_title("Milano, 2013")
ax.set_ylabel("temperatura (°C)")
ax.legend()
fig.tight_layout()
fig.savefig("es07.pdf")
```

![](images/L11_es07.png)

Senza legenda il lettore indovina quale linea è la massima: qui è facile, perché sta sopra, ma con due città o due anni non lo sarebbe.

</details>

---

## Esercizio 8 — Gennaio e luglio (difficoltà: ••)

La domanda: quanto è diverso luglio da gennaio, nel 2013? Un pannello per mese, la temperatura media giorno per giorno.

```python
dfMeteo = dMeteo[2013]
dfGen = dfMeteo[dfMeteo["mese"] == 1]
dfLug = dfMeteo[dfMeteo["mese"] == 7]

fig = plt.figure(figsize=(8, 3))
ax1 = fig.add_subplot(1, 2, 1)
ax2 = fig.add_subplot(1, 2, 2)
ax1.plot(dfGen["CET"].dt.day, dfGen["Temperatura mediaC"], marker="o")
ax2.plot(dfLug["CET"].dt.day, dfLug["Temperatura mediaC"], marker="o")
ax1.set_title("gennaio 2013")
ax2.set_title("luglio 2013")
ax1.set_ylabel("temperatura media (°C)")
fig.tight_layout()
fig.savefig("es08_prima.pdf")
```

![](images/L11_es08_prima.png)

1. Guardate i due pannelli **senza leggere i numeri**: quale mese sembra più caldo?
2. Adesso leggete gli assi y: da quanto a quanto va ciascuno?
3. Spiegate perché la differenza fra i due mesi non si vede.
4. Correggete il codice in modo che la differenza si veda senza leggere i numeri, e aggiungete il nome dell'asse x.

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

**I due mesi sembrano uguali**: due linee che occupano tutto il pannello, alla stessa altezza. Ogni pannello ha scelto la sua scala, gennaio da circa -1 a 13 °C, luglio da circa 19 a 28 °C, e la differenza di quasi venti gradi, che era la domanda, è sparita. Bisogna leggere i numeri sull'asse per accorgersene, e un grafico serve proprio a non doverlo fare.

La correzione è dare ai due pannelli **la stessa scala**, con `sharey=`:

```python
fig = plt.figure(figsize=(8, 3))
ax1 = fig.add_subplot(1, 2, 1)
ax2 = fig.add_subplot(1, 2, 2, sharey=ax1)
ax1.plot(dfGen["CET"].dt.day, dfGen["Temperatura mediaC"], marker="o")
ax2.plot(dfLug["CET"].dt.day, dfLug["Temperatura mediaC"], marker="o")
ax1.set_title("gennaio 2013")
ax2.set_title("luglio 2013")
ax1.set_ylabel("temperatura media (°C)")
ax1.set_xlabel("giorno del mese")
ax2.set_xlabel("giorno del mese")
fig.tight_layout()
fig.savefig("es08.pdf")
```

![](images/L11_es08.png)

Adesso luglio sta in alto e gennaio in basso, e il salto si vede senza leggere niente. La regola vale per ogni gruppo di grafici che si confrontano (`L11_a`, «Un grafico in un gruppo»).

</details>

---

## Esercizio 9 — L'estate in tre barre (difficoltà: ••)

La domanda: com'è la massima media dei tre mesi estivi del 2013?

```python
dfMeteo = dMeteo[2013]
sMassima = dfMeteo.groupby("mese")["Temperatura maxC"].mean()
sEstate = sMassima.loc[[6, 7, 8]]

fig = plt.figure(figsize=(4, 3.5))
ax = fig.add_subplot(1, 1, 1)
ax.bar(["giugno", "luglio", "agosto"], sEstate)
ax.set_ylim(25, 31)
ax.set_title("L'estate 2013")
ax.set_ylabel("massima media (°C)")
fig.tight_layout()
fig.savefig("es09_prima.pdf")
print(sEstate.round(1).to_dict())
```

```
{6: 26.1, 7: 30.2, 8: 29.0}
```

![](images/L11_es09_prima.png)

1. Guardando solo le barre, quante volte luglio sembra più caldo di giugno?
2. Confrontate con i valori stampati: di quanti gradi è più caldo davvero?
3. Spiegate da dove viene la differenza fra le due risposte.
4. Correggete il codice. Se si volesse lo stesso far partire l'asse da 25 °C, quale grafico bisognerebbe usare al posto delle barre?

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

**La barra di luglio è quasi cinque volte quella di giugno**, e luglio è stato più caldo di giugno di quattro gradi, non di cinque volte. L'occhio legge una barra dalla **lunghezza**, e con `set_ylim(25, 31)` la lunghezza misura i gradi sopra 25: 5,2 per luglio, 1,1 per giugno.

Le barre partono da zero, sempre. La correzione è togliere `set_ylim`:

```python
fig = plt.figure(figsize=(4, 3.5))
ax = fig.add_subplot(1, 1, 1)
ax.bar(["giugno", "luglio", "agosto"], sEstate)
ax.set_title("L'estate 2013")
ax.set_ylabel("massima media (°C)")
fig.tight_layout()
fig.savefig("es09.pdf")
```

![](images/L11_es09.png)

Se la domanda è proprio la differenza di pochi gradi, la barra è il grafico sbagliato: con **punti** uniti da una linea l'asse può partire da 25, perché un punto si legge dalla **posizione**, e la posizione non ha bisogno dello zero.

</details>

---

## Esercizio 10 — La torta degli eventi (difficoltà: ••)

La domanda: quali eventi sono stati più frequenti nel 2013?

```python
dfMeteo = dMeteo[2013]
lEventi = ["Nebbia", "Pioggia", "Temporale", "Neve"]
lGiorni = []
for sEvento in lEventi:
    lGiorni.append(dfMeteo["Eventi"].str.contains(sEvento, na=False).sum())

fig = plt.figure(figsize=(4, 4))
ax = fig.add_subplot(1, 1, 1)
ax.pie(lGiorni, labels=lEventi, autopct="%1.0f%%")
ax.set_title("Gli eventi del 2013")
fig.tight_layout()
fig.savefig("es10_prima.pdf")
print(lGiorni, sum(lGiorni))
```

```
[106, 135, 42, 15] 298
```

![](images/L11_es10_prima.png)

1. Coprite le percentuali sulle fette: quale evento è il più frequente, la nebbia o la pioggia?
2. Sommate i giorni contati e confrontateli con i giorni dell'anno. Che cosa rappresenta il 100% della torta?
3. Rifate il grafico con le barre, il più frequente in cima, e con un nome dell'asse che dica che cosa si è contato.

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

Gli errori sono **due**, e il secondo è più grave del primo.

**Gli angoli si confrontano male** (`L11_a`, «Le torte»): nebbia e pioggia, 36% e 45%, sono due fette simili, e senza i numeri stampati sopra non si direbbe quale è più grande.

**La torta dice che le fette sono le parti di un tutto, e qui non lo sono.** I giorni contati sono 298, ma l'anno ne ha 365: molti giorni non hanno nessun evento, e molti ne hanno due, nebbia e pioggia insieme, che sono contati due volte. Il 45% della pioggia non è «il 45% dei giorni», né «il 45% degli eventi»: non è niente.

Il grafico giusto sono le barre, ordinate per valore, con i giorni come unità:

```python
dfEventi = pd.DataFrame({"evento": lEventi, "giorni": lGiorni})
dfEventi = dfEventi.sort_values("giorni")

fig = plt.figure(figsize=(5, 3))
ax = fig.add_subplot(1, 1, 1)
ax.barh(dfEventi["evento"], dfEventi["giorni"])
ax.set_title("Gli eventi del 2013")
ax.set_xlabel("giorni con l'evento, su 365")
fig.tight_layout()
fig.savefig("es10.pdf")
```

![](images/L11_es10.png)

L'ordinamento crescente porta la pioggia in cima, come nell'esercizio 5. E il nome dell'asse dice che cosa si è contato: i giorni con l'evento, non gli eventi.

</details>

---

## Gradino 3 — scrivere

Il meteo del 2013 e del 2015, caricato nel dizionario `dMeteo`. Gli esercizi sono uno di seguito all'altro, e alla fine i grafici formano un gruppo: le scelte prese in uno valgono negli altri.

## Esercizio 11 — Due anni, una linea ciascuno (difficoltà: •••)

1. Calcolate la temperatura media di ogni mese, per il 2013 e per il 2015.
2. Disegnatele sullo stesso grafico, una linea per anno, con i nomi dei mesi sull'asse x, il titolo, il nome dell'asse y con l'unità, e la legenda.
3. Quale luglio è stato più caldo, e di quanto? Il dicembre del 2015 si può confrontare con quello del 2013?

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```python
fig = plt.figure(figsize=(7, 3.6))
ax = fig.add_subplot(1, 1, 1)
for iAnno in dMeteo:
    sMedia = dMeteo[iAnno].groupby("mese")["Temperatura mediaC"].mean()
    ax.plot(sMedia.index, sMedia, marker="o", label=str(iAnno))
    print(iAnno, sMedia.round(1).loc[[7, 12]].to_dict())
ax.set_xticks(range(1, 13), lMesi)
ax.set_title("Temperatura media mensile, Milano")
ax.set_ylabel("temperatura media (°C)")
ax.legend()
fig.tight_layout()
fig.savefig("es11.pdf")
```

```
2013 {7: 23.4, 12: 2.9}
2015 {7: 26.1, 12: 3.7}
```

![](images/L11_es11.png)

**Il ciclo `for` sul dizionario** disegna una linea per anno con le stesse righe, e `label=str(iAnno)` dà a ciascuna il suo nome: la legenda viene da sé. `iAnno` è un intero, e `label=` vuole un testo.

**Le due linee si confrontano** perché stanno sugli stessi assi: il luglio del 2015, 26,1 °C, è stato più caldo di quello del 2013 di quasi tre gradi, e l'inverno si somiglia.

**Il dicembre del 2015 è fatto di 16 giorni**, la prima metà del mese: la sua media non è quella del mese, e il punto andrebbe dichiarato. Il grafico non lo dice, e nessun grafico lo direbbe: lo dice il conto delle righe fatto al caricamento.

</details>

---

## Esercizio 12 — I giorni di pioggia (difficoltà: •••)

In `L10_esercizi`, esercizio 14, i millimetri di pioggia si sono rivelati inservibili: nel 2013 quasi tutti i mesi valgono zero, e il maggio 2015 ha un giorno da 500 mm. Si contano allora i **giorni** di pioggia.

1. Per ciascun anno, contate i giorni di ogni mese in cui `Eventi` contiene `Pioggia`.
2. Disegnate due pannelli affiancati, uno per anno, con le barre dei dodici mesi. I due pannelli devono potersi confrontare.
3. Quale anno è stato più piovoso in primavera? Che cosa dice la barra di dicembre 2015?

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```python
fig = plt.figure(figsize=(10, 3.4))
ax1 = fig.add_subplot(1, 2, 1)
ax2 = fig.add_subplot(1, 2, 2, sharey=ax1)
dAx = {2013: ax1, 2015: ax2}
for iAnno in dMeteo:
    dfAnno = dMeteo[iAnno]
    dfAnno["pioggia"] = dfAnno["Eventi"].str.contains("Pioggia", na=False)
    sGiorni = dfAnno.groupby("mese")["pioggia"].sum()
    ax = dAx[iAnno]
    ax.bar(sGiorni.index, sGiorni)
    ax.set_xticks(range(1, 13), lMesi)
    ax.set_title(f"giorni di pioggia, {iAnno}")
    print(iAnno, sGiorni.loc[[3, 4, 5]].sum(), sGiorni.loc[12])
ax1.set_ylabel("giorni")
fig.tight_layout()
fig.savefig("es12.pdf")
```

```
2013 48 9
2015 31 0
```

![](images/L11_es12.png)

**`sharey=ax1`** è la richiesta del punto 2: senza, il 2015, che ha meno giorni di pioggia, avrebbe una scala più corta, e le sue barre sembrerebbero alte come quelle del 2013.

**Un dizionario anche per gli Axes**: `dAx` dice su quale pannello va ciascun anno, e il ciclo resta uno solo.

**La primavera del 2013 ha avuto 48 giorni di pioggia, quella del 2015 31.** La barra di dicembre 2015 è a zero, ma lo zero qui vuol dire due cose insieme: nessuna pioggia nei sedici giorni registrati, e nessun dato negli altri quindici. Un grafico non distingue «zero» da «non misurato», se non glielo si dice.

</details>

---

## Esercizio 13 — La massima, stagione per stagione (difficoltà: •••)

1. Aggiungete al 2015 la colonna `stagione`, costruita dal mese con un dizionario (dicembre, gennaio e febbraio sono l'inverno).
2. Preparate i quattro gruppi delle temperature massime, nell'ordine inverno, primavera, estate, autunno.
3. Disegnate due pannelli affiancati con la stessa scala: a sinistra il box plot, a destra il violin plot, con i nomi delle stagioni sotto.
4. Quale stagione ha la massima più variabile? Che cosa mostra il violino che la scatola non mostra?

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```python
dfMeteo = dMeteo[2015]
dStagione = {12: "inverno", 1: "inverno", 2: "inverno",
             3: "primavera", 4: "primavera", 5: "primavera",
             6: "estate", 7: "estate", 8: "estate",
             9: "autunno", 10: "autunno", 11: "autunno"}
dfMeteo["stagione"] = dfMeteo["mese"].map(dStagione)
lStagioni = ["inverno", "primavera", "estate", "autunno"]

lGruppi = []
for sStagione in lStagioni:
    sMassime = dfMeteo.loc[dfMeteo["stagione"] == sStagione, "Temperatura maxC"]
    lGruppi.append(sMassime.dropna())
    print(sStagione, len(sMassime), sMassime.quantile(0.75) - sMassime.quantile(0.25))

fig = plt.figure(figsize=(9, 3.6))
ax1 = fig.add_subplot(1, 2, 1)
ax2 = fig.add_subplot(1, 2, 2, sharey=ax1)
ax1.boxplot(lGruppi, tick_labels=lStagioni)
ax2.violinplot(lGruppi)
ax2.set_xticks(range(1, 5), lStagioni)
ax1.set_title("box plot")
ax2.set_title("violin plot")
ax1.set_ylabel("temperatura massima (°C)")
fig.suptitle("La massima del 2015, stagione per stagione")
fig.tight_layout()
fig.savefig("es13.pdf")
```

```
inverno 75 4.0
primavera 92 8.25
estate 92 7.0
autunno 91 7.0
```

![](images/L11_es13.png)

**L'ordine delle stagioni lo decide la lista `lStagioni`**, non pandas: un `groupby("stagione")` le avrebbe messe in ordine alfabetico, autunno, estate, inverno, primavera, che per un dato ciclico è il peggiore (`L11_a`, «Il tipo decide la scala»).

**`violinplot` non ha `tick_labels=`**: mette i gruppi nelle posizioni 1, 2, 3, 4, e i nomi si danno con `set_xticks`. `dropna()` non servirebbe, perché le massime del 2015 non hanno mancanti; ma il ciclo lo fa lo stesso, ed è l'abitudine giusta (esercizio 6).

**La primavera è la stagione più variabile**, con un intervallo interquartile di 8,25 gradi: comincia nel freddo di marzo e finisce nel caldo di maggio. L'estate e l'autunno hanno 7 gradi, l'inverno 4. Il violino mostra in più **la forma**: l'estate ha due rigonfiamenti, uno attorno ai 26 gradi e uno sopra i 30, perché giugno (mediana 26,5 °C) e luglio (33 °C) sono stati due estati diverse. La scatola li riassume in un rettangolo solo.

L'inverno ha 75 giorni, non 90: il dicembre del 2015 si ferma al 16.

</details>

---

## Esercizio 14 — Dall'immagine al codice (difficoltà: •••)

Riproducete questo grafico, fatto sul 2015:

![](images/L11_es14_a.png)

1. Prima di scrivere codice, descrivete il grafico: che tipo è, quali colonne vanno sugli assi, che cosa dicono il colore e la forma dei punti, che cosa c'è intorno. Quale colonna del file decide il colore, e che cosa bisogna costruire a partire da essa?
2. Scrivete il codice, salvate il grafico e confrontate il vostro file con l'immagine, elemento per elemento.
3. Che cosa dice il grafico sulla nebbia? Contate i giorni con e senza nebbia.
4. Rifatelo per **tutti e due gli anni**, in due pannelli affiancati con gli stessi assi, e con le stesse scelte di colore, forma e nome nei due pannelli. Le scelte vanno scritte **una volta sola**, in un dizionario di dizionari.

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

Prima del codice, le domande:

| Domanda | Risposta |
|:---|:---|
| quale tipo? | una dispersione: un punto per giorno |
| che cosa va sugli assi? | la temperatura media sull'asse x, l'umidità media sull'asse y |
| che cosa dicono colore e forma? | se nel giorno c'è stata nebbia: due categorie, una colonna da costruire da `Eventi` |
| perché due estetiche per una categoria? | il colore distingue a colpo d'occhio, la forma resta leggibile anche in bianco e nero, o per chi non distingue i colori |
| che cosa c'è intorno? | titolo, nomi degli assi con l'unità, legenda |

```python
dfMeteo = dMeteo[2015]
dfMeteo["nebbia"] = dfMeteo["Eventi"].str.contains("Nebbia", na=False)
dfNebbia = dfMeteo[dfMeteo["nebbia"]]
dfLimpido = dfMeteo[~dfMeteo["nebbia"]]

fig = plt.figure(figsize=(6, 4.5))
ax = fig.add_subplot(1, 1, 1)
ax.scatter(dfLimpido["Temperatura mediaC"], dfLimpido["Mean Umidità"],
           color="#E69F00", marker="o", alpha=0.6, label="senza nebbia")
ax.scatter(dfNebbia["Temperatura mediaC"], dfNebbia["Mean Umidità"],
           color="#0072B2", marker="s", alpha=0.6, label="con nebbia")
ax.set_title("Milano 2015: la nebbia, la temperatura e l'umidità")
ax.set_xlabel("temperatura media (°C)")
ax.set_ylabel("umidità media (%)")
ax.legend()
fig.tight_layout()
fig.savefig("es14_a.pdf")
print(len(dfNebbia), len(dfLimpido))
```

```
103 247
```

**`~` capovolge la maschera** (`L10_b`): i giorni senza nebbia sono quelli in cui `nebbia` è `False`. Le due chiamate a `scatter` danno ciascuna il suo colore, la sua forma e il suo nome; i due colori sono della tavolozza di Okabe e Ito, arancio e blu, che si distinguono anche con la deuteranopia.

Il grafico risponde a una domanda: **la nebbia viene con l'umidità alta e con il freddo**. Nei giorni di nebbia l'umidità media è sopra l'80% sette volte su dieci, negli altri due volte su dieci; la temperatura media è 9 °C a metà dei giorni di nebbia, 17 °C a metà degli altri.

Per i due anni, le scelte vanno nel dizionario, e il codice le legge:

```python
dStile = {
    "senza nebbia": {"colore": "#E69F00", "marker": "o"},
    "con nebbia": {"colore": "#0072B2", "marker": "s"},
}

fig = plt.figure(figsize=(10, 4.2))
ax1 = fig.add_subplot(1, 2, 1)
ax2 = fig.add_subplot(1, 2, 2, sharex=ax1, sharey=ax1)
dAx = {2013: ax1, 2015: ax2}
for iAnno in dMeteo:
    dfAnno = dMeteo[iAnno]
    mNebbia = dfAnno["Eventi"].str.contains("Nebbia", na=False)
    dGruppi = {"senza nebbia": dfAnno[~mNebbia], "con nebbia": dfAnno[mNebbia]}
    ax = dAx[iAnno]
    for sGruppo in dStile:
        dS = dStile[sGruppo]
        dfG = dGruppi[sGruppo]
        ax.scatter(dfG["Temperatura mediaC"], dfG["Mean Umidità"],
                   color=dS["colore"], marker=dS["marker"], alpha=0.6, label=sGruppo)
    ax.set_title(str(iAnno))
    ax.set_xlabel("temperatura media (°C)")
    ax.legend()
ax1.set_ylabel("umidità media (%)")
fig.suptitle("Milano: la nebbia, la temperatura e l'umidità")
fig.tight_layout()
fig.savefig("es14_b.pdf")
```

![](images/L11_es14_b.png)

**Due dizionari con le stesse chiavi**: `dStile` dice *come* si disegna un gruppo, `dGruppi` *quali righe* ci vanno. Il ciclo interno scorre `dStile`, quindi l'ordine dei gruppi, e della legenda, è lo stesso nei due pannelli. Per cambiare il colore della nebbia in tutto il gruppo di grafici si cambia una riga.

**`sharex=` e `sharey=` insieme**: i due anni hanno le stesse scale, e il confronto si fa guardando, non leggendo le tacche. Così si vede che i due anni si somigliano, e che la nebbia sopra i 20 °C è rara in tutti e due: sei giorni nel 2013, tre nel 2015.

</details>
