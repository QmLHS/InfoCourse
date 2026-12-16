# L11 — Visualizzare i dati con matplotlib

> **Da leggere prima della lezione, e da riprendere studiando.** `L11` non ha videolezione. Il materiale sono **due deck**: `L11_a` sulla visualizzazione dei dati (perché, il tipo del dato, le estetiche, il colore, come scegliere il grafico, che cosa evitare) e `L11_b` su matplotlib, con il codice di ogni grafico. Questa dispensa non li riassume: dice **che cosa li lega**, cioè come si passa da una domanda sui dati a un file pdf, e mostra il percorso su esempi che nei deck non ci sono.

Gli esempi usano il meteo di Milano del 2014, lo stesso dei deck, e girano dalla cartella dove li salvate:

```python
import pathlib as pl
import pandas as pd
import matplotlib.pyplot as plt

dati = pl.Path.home() / "InfoCourse" / "03_FocusOnData" / "data"
dfMeteo = pd.read_csv(dati / "MeteoMilano2014.csv")
dfMeteo.columns = dfMeteo.columns.str.strip()
dfMeteo["CET"] = pd.to_datetime(dfMeteo["CET"])
dfMeteo["mese"] = dfMeteo["CET"].dt.month
lMesi = ["gen", "feb", "mar", "apr", "mag", "giu",
         "lug", "ago", "set", "ott", "nov", "dic"]
print(dfMeteo.shape)
```

```
(365, 24)
```

I grafici di questa dispensa sono quelli che il codice produce sulla VM, con lo stile di matplotlib: nei lucidi hanno i colori del tema, qui no.

---

## 1. Dalla domanda al file

Un grafico si costruisce in quattro passi, e solo l'ultimo è codice. L'esempio: **in quali mesi del 2014 è piovuto di più?**

**La domanda.** Si confrontano dodici valori, uno per mese: è un confronto fra categorie, e il grafico è a **barre** (`L11_a`, «Dalla domanda al grafico»).

**Il dato.** Due colonne: il mese, una categoria **ordinata**; i millimetri di pioggia, una quantità **continua**, da sommare mese per mese con il `groupby` di `L10_c`.

**Le estetiche.** Il mese va sulla **posizione** lungo l'asse x, i millimetri sulla **lunghezza** della barra. Le barre partono da zero, e un colore solo basta: il colore non rappresenterebbe nessuna colonna.

**L'ordine.** Qui c'è una scelta da fare. Una classifica si ordina per valore; ma i mesi hanno già un ordine, gennaio–dicembre, e il lettore li cerca lì. Si lasciano nel loro ordine.

Solo adesso il codice:

```python
sPioggia = dfMeteo.groupby("mese")["Precipitazionimm"].sum()

fig = plt.figure(figsize=(7, 3.5))
ax = fig.add_subplot(1, 1, 1)
ax.bar(sPioggia.index, sPioggia)
ax.set_xticks(range(1, 13), lMesi)
ax.set_title("Milano, 2014: pioggia per mese")
ax.set_ylabel("precipitazioni (mm)")
fig.tight_layout()
fig.savefig("pioggia_mese.pdf")
print(sPioggia.idxmax(), sPioggia.max().round(1), sPioggia.idxmin(), sPioggia.min().round(1))
```

```
11 190.8 9 0.5
```

![](images/L11_pioggia_mese.png)\
*La pioggia del 2014, mese per mese*

Novembre ha avuto 190,8 mm, settembre mezzo millimetro. Il grafico risponde alla domanda senza bisogno di leggere i numeri, e questo è il suo compito.

---

## 2. Il ponte fra i due deck

`L11_a` parte dalla domanda e arriva al tipo di grafico; `L11_b` parte dal tipo di grafico e arriva al codice. La tabella li tiene insieme:

| La domanda | Il grafico | Il metodo | Da ricordare |
|:------------|:--------|:-----------------|:----------|
| come cambia nel tempo? | linea | `ax.plot(x, y)` | `label=` per la legenda |
| quanto varia attorno all'andamento? | banda, barre d'errore | `ax.fill_between(x, y1, y2)`, `ax.errorbar(x, y, yerr=)` | `alpha=` per la banda |
| `x` e `y` sono legati? | dispersione | `ax.scatter(x, y)` | `alpha=` se i punti si sovrappongono |
| e una terza, una quarta colonna? | dispersione con colore e dimensione | `ax.scatter(x, y, c=, s=)` | `fig.colorbar()` per la scala |
| come si confrontano le categorie? | barre | `ax.bar(x, h)`, `ax.barh(y, l)` | `barh` mette il primo valore in basso |
| come è distribuito? | istogramma | `ax.hist(valori, bins=)` | il numero delle classi cambia la forma |
| come cambia la distribuzione fra gruppi? | box plot, violin plot | `ax.boxplot(gruppi, tick_labels=)`, `ax.violinplot(gruppi)` | una lista di gruppi, senza `NaN` |
| come varia in una tabella? | heatmap | `ax.imshow(tabella, cmap=)` | la scala di colore segue il dato |

La colonna di sinistra si sceglie **prima** di scrivere codice. Chi parte dalla terza colonna sceglie il grafico che sa fare, non quello che serve.

---

## 3. Lo scheletro di ogni grafico

Tutti i grafici del corso hanno la stessa forma, in sei righe:

```python
fig = plt.figure(figsize=(6, 4))          # 1. la Figure
ax = fig.add_subplot(1, 1, 1)             # 2. un Axes dentro la Figure
ax.plot(dfMeteo["CET"], dfMeteo["Temperatura mediaC"])   # 3. il disegno
ax.set_title("Milano, 2014")              # 4. titolo e nomi degli assi
ax.set_ylabel("temperatura media (°C)")
fig.tight_layout()                        # 5. i margini
fig.savefig("scheletro.pdf")              # 6. il file
```

![](images/L11_scheletro.png)\
*Lo scheletro: la temperatura media del 2014, giorno per giorno*

I nomi vengono da come matplotlib organizza un grafico:

- la **Figure** è il contenitore di tutto, ed è lei che si salva in un file;
- un **Axes** è l'area di un grafico, con il suo sistema di coordinate: una Figure può contenerne molti, e ogni disegno sta dentro un Axes;
- ogni Axes ha due **Axis**, l'asse x e l'asse y, con la scala, le tacche, i numeri e il nome. Axes **non** è il plurale di Axis.

Il disegno e le etichette sono metodi dell'Axes, `ax`; il salvataggio è un metodo della Figure, `fig`. Con più grafici nella stessa figura ogni Axes ha il suo nome, `ax1`, `ax2`, e ogni riga dice su quale si lavora: è il motivo per cui il corso scrive `ax.plot` e non `plt.plot`.

### Far stare tutto dentro la figura

Il passo 5 sembra facoltativo, e non lo è. Con i nomi dei mesi per intero le etichette si sovrappongono, e per leggerle si ruotano:

```python
lNomiMesi = ["Gennaio", "Febbraio", "Marzo", "Aprile", "Maggio", "Giugno",
             "Luglio", "Agosto", "Settembre", "Ottobre", "Novembre", "Dicembre"]
sMedia = dfMeteo.groupby("mese")["Temperatura mediaC"].mean()

fig = plt.figure(figsize=(7, 3.6))
ax = fig.add_subplot(1, 1, 1)
ax.bar(sMedia.index, sMedia)
ax.set_xticks(range(1, 13), lNomiMesi, rotation=45, ha="right")
ax.set_title("Temperatura media mensile, Milano 2014")
ax.set_ylabel("temperatura media (°C)")
fig.savefig("mensile_senza.pdf")
```

![](images/L11_mensile_senza.png)\
*Senza tight_layout: i nomi dei mesi sono tagliati in basso*

Ruotate, le etichette escono dal bordo inferiore, e matplotlib non allarga i margini da solo: si legge `nnaio`, `mbre`. La correzione è una riga, prima di salvare:

```python
fig.tight_layout()
fig.savefig("mensile_con.pdf")
```

![](images/L11_mensile_con.png)\
*Con tight_layout: i nomi si leggono per intero*

`tight_layout()` misura lo spazio che titoli, etichette e tacche occupano davvero, e ricalcola i margini perché ci stiano. Agisce su com'è composta la figura **in quel momento**: va chiamata dopo aver disegnato ed etichettato, e prima di `savefig()`. Serve con le etichette ruotate, con i nomi di categoria lunghi, con più grafici nella stessa figura, con le figure piccole; dove non serve non fa danno, quindi conviene metterla sempre.

---

## 4. Dall'immagine al codice

All'esame il percorso è al contrario: il tema mostra un grafico e chiede di riprodurlo. Questo è il grafico:

![](images/L11_stagioni.png)\
*Il grafico da riprodurre*

Prima del codice, le domande, una per elemento del grafico:

| Domanda | Risposta |
|:---|:---|
| quale tipo? | una dispersione: un punto per giorno, nessuna linea |
| che cosa va sugli assi? | la temperatura minima sull'asse x, la massima sull'asse y |
| che cosa dice il colore? | la stagione: una colonna che nel file non c'è, va costruita dal mese |
| quanti colori, e quali? | quattro, sempre gli stessi per la stessa stagione, leggibili anche senza distinguere rosso e verde |
| che cosa c'è intorno? | titolo, nomi degli assi con l'unità, una legenda con le quattro stagioni |
| perché i punti sono un po' trasparenti? | molti giorni hanno le stesse temperature intere: `alpha=` fa vedere dove si sovrappongono |

Ogni risposta diventa una o due righe:

```python
dStagione = {12: "inverno", 1: "inverno", 2: "inverno",
             3: "primavera", 4: "primavera", 5: "primavera",
             6: "estate", 7: "estate", 8: "estate",
             9: "autunno", 10: "autunno", 11: "autunno"}
dfMeteo["stagione"] = dfMeteo["mese"].map(dStagione)
dColore = {"inverno": "#0072B2", "primavera": "#009E73",
           "estate": "#E69F00", "autunno": "#CC79A7"}

fig = plt.figure(figsize=(6, 5))
ax = fig.add_subplot(1, 1, 1)
for sStagione in dColore:
    dfS = dfMeteo[dfMeteo["stagione"] == sStagione]
    ax.scatter(dfS["Temperatura minC"], dfS["Temperatura maxC"],
               color=dColore[sStagione], label=sStagione, alpha=0.6)
ax.set_title("Milano, 2014: minima e massima del giorno")
ax.set_xlabel("temperatura minima (°C)")
ax.set_ylabel("temperatura massima (°C)")
ax.legend()
fig.tight_layout()
fig.savefig("stagioni.pdf")
print(dfMeteo["stagione"].value_counts().to_dict())
```

```
{'primavera': 92, 'estate': 92, 'autunno': 91, 'inverno': 90}
```

Tre cose da notare. La stagione si costruisce con `map()` e un dizionario (`L10_e`), e il conteggio finale controlla che nessun giorno sia rimasto senza: 90 + 92 + 92 + 91 = 365. Il colore non si passa come colonna a `c=`, perché la stagione è testo e non una quantità: si disegna **una chiamata per stagione**, ciascuna con il suo colore e la sua etichetta, e la legenda viene da sé. I quattro colori sono quelli della tavolozza di Okabe e Ito (`L11_a`, «Il colore»), e stanno in un dizionario: è il tema della prossima sezione.

E una quarta cosa, che il grafico fa vedere e la tabella no: il punto blu isolato in alto a sinistra. È il 21 dicembre, con una minima di -3 °C e una massima di 30 °C, in un mese in cui le altre massime non superano i 14 gradi: un errore nei dati. Fra 365 righe non lo si nota; nel grafico è la prima cosa che si vede. È la lezione di Anscombe (`L11_a`): prima di riassumere un dato, si guarda.

---

## 5. Un gruppo di grafici

In un report i grafici non stanno da soli, e il lettore impara le scelte dal primo: se la massima è arancio nel primo grafico, la cerca arancio anche nel secondo. Le scelte che devono restare uguali si scrivono **una volta sola**, in un dizionario di dizionari: la chiave esterna è la serie, il valore sono le sue scelte.

```python
dStile = {
    "Temperatura maxC": {"etichetta": "massima", "colore": "#E69F00", "linea": "-"},
    "Temperatura minC": {"etichetta": "minima", "colore": "#0072B2", "linea": "--"},
}
dfMese = dfMeteo.groupby("mese")[list(dStile)].mean()

fig = plt.figure(figsize=(10, 3.6))
ax1 = fig.add_subplot(1, 2, 1)
ax2 = fig.add_subplot(1, 2, 2, sharey=ax1)
for sColonna in dStile:
    dS = dStile[sColonna]
    ax1.plot(dfMeteo["CET"], dfMeteo[sColonna], label=dS["etichetta"],
             color=dS["colore"], linestyle=dS["linea"], linewidth=0.8)
    ax2.plot(dfMese.index, dfMese[sColonna], label=dS["etichetta"],
             color=dS["colore"], linestyle=dS["linea"], marker="o")
ax1.set_title("giorno per giorno")
ax1.set_ylabel("temperatura (°C)")
ax2.set_title("media del mese")
ax2.set_xticks(range(1, 13), lMesi)
ax1.legend()
ax2.legend()
fig.tight_layout()
fig.savefig("gruppo.pdf")
```

![](images/L11_gruppo.png)\
*Due grafici, le stesse scelte*

Due grafici diversi, una linea giornaliera e una mensile, e le stesse scelte: colore, tipo di linea, nome. `sharey=ax1` dà ai due pannelli la stessa scala verticale, così le due medie si confrontano con i valori giornalieri. Per cambiare il colore della minima in tutto il report si cambia una riga del dizionario.

---

## 6. Gli errori che matplotlib non segnala

matplotlib non dà errore quando un grafico è sbagliato: disegna quello che gli si chiede. Quasi tutti gli errori di questa lezione si vedono **solo guardando il grafico**, e alcuni nemmeno lì, se non si sa che cosa cercare. La tabella raccoglie quelli dei due deck:

| Che cosa succede | Che cosa si vede | Come si previene |
|:-----------|:----------|:----------|
| `value_counts()` ordina dal più grande, `barh` disegna il primo valore in basso | la classifica è capovolta | `sort_values()` crescente prima di `barh`, o `ax.invert_yaxis()` |
| un gruppo con un `NaN` dentro `boxplot` | la scatola di quel gruppo non c'è, senza avvisi | `dropna()` su ogni gruppo |
| `ax.legend()` senza nessun `label=` | nessuna legenda, solo un avviso nel terminale | `label=` in ogni chiamata di disegno |
| `s=` con una colonna che vale zero | i punti con zero spariscono | controllare quanti punti ci sono, o sommare un minimo |
| etichette ruotate o lunghe, nessun `tight_layout()` | le etichette sono tagliate nel file salvato | `fig.tight_layout()` prima di `savefig` |
| più pannelli con gli assi automatici | ogni pannello ha la sua scala, e valori diversi sembrano uguali | `sharex=`, `sharey=`, o gli stessi `set_ylim` |
| colori scelti grafico per grafico | la stessa serie cambia colore da un grafico all'altro | un dizionario delle scelte, usato da tutti |
| `plt.savefig` dopo `plt.show()` | il file salvato è vuoto | salvare prima di mostrare |
| le barre con `set_ylim` che non parte da zero | differenze piccole sembrano enormi | lasciare l'asse delle barre da zero, o usare punti e linee |
| una scala arcobaleno (`jet`) per una quantità | confini che nei dati non ci sono | `viridis`, o un'altra scala percettivamente uniforme |
| rosso e verde come sola differenza | due serie indistinguibili per un uomo su dodici | arancio e blu, o la tavolozza di Okabe e Ito |

Il controllo che li scopre quasi tutti è uno solo: **aprire il file salvato e guardarlo**. Il codice può essere giusto e il grafico sbagliato, e ci si accorge di un'etichetta tagliata solo aprendo il pdf.

---

## 7. Come si studia L11

- **Prima della lezione**: questa dispensa, poi `L11_a`. Non serve codice per `L11_a`: le scelte di un grafico si capiscono guardando i grafici, e il deck ne mostra molti, tutti sul meteo che conoscete.
- **Con `L11_b` aperto**: ogni grafico del deck è l'output del codice accanto. Copiatelo, eseguitelo sulla VM, poi cambiate una cosa per volta: la colonna, il colore, il numero di classi, l'ordine. È il modo più rapido di imparare che cosa fa ogni parametro.
- **Esercizio di guardare**: per ogni grafico che incontrate, in un giornale o in un articolo, fatevi le domande della sezione 4: che tipo, che cosa sugli assi, che cosa dice il colore, che cosa c'è intorno. Poi chiedetevi se la domanda a cui risponde è quella giusta.
- **All'esame**: le domande prima del codice. Un grafico ha pochi elementi, e ognuno è una riga: se una riga non risponde a nessuna domanda, probabilmente non serve; se a una domanda non risponde nessuna riga, manca qualcosa.
- **Sempre**: titolo, nomi degli assi con l'unità, `tight_layout()`, e il file salvato aperto e guardato.
