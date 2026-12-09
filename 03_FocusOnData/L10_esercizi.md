# Esercizi — pandas

**Lezione coperta:** `L10` — leggere un file in un DataFrame; selezionare colonne e righe, `loc` e `iloc`, l'indice, i filtri; mancanti, trasformazioni, statistiche, `groupby`; `concat` e `merge`; categorie, `pd.cut`, `crosstab` e `pivot_table`

Python di base è dato per saputo. Il nuovo è **lavorare su una tabella intera con un'istruzione sola**, e sapere ogni volta **che cosa si ha in mano**: un numero, una Series o un DataFrame. Quasi tutti gli errori di questa scheda vengono da lì.

**Come si lavora.** Tre gradini, come per le schede precedenti: prima **seguire** il codice e dire che cosa stampa, poi **trovare** l'errore, infine **scrivere**. Le soluzioni sono sotto ogni esercizio: aprile dopo aver provato.

**I primi due gradini lavorano su una tabella piccola**, scritta direttamente nel codice: sei studenti, due corsi, un voto ciascuno, e un voto che manca. Con sei righe ogni risultato si controlla a mente. Mettete questo blocco in testa a ogni script:

```python
import pandas as pd

dfVoti = pd.DataFrame({
    "nome": ["Anna", "Bruno", "Carla", "Davide", "Elena", "Franco"],
    "corso": ["INF", "STAT", "INF", "INF", "STAT", "STAT"],
    "voto": [28, 24, None, 30, 27, 18],
})
```

**Il terzo gradino lavora sul meteo di Milano del 2013, del 2014 e del 2015**, che sta in `~/InfoCourse/03_FocusOnData/data/` con gli altri file del corso. Il percorso si costruisce con `pathlib`, come in `L09`:

```python
import pathlib as pl
import pandas as pd

dati = pl.Path.home() / "InfoCourse" / "03_FocusOnData" / "data"
```

**Salvate ogni risultato in una variabile, e poi stampatela.** Il prefisso dice il tipo, `df` un DataFrame, `s` una Series, `i` un intero, `m` una maschera di `True` e `False`: sceglierlo obbliga a chiedersi che cosa restituisce il metodo.

**Ogni caricamento finisce con un conto**: quante righe, quante colonne, quanti mancanti. Pandas legge molte cose sbagliate senza dare errori, e il conto è il modo di accorgersene.

---

## Gradino 1 — seguire il codice

## Esercizio 1 — Che cosa ho in mano (difficoltà: •)

Che cosa stampa il programma? I nomi `a`, `b`, `c`, `d` non hanno il prefisso apposta: il tipo è la domanda.

```python
a = dfVoti["voto"]
b = dfVoti[["voto"]]
c = dfVoti.loc[3]
d = dfVoti.loc[3, "voto"]
print(type(a))
print(type(b))
print(type(c))
print(c)
print(d)
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```
<class 'pandas.core.series.Series'>
<class 'pandas.core.frame.DataFrame'>
<class 'pandas.core.series.Series'>
nome     Davide
corso       INF
voto       30.0
Name: 3, dtype: object
30.0
```

**Una parentesi quadra, un nome: una Series.** `dfVoti["voto"]` è una colonna sola, con l'indice delle righe. **Due parentesi quadre, una lista di nomi: un DataFrame**, anche se la lista ha un nome solo. La differenza si vede quando si continua: una Series ha `str` e `unique()`, un DataFrame no.

**`loc` con un'etichetta sola restituisce una riga, che è una Series**: l'indice sono i nomi delle colonne. **Con un'etichetta e una colonna, un valore solo.**

Il voto di Davide è `30.0`, non `30`. La colonna `voto` ha un mancante, e il mancante di pandas, `NaN`, è un numero con la virgola: una colonna di interi con un buco diventa tutta `float64`. È la prima cosa che si vede in `dtypes`.

</details>

---

## Esercizio 2 — L'indice dopo un filtro (difficoltà: •)

Che cosa stampa il programma?

```python
dfInf = dfVoti[dfVoti["corso"] == "INF"]
print(dfInf)
sSecondaPosizione = dfInf.iloc[1]
print(sSecondaPosizione["nome"])
sEtichettaDue = dfInf.loc[2]
print(sEtichettaDue["nome"])
sEtichettaUno = dfInf.loc[1]
print(sEtichettaUno["nome"])
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```
     nome corso  voto
0    Anna   INF  28.0
2   Carla   INF   NaN
3  Davide   INF  30.0
Carla
Carla
KeyError: 1
```

**Un filtro tiene le etichette delle righe che restano.** `dfInf` ha le righe 0, 2 e 3 di `dfVoti`, e le etichette restano 0, 2, 3: l'1 non c'è più.

**`iloc` conta le posizioni, `loc` cerca le etichette.** La seconda posizione, `iloc[1]`, è Carla; l'etichetta 2, `loc[2]`, è ancora Carla, per caso. L'etichetta 1 era Bruno, che è di `STAT`: in `dfInf` non c'è, e `loc[1]` dà `KeyError`.

Se servono etichette di nuovo consecutive, `dfInf.reset_index(drop=True)`. Ma di solito non servono: le etichette originali dicono da quale riga di `dfVoti` viene ogni riga di `dfInf`, ed è un'informazione utile.

</details>

---

## Esercizio 3 — Contare, con un buco (difficoltà: •)

Che cosa stampa il programma?

```python
iContati = dfVoti["voto"].count()
iRighe = dfVoti["voto"].size
fSomma = dfVoti["voto"].sum()
fMedia = dfVoti["voto"].mean()
sPerCorso = dfVoti["corso"].value_counts()
print(iContati, iRighe)
print(fSomma, fMedia)
print(sPerCorso)
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```
5 6
127.0 25.4
corso
INF     3
STAT    3
Name: count, dtype: int64
```

**`count` conta i valori presenti, `size` le righe.** Sono 5 e 6: la differenza è il voto di Carla.

**`sum` e `mean` saltano i mancanti, senza dirlo.** La media è 127 / 5 = 25,4, cioè la media dei voti presenti. Se il voto di Carla fosse uno zero, la media sarebbe 127 / 6 = 21,2: `NaN` non è zero, ed è giusto che non lo sia. Ma va saputo, perché una media «su tutti» che in realtà è su meno righe del previsto è un errore che non si vede.

`value_counts` conta le righe per valore, dal più frequente: tre e tre. Il nome della colonna diventa il nome dell'indice, `corso`, e `count` il nome della Series.

</details>

---

## Esercizio 4 — Due forme per lo stesso raggruppamento (difficoltà: •)

Che cosa stampa il programma?

```python
sMedie = dfVoti.groupby("corso")["voto"].mean()
dfMedie = dfVoti.groupby("corso", as_index=False)["voto"].mean()
print(sMedie)
print(dfMedie)
fMediaInf = sMedie["INF"]
fMediaPrima = dfMedie.loc[0, "voto"]
print(fMediaInf, fMediaPrima)
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```
corso
INF     29.0
STAT    23.0
Name: voto, dtype: float64
  corso  voto
0   INF  29.0
1  STAT  23.0
29.0 29.0
```

**`groupby` mette i gruppi nell'indice**: `sMedie` è una Series con indice `corso`, e la media di `INF` si estrae con l'etichetta, `sMedie["INF"]`. **Con `as_index=False` i gruppi restano una colonna**, e il risultato è un DataFrame con l'indice 0, 1: la riga 0 è `INF` perché i gruppi escono in ordine alfabetico.

La media di `INF` è 29, non 19,3: anche qui il voto mancante di Carla è saltato, e la media è su due studenti, non tre.

Quale forma scegliere dipende da che cosa viene dopo: per leggere un valore, la Series; per un `merge` o per salvare un CSV, il DataFrame.

</details>

---

## Esercizio 5 — Quante righe dopo il merge (difficoltà: ••)

`dfDocenti` dice chi insegna in ciascun corso. Che cosa stampa il programma?

```python
dfDocenti = pd.DataFrame({
    "corso": ["INF", "STAT", "STAT", "MAT"],
    "docente": ["Rossi", "Bianchi", "Verdi", "Neri"],
})
dfInterno = pd.merge(dfVoti, dfDocenti, on="corso", how="inner")
dfSinistro = pd.merge(dfVoti, dfDocenti, on="corso", how="left")
dfEsterno = pd.merge(dfVoti, dfDocenti, on="corso", how="outer")
print(dfInterno.shape, dfSinistro.shape, dfEsterno.shape)
print(dfEsterno.tail(2))
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```
(9, 4) (9, 4) (10, 4)
     nome corso  voto docente
8  Franco  STAT  18.0   Verdi
9     NaN   MAT   NaN    Neri
```

**`STAT` ha due docenti**, e ogni studente di `STAT` si accoppia con tutti e due: tre studenti per due docenti fanno sei righe, più le tre di `INF`, che ha un docente solo. **Nove righe, da sei studenti.** Il merge non ha sbagliato: ha fatto quello che gli è stato chiesto. Ma chi poi calcola la media dei voti su `dfInterno` conta i voti di `STAT` due volte.

`how="inner"` è il valore di default, e funzionerebbe anche senza scriverlo; scritto, chi legge il codice vede subito quali righe restano. `how="left"` dà nove righe come l'interno, perché ogni studente trova il suo corso. `how="outer"` ne aggiunge una, `MAT`, che non ha studenti: nome e voto sono `NaN`.

**Contare le righe prima e dopo un merge è il controllo**: se crescono, una chiave si ripete. Con `validate="m:1"` pandas si ferma con un errore, invece di moltiplicare in silenzio.

</details>

---

## Gradino 2 — trovare l'errore

## Esercizio 6 — Due condizioni (difficoltà: ••)

Il programma dovrebbe tenere gli studenti di `INF` con almeno 28. Che cosa succede?

```python
dfBravi = dfVoti[dfVoti["corso"] == "INF" and dfVoti["voto"] >= 28]
print(dfBravi)
```

Corretto `and` in `&`, il programma è questo. Che cosa succede adesso?

```python
dfBravi = dfVoti[dfVoti["corso"] == "INF" & dfVoti["voto"] >= 28]
print(dfBravi)
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

Il primo:

```
ValueError: The truth value of a Series is ambiguous. Use a.empty, a.bool(), a.item(), a.any() or a.all().
```

Il secondo:

```
TypeError: Cannot perform 'rand_' with a dtyped [float64] array and scalar of type [bool]
```

**`and` vuole due valori veri o falsi**, e una colonna di `True` e `False` non è né vera né falsa: per questo l'errore dice *ambiguous*. Fra due maschere si usa **`&`**, che confronta riga per riga; `|` per «oppure», `~` per «non».

**Ma `&` lega più forte di `==` e di `>=`**: Python calcola per primo `"INF" & dfVoti["voto"]`, che non ha senso. Il messaggio, che parla di `rand_` e di `bool`, non aiuta: viene da dentro pandas, e dice solo che `&` ha ricevuto qualcosa che non sa combinare. Ogni condizione va **fra parentesi tonde**, così Python calcola prima i due confronti e poi li combina con `&`:

```python
dfBravi = dfVoti[(dfVoti["corso"] == "INF") & (dfVoti["voto"] >= 28)]
print(dfBravi)
```

```
     nome corso  voto
0    Anna   INF  28.0
3  Davide   INF  30.0
```

Oppure si dà un nome alle due maschere, e le parentesi non servono più, perché ogni confronto è già calcolato nella sua variabile:

```python
mInf = dfVoti["corso"] == "INF"
mAlto = dfVoti["voto"] >= 28
dfBravi = dfVoti[mInf & mAlto]
print(dfBravi)
```

```
     nome corso  voto
0    Anna   INF  28.0
3  Davide   INF  30.0
```

Con i nomi, in più, si può stampare ciascuna maschera per controllarla. Carla non c'è: `NaN >= 28` è `False`.

</details>

---

## Esercizio 7 — Il DataFrame che non cambia (difficoltà: ••)

Il programma dovrebbe ordinare gli studenti dal voto più alto, stampare il primo, e scrivere i corsi per esteso. Che cosa stampa?

```python
dfVoti.sort_values("voto", ascending=False)
sPrimo = dfVoti.iloc[0]
print(sPrimo["nome"])
dfVoti["corso"].str.replace("INF", "INFORMATICA")
lCorsi = list(dfVoti["corso"].unique())
print(lCorsi)
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```
Anna
['INF', 'STAT']
```

**`sort_values` e `str.replace` restituiscono un oggetto nuovo**, e l'originale resta com'era. Le due righe senza assegnazione calcolano il risultato e lo buttano via. Nessun errore: il programma stampa Anna, che è la prima della tabella, non quella con il voto più alto.

Il risultato va **assegnato**, a una variabile nuova o alla stessa:

```python
dfOrdinato = dfVoti.sort_values("voto", ascending=False)
sPrimo = dfOrdinato.iloc[0]
print(sPrimo["nome"])
sCorsi = dfVoti["corso"].str.replace("INF", "INFORMATICA")
lCorsi = list(sCorsi.unique())
print(lCorsi)
```

```
Davide
['INFORMATICA', 'STAT']
```

Qui si è scelta una variabile nuova, così `dfVoti` resta quello di partenza per gli esercizi dopo. È la stessa regola delle stringhe di Python: `s.upper()` non cambia `s`.

</details>

---

## Esercizio 8 — Il codice che diventa un numero (difficoltà: ••)

Il programma scrive un piccolo file di iscritti e cerca la matricola `012345`. Che cosa stampa?

```python
with open("iscritti.csv", "w", encoding="utf-8") as f:
    f.write("matricola;corso\n012345;INF\n067890;STAT\n100200;INF\n")

dfIscritti = pd.read_csv("iscritti.csv", sep=";")
mTrovata = dfIscritti["matricola"] == "012345"
iTrovate = mTrovata.sum()
print(dfIscritti)
print(iTrovate)
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```
   matricola corso
0      12345   INF
1      67890  STAT
2     100200   INF
0
```

**`read_csv` ha letto le matricole come numeri**: `012345` è diventato `12345`, e un numero non è mai uguale a una stringa. Zero righe trovate, nessun errore. Confrontare con il numero, `== 12345`, troverebbe la riga, ma la matricola resterebbe sbagliata: lo zero iniziale fa parte del codice.

**Un codice non è un numero**: non si somma, non si fa la media, e gli zeri contano. Si dice a `read_csv` di leggerlo come testo:

```python
dfIscritti = pd.read_csv("iscritti.csv", sep=";", dtype={"matricola": str})
mTrovata = dfIscritti["matricola"] == "012345"
iTrovate = mTrovata.sum()
print(dfIscritti)
print(iTrovate)
```

```
  matricola corso
0    012345   INF
1    067890  STAT
2    100200   INF
1
```

Vale per i CAP, i codici degli atenei, i codici ISTAT dei comuni: tutto quello che ha un nome da numero e il comportamento da etichetta.

</details>

---

## Esercizio 9 — Due righe con la stessa etichetta (difficoltà: ••)

All'appello dopo si iscrivono due studenti nuovi. Il programma li aggiunge alla tabella e dovrebbe stampare il nome del primo studente. Che cosa stampa?

```python
dfNuovi = pd.DataFrame({
    "nome": ["Giulia", "Hassan"],
    "corso": ["INF", "STAT"],
    "voto": [26, 29],
})
dfTutti = pd.concat([dfVoti, dfNuovi])
print(dfTutti)
xPrimo = dfTutti.loc[0, "nome"]
print(xPrimo)
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```
     nome corso  voto
0    Anna   INF  28.0
1   Bruno  STAT  24.0
2   Carla   INF   NaN
3  Davide   INF  30.0
4   Elena  STAT  27.0
5  Franco  STAT  18.0
0  Giulia   INF  26.0
1  Hassan  STAT  29.0
0      Anna
0    Giulia
Name: nome, dtype: object
```

**`concat` mette le righe una sotto l'altra con le etichette che hanno.** `dfNuovi` ha le etichette 0 e 1, e le tiene: in `dfTutti` l'etichetta 0 c'è due volte, Anna e Giulia. `loc[0, "nome"]` le restituisce tutte e due, in una Series, invece di un nome. Il nome `xPrimo` non ha un prefisso di tipo perché il tipo non si sa in anticipo: dipende dai dati, ed è proprio il problema.

Con **`ignore_index=True`** le etichette si rifanno da 0 a 7:

```python
dfTutti = pd.concat([dfVoti, dfNuovi], ignore_index=True)
sNomePrimo = dfTutti.loc[0, "nome"]
iRighe = dfTutti.shape[0]
print(sNomePrimo, iRighe)
```

```
Anna 8
```

Con le etichette rifatte, `loc[0, "nome"]` restituisce di nuovo un nome solo, una stringa.

</details>

---

## Esercizio 10 — Le categorie scritte male (difficoltà: ••)

Il programma dovrebbe trasformare il corso in una categoria e contare gli studenti per corso. Che cosa stampa?

```python
dfCorsi = dfVoti.copy()
dfCorsi["corso"] = pd.Categorical(dfCorsi["corso"], categories=["Inf", "Stat"])
sPerCorso = dfCorsi["corso"].value_counts(dropna=False)
print(sPerCorso)
```

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```
corso
NaN     6
Inf     0
Stat    0
Name: count, dtype: int64
```

**Un valore che non è fra le categorie diventa `NaN`, senza errori.** Il file scrive `INF` e `STAT`, l'elenco `Inf` e `Stat`: per Python sono stringhe diverse, e i sei corsi spariscono tutti. Le due categorie restano, con zero studenti ciascuna.

Lo si vede solo **contando i mancanti**, con `dropna=False` o con `isnull().sum()`: senza `dropna=False`, `value_counts` stamperebbe due zeri e nessun altro segno. Le categorie si scrivono **copiandole dai dati**, per esempio da `dfVoti["corso"].unique()`, non a memoria:

```python
dfCorsi = dfVoti.copy()
dfCorsi["corso"] = pd.Categorical(dfCorsi["corso"], categories=["INF", "STAT"])
sPerCorso = dfCorsi["corso"].value_counts(dropna=False)
print(sPerCorso)
```

```
corso
INF     3
STAT    3
Name: count, dtype: int64
```

Il `copy()` all'inizio lascia intatto `dfVoti`, che serve com'è negli altri esercizi.

</details>

---

## Gradino 3 — scrivere

Il meteo giornaliero di Milano, nei file `MeteoMilano2013.csv`, `MeteoMilano2014.csv` e `MeteoMilano2015.csv`. Il formato è quello del 2011 dei deck: separatore virgola, una riga vuota in testa, alcuni nomi di colonna che cominciano con uno spazio, e l'ultima colonna con un pezzo di HTML, `<br />`, in fondo a ogni riga. Guardatelo con `head` prima di cominciare.

Gli esercizi sono uno di seguito all'altro: ciascuno usa il DataFrame del precedente.

## Esercizio 11 — Tre anni in una tabella (difficoltà: •••)

1. Caricate i tre file in un DataFrame solo, `dfMeteo`, con una colonna `ANNO`, e stampate le dimensioni.
2. Togliete lo spazio iniziale dai nomi delle colonne; trasformate l'ultima colonna in un intero, chiamandola `WindDirDegrees`, e `CET` in una data.
3. Stampate quanti giorni ha ciascun anno. Tre anni dovrebbero essere 1095 giorni: tornano? Per l'anno che non torna, contate i giorni per mese, e trovate dove si ferma il file.

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```python
lAnni = []
for iAnno in [2013, 2014, 2015]:
    dfAnno = pd.read_csv(dati / f"MeteoMilano{iAnno}.csv")
    dfAnno["ANNO"] = iAnno
    lAnni.append(dfAnno)
dfMeteo = pd.concat(lAnni, ignore_index=True)
tDimensioni = dfMeteo.shape
print(tDimensioni)

dfMeteo.columns = dfMeteo.columns.str.strip()
dfMeteo["WindDirDegrees"] = dfMeteo["WindDirDegrees<br />"].str.replace("<br />", "").astype(int)
dfMeteo = dfMeteo.drop(columns="WindDirDegrees<br />")
dfMeteo["CET"] = pd.to_datetime(dfMeteo["CET"])
sTipi = dfMeteo[["CET", "WindDirDegrees", "ANNO"]].dtypes
print(sTipi)

sGiorniAnno = dfMeteo["ANNO"].value_counts().sort_index()
print(sGiorniAnno)
dfMeteo["MESE"] = dfMeteo["CET"].dt.month
df2015 = dfMeteo[dfMeteo["ANNO"] == 2015]
sGiorniMese = df2015.groupby("MESE").size()
tsUltimo = df2015["CET"].max()
print(sGiorniMese)
print(tsUltimo)
```

```
(1080, 24)
CET               datetime64[ns]
WindDirDegrees             int64
ANNO                       int64
dtype: object
ANNO
2013    365
2014    365
2015    350
Name: count, dtype: int64
MESE
1     31
2     28
3     31
4     30
5     31
6     30
7     31
8     31
9     30
10    31
11    30
12    16
dtype: int64
2015-12-16 00:00:00
```

**La colonna `ANNO` si aggiunge prima del `concat`**, a ogni anno: dopo, le righe dei tre anni non si distinguono più se non dalla data. Qui la data c'è, ma è testo finché non la si converte.

**I nomi delle colonne sono testo**, e `columns.str.strip()` toglie lo spazio da tutti in una riga. Il `<br />` invece è nei **valori** dell'ultima colonna, che per questo è letta come testo: va tolto con `str.replace` prima di `astype(int)`. Non tutte le colonne hanno lo spazio: `Max Umidità` no, `Mean Umidità` sì. Per questo si toglie da tutte, invece di rinominarle una per una.

**Il 2015 ha 350 giorni, e il conto lo dice subito**: 1080 righe invece di 1095. I giorni per mese mostrano dove: tutti i mesi sono completi tranne dicembre, che ne ha 16. Il file si ferma al **16 dicembre 2015**. Non mancano giorni sparsi, manca la fine: chi confronta dicembre fra i tre anni, nell'esercizio 14, deve saperlo.

</details>

---

## Esercizio 12 — Il mese più caldo (difficoltà: •••)

1. Con `pivot_table` costruite la tabella della temperatura media per mese, con i mesi sulle righe e gli anni sulle colonne, con una cifra decimale.
2. Stampate, per ogni anno, il mese più caldo e quello più freddo, ciascuno con la sua temperatura media.
3. Trovate il giorno più caldo e quello più freddo dei tre anni, con la data.

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```python
dfMese = dfMeteo.pivot_table(values="Temperatura mediaC", index="MESE", columns="ANNO", aggfunc="mean").round(1)
print(dfMese)
dfEstremi = pd.DataFrame({
    "MESE_CALDO": dfMese.idxmax(),
    "MEDIA_CALDO": dfMese.max(),
    "MESE_FREDDO": dfMese.idxmin(),
    "MEDIA_FREDDO": dfMese.min(),
})
print(dfEstremi)

sGiornoCaldo = dfMeteo.loc[dfMeteo["Temperatura maxC"].idxmax(), ["CET", "Temperatura maxC"]]
sGiornoFreddo = dfMeteo.loc[dfMeteo["Temperatura minC"].idxmin(), ["CET", "Temperatura minC"]]
print(sGiornoCaldo)
print(sGiornoFreddo)
```

```
ANNO  2013  2014  2015
MESE                  
1      3.0   3.7   2.9
2      1.8   5.1   3.2
3      5.6   9.3   8.0
4     11.8  12.6  12.1
5     14.1  15.3  16.7
6     19.8  20.5  21.2
7     23.4  20.8  26.1
8     22.6  20.3  22.7
9     18.4  18.3  17.6
10    13.5  14.5  11.9
11     7.3   9.3   7.6
12     2.9   4.7   3.7
      MESE_CALDO  MEDIA_CALDO  MESE_FREDDO  MEDIA_FREDDO
ANNO                                                    
2013           7         23.4            2           1.8
2014           7         20.8            1           3.7
2015           7         26.1            1           2.9
CET                 2015-07-22 00:00:00
Temperatura maxC                     37
Name: 932, dtype: object
CET                 2013-02-10 00:00:00
Temperatura minC                     -9
Name: 40, dtype: object
```

**`idxmax` su un DataFrame lavora colonna per colonna**: per ogni anno restituisce l'etichetta della riga con il valore più alto, cioè il mese. `max` lavora allo stesso modo e restituisce il valore. Sono quattro Series con lo stesso indice, gli anni, e `pd.DataFrame` con un dizionario le affianca in una tabella sola: una colonna per chiave, le righe allineate sull'indice. Luglio è il mese più caldo in tutti e tre gli anni, da 20,8 gradi nel 2014 a 26,1 nel 2015; il più freddo è febbraio nel 2013, con 1,8, gennaio nel 2014 e nel 2015. Nel 2014 anche il mese più freddo ha una media di 3,7 gradi, contro l'1,8 e il 2,9 degli altri due anni: un inverno mite, seguito da un'estate fresca.

**Il giorno più caldo si cerca sulla massima, il più freddo sulla minima**: la media di un giorno non dice quanto è stato caldo nel pomeriggio. `idxmax` dà l'etichetta della riga, e `loc` estrae quella riga con le colonne che servono.

Il luglio 2015 ha una media di 26,1 gradi, quasi sei più del luglio 2014: l'estate del 2015 fu una delle più calde registrate in Europa, e il giorno più caldo dei tre anni è il 22 luglio 2015, con 37 gradi.

</details>

---

## Esercizio 13 — Le notti di gelo (difficoltà: •••)

1. Con `pd.cut` dividete la temperatura minima in quattro classi: `gelo` fino a 0 gradi compresi, `freddo` fino a 10, `mite` fino a 20, `caldo` sopra. Verificate che nessun giorno resti fuori.
2. Con `crosstab` stampate quante notti di ciascuna classe ha ogni anno.
3. Aggiungete la colonna `STAGIONE`, ricavata dal mese con `map` e un dizionario, come categoria ordinata da inverno ad autunno. Stampate la tabella stagione × classe prima con i conteggi, poi **in proporzione di riga**, con due decimali.

**Che cos'è la proporzione di riga.** La tabella dei conteggi dice quante notti di gelo ci sono state d'inverno, ma un numero da solo non dice se sono tante: dipende da quante notti d'inverno ci sono in tutto. La proporzione di riga divide ogni conteggio per il **totale della sua riga**: la cella inverno–gelo diventa «notti di gelo d'inverno» diviso «notti d'inverno», cioè la parte delle notti d'inverno che è stata di gelo. Dopo la divisione **ogni riga somma a 1**, e le stagioni si confrontano anche se non hanno lo stesso numero di notti. In `crosstab` lo fa il parametro `normalize=`, nel deck `L10_e`.

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```python
dfMeteo["CLASSE"] = pd.cut(dfMeteo["Temperatura minC"], bins=[-20, 0, 10, 20, 40], labels=["gelo", "freddo", "mite", "caldo"])
iFuori = dfMeteo["CLASSE"].isnull().sum()
iMinima = dfMeteo["Temperatura minC"].min()
iMassima = dfMeteo["Temperatura minC"].max()
print(iFuori, iMinima, iMassima)

dfNotti = pd.crosstab(dfMeteo["ANNO"], dfMeteo["CLASSE"])
print(dfNotti)

dStagioni = {12: "inverno", 1: "inverno", 2: "inverno", 3: "primavera", 4: "primavera", 5: "primavera", 6: "estate", 7: "estate", 8: "estate", 9: "autunno", 10: "autunno", 11: "autunno"}
lOrdine = ["inverno", "primavera", "estate", "autunno"]
dfMeteo["STAGIONE"] = pd.Categorical(dfMeteo["MESE"].map(dStagioni), categories=lOrdine, ordered=True)
dfStagioniConteggi = pd.crosstab(dfMeteo["STAGIONE"], dfMeteo["CLASSE"])
print(dfStagioniConteggi)
dfStagioni = pd.crosstab(dfMeteo["STAGIONE"], dfMeteo["CLASSE"], normalize="index").round(2)
print(dfStagioni)
```

```
0 -9 23
CLASSE  gelo  freddo  mite  caldo
ANNO                             
2013      94     135   131      5
2014      68     152   145      0
2015      88     120   129     13
CLASSE     gelo  freddo  mite  caldo
STAGIONE                            
inverno     187      67     1      0
primavera    39     194    43      0
estate        0      10   248     18
autunno      24     136   113      0
CLASSE     gelo  freddo  mite  caldo
STAGIONE                            
inverno    0.73    0.26  0.00   0.00
primavera  0.14    0.70  0.16   0.00
estate     0.00    0.04  0.90   0.07
autunno    0.09    0.50  0.41   0.00
```

**I bordi di `pd.cut`**: gli intervalli sono chiusi a destra, `(-20, 0]`, `(0, 10]`, `(10, 20]`, `(20, 40]`, quindi lo 0 sta in `gelo`, come chiede il testo. Gli estremi -20 e 40 sono scelti larghi apposta, e il controllo lo conferma: le minime vanno da -9 a 23, e nessun giorno resta fuori.

**Il 2014 non ha nessuna notte sopra i 20 gradi**, e il 2015 ne ha 13: è di nuovo l'estate del 2015. Ma il 2015 ha anche quindici giorni di dicembre in meno, quindi le sue notti di gelo sono contate su un inverno incompleto: 88 è un valore **per difetto**.

**La proporzione di riga, con i numeri.** Nei tre anni le notti d'inverno sono 187 + 67 + 1 + 0 = **255**, e 187 sono di gelo: 187 / 255 = **0,73**. È la prima cella della seconda tabella, e si legge «delle notti d'inverno, il 73% è stato di gelo». La riga dell'inverno diventa 0,73, 0,26, 0,00, 0,00, e somma a 1, come ogni riga: ogni notte d'inverno sta in una classe sola. Stampata somma a 0,99, ma è l'arrotondamento: l'unica notte mite, 1 / 255 = 0,004, a due decimali diventa 0,00. Lo stesso per le altre stagioni, ciascuna divisa per il suo totale, 276 notti la primavera e l'estate, 273 l'autunno.

**Perché non bastano i conteggi.** Qui le stagioni hanno quasi lo stesso numero di notti, e i conteggi si confronterebbero anche così; ma l'inverno ha 255 notti e non 270 perché al dicembre 2015 mancano 15 giorni. Con le proporzioni quella differenza non pesa: si confronta la **composizione** di ogni stagione, non la sua dimensione.

**La riga, non la colonna.** Dividendo per il totale della **colonna**, `normalize="columns"`, la stessa cella risponderebbe a un'altra domanda: «delle 250 notti di gelo, quante sono state d'inverno?», 187 / 250 = 0,75. I conteggi sono gli stessi, il denominatore no. Prima si scrive la domanda, poi si sceglie il denominatore.

In autunno metà delle notti è fredda e il 41% mite: è la stagione con le notti più varie. Senza la categoria ordinata le stagioni uscirebbero in ordine alfabetico, autunno, estate, inverno, primavera.

</details>

---

## Esercizio 14 — I giorni di pioggia (difficoltà: •••)

1. Stampate quante volte compare ciascun valore della colonna `Eventi`, mancanti compresi. Aggiungete la colonna `PIOGGIA`, vera quando `Eventi` contiene `Pioggia`, e costruite con `pivot_table` la tabella dei giorni di pioggia per mese e anno.
2. Costruite due tabelle per anno e mese: `dfGiorni`, con i giorni di pioggia, e `dfMillimetri`, con la somma di `Precipitazionimm`. Affiancatele con un `merge`, e stampate i mesi del 2014.
3. Il dicembre 2015 non ha nessun giorno di pioggia: è vero? E guardate il massimo di `Precipitazionimm`: è plausibile?

### Soluzione

<details>
<summary>Mostra la soluzione</summary>

```python
sEventi = dfMeteo["Eventi"].value_counts(dropna=False)
print(sEventi)
dfMeteo["PIOGGIA"] = dfMeteo["Eventi"].str.contains("Pioggia", na=False)
dfPioggia = dfMeteo.pivot_table(values="PIOGGIA", index="MESE", columns="ANNO", aggfunc="sum")
print(dfPioggia)

dfGiorni = dfMeteo.groupby(["ANNO", "MESE"], as_index=False)["PIOGGIA"].sum()
dfMillimetri = dfMeteo.groupby(["ANNO", "MESE"], as_index=False)["Precipitazionimm"].sum()
dfAffiancati = pd.merge(dfGiorni, dfMillimetri, on=["ANNO", "MESE"], how="inner", validate="1:1")
df2014 = dfAffiancati[dfAffiancati["ANNO"] == 2014]
print(df2014)

sPiovosissimo = dfMeteo.loc[dfMeteo["Precipitazionimm"].idxmax(), ["CET", "Eventi", "Precipitazionimm"]]
print(sPiovosissimo)
```

```
Eventi
NaN                                  442
Nebbia                               216
Pioggia                              166
Nebbia-Pioggia                        99
Pioggia-Temporale                     88
Nebbia-Pioggia-Temporale              16
Temporale                             14
Pioggia-Neve                          13
Nebbia-Pioggia-Neve                   11
Neve                                   5
Pioggia-Grandine-Temporale             4
Nebbia-Pioggia-Grandine-Temporale      3
Nebbia-Temporale                       2
Nebbia-Neve                            1
Name: count, dtype: int64
ANNO  2013  2014  2015
MESE                  
1       10    13     6
2        7    18    10
3       14    10     9
4       16     8     9
5       18    13    13
6        6    16     8
7       12    19     4
8        9    17    12
9        6    12    11
10      14    10    15
11      14    20     3
12       9     9     0
    ANNO  MESE  PIOGGIA  Precipitazionimm
12  2014     1       13            113.55
13  2014     2       18            130.29
14  2014     3       10             35.04
15  2014     4        8             44.96
16  2014     5       13             11.16
17  2014     6       16             66.80
18  2014     7       19             37.82
19  2014     8       17             13.67
20  2014     9       12              0.50
21  2014    10       10             27.42
22  2014    11       20            190.75
23  2014    12        9             34.53
CET                 2015-05-20 00:00:00
Eventi                Pioggia-Temporale
Precipitazionimm                 480.06
Name: 869, dtype: object
```

**`Eventi` è un elenco scritto in una cella**: `Nebbia-Pioggia-Temporale` è un giorno con tre eventi. Contare solo `== "Pioggia"` perderebbe tutti i giorni in cui ha piovuto e ha fatto anche altro: `str.contains` li prende tutti. `na=False` tratta come «niente pioggia» i 442 giorni senza eventi, che altrimenti renderebbero la maschera inutilizzabile come filtro.

**La somma di `True` conta i `True`**: per questo `aggfunc="sum"` sulla colonna `PIOGGIA` dà il numero di giorni.

**Il merge su due colonne**: la chiave è la coppia anno–mese, e `validate="1:1"` conferma che ogni coppia compare una volta per parte. Le due tabelle hanno le stesse 36 righe, quindi qui il merge non perde e non moltiplica niente.

**Il dicembre 2015 ha zero giorni di pioggia, ma è un dicembre di 16 giorni**: l'esercizio 11 l'aveva trovato. Zero su sedici giorni secchi è comunque un dicembre molto asciutto, ma non si confronta con i nove giorni del 2013 e del 2014 come se fosse un mese intero.

**480 millimetri in un giorno non sono plausibili**: a Milano piove circa un metro d'acqua in un anno intero. È quasi certamente un errore della stazione o della trascrizione, e la somma dei millimetri del maggio 2015 ne è falsata. E non è l'unico segno: nel settembre 2014 i giorni di pioggia sono 12 e i millimetri mezzo, nel maggio 2014 13 e 11. **La colonna dei millimetri non è affidabile**, e la tabella affiancata del punto 2 serve proprio a vederlo: due misure della stessa cosa che non si somigliano. Pandas non lo segnala: un numero sbagliato ma possibile per il tipo della colonna è un numero come un altro. Lo trova solo chi guarda i massimi.

</details>
