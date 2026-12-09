# L10 — pandas

> **Da leggere prima della lezione, e da riprendere studiando.** `L10` non ha videolezione. Il materiale sono **cinque deck**, uno per argomento, con il codice eseguito e le uscite vere: `L10_a` leggere i dati, `L10_b` selezionare, `L10_c` lavorare su un DataFrame, `L10_d` combinare più DataFrame, `L10_e` tabelle e categorie. Questa dispensa non li riassume: dice **che cosa li tiene insieme**, il modo di ragionare che serve in tutti e cinque, e gli errori che pandas non segnala.

Gli esempi usano il meteo di Milano del 2011, lo stesso dei deck, e girano dalla cartella dove li salvate:

```python
import pathlib as pl
import pandas as pd

dati = pl.Path.home() / "InfoCourse" / "03_FocusOnData" / "data"
```

---

## 1. Da L09 a pandas

In `L09` un file si leggeva riga per riga: si apriva, si saltava l'intestazione, si spezzava ogni riga, si convertiva il campo, si gestiva il campo vuoto. Ecco la media delle temperature minime del 2011, in quel modo:

```python
lMinime = []
with open(dati / "MeteoMilano2011.csv", encoding="utf-8") as f:
    f.readline()                      # la riga vuota in testa
    f.readline()                      # l'intestazione
    for sRiga in f:
        lCampi = sRiga.split(",")
        if lCampi[3] != "":
            lMinime.append(int(lCampi[3]))
fMediaPYT = sum(lMinime) / len(lMinime)
print(len(lMinime), round(fMediaPYT, 2))
```

```
363 7.66
```

La stessa cosa con pandas:

```python
dfMeteo = pd.read_csv(dati / "MeteoMilano2011.csv")
fMediaPandas = dfMeteo["Temperatura minC"].mean()
iGiorni = dfMeteo["Temperatura minC"].count()
print(iGiorni, round(fMediaPandas, 2))
```

```
363 7.66
```

Lo stesso numero. **Che cosa è cambiato.** `read_csv` ha fatto tutto il lavoro della lettura: ha saltato la riga vuota, ha preso i nomi dall'intestazione, ha spezzato le righe, ha riconosciuto i numeri, ha messo `NaN` dove il campo era vuoto. E `mean()` ha lavorato su **una colonna intera**, senza un ciclo, saltando i mancanti.

**Che cosa non è cambiato.** Le domande da farsi sul file sono le stesse di `L09`: qual è il separatore, dove sta l'intestazione, che cosa c'è nei campi vuoti, quante righe devono esserci. pandas risponde da solo quando il file è ordinato; quando non lo è, **sbaglia senza dirlo**, e le domande tocca farsele comunque. È il filo di tutta la lezione.

---

## 2. Che cosa ho in mano

pandas ha due oggetti:

- la **Series**, una colonna: una sequenza di valori, tutti dello stesso tipo, ciascuno con un'**etichetta**;
- il **DataFrame**, una tabella: più colonne con le stesse etichette di riga. Ogni colonna di un DataFrame è una Series.

Le etichette delle righe sono l'**indice**. Appena caricato un file, l'indice è 0, 1, 2, … e sembra una posizione; ma è un'etichetta, e dopo un filtro o un ordinamento le etichette restano quelle di prima. Per questo esistono due modi di prendere le righe: **`iloc` per posizione, `loc` per etichetta** (`L10_b`).

**Quasi ogni operazione restituisce un oggetto nuovo**, e quasi ogni errore di questa lezione viene dal non sapere quale. La tabella dice che cosa restituiscono le operazioni più comuni:

| Operazione | Restituisce |
|:---|:---|
| `df["colonna"]` | una Series |
| `df[["colonna"]]`, `df[["a", "b"]]` | un DataFrame |
| `df[maschera]`, `df.loc[maschera, ["a", "b"]]` | un DataFrame, con le righe che passano |
| `df.loc[etichetta]`, `df.iloc[posizione]` | una Series: una riga, con i nomi delle colonne come indice |
| `df.loc[etichetta, "colonna"]` | un valore solo |
| `s.sum()`, `s.mean()`, `s.count()`, `s.max()` | un valore solo |
| `df.sum()`, `df.mean()` | una Series: un valore per colonna |
| `s.value_counts()` | una Series: un conteggio per valore |
| `df.groupby("k")["c"].mean()` | una Series, con i gruppi come indice |
| `df.groupby("k", as_index=False)["c"].mean()` | un DataFrame, con i gruppi come colonna |
| `pd.merge(...)`, `pd.concat(...)`, `pivot_table(...)`, `pd.crosstab(...)` | un DataFrame |
| `df.shape` | una tupla, (righe, colonne) |
| `df.dtypes` | una Series: un tipo per colonna |

Per questo, in tutto il materiale di `L10`, **ogni risultato si salva in una variabile e poi si stampa**, e la variabile ha il **prefisso del tipo**: `df` per un DataFrame, `s` per una Series, `i` per un intero, `f` per un numero con la virgola, `t` per una tupla, `m` per una maschera di `True` e `False`. Scegliere il prefisso obbliga a chiedersi che cosa restituisce il metodo, prima di usarlo.

```python
sMinime = dfMeteo["Temperatura minC"]
dfMinime = dfMeteo[["Temperatura minC"]]
tDimensioni = dfMeteo.shape
fMinimaPiuBassa = sMinime.min()
print(type(sMinime).__name__, type(dfMinime).__name__, tDimensioni, fMinimaPiuBassa)
```

```
Series DataFrame (365, 23) -8.0
```

**Un metodo non cambia l'oggetto su cui lavora**: ne restituisce uno nuovo. `dfMeteo.sort_values("Temperatura minC")` da solo calcola la tabella ordinata e la butta via; per tenerla va assegnata, `dfOrdinato = dfMeteo.sort_values(...)`. È la stessa regola delle stringhe di Python: `s.upper()` non cambia `s`.

---

## 3. Caricare un file: i sette passi

`L10_a` è costruito su una procedura, perché **un file caricato male spesso non dà errore**: dà una tabella sbagliata, e l'errore si scopre a metà dell'analisi.

1. **Guardare il file grezzo**, dalla shell, prima di Python: `head`, e `cat -A` per i caratteri invisibili. Separatore, intestazione, separatore decimale, formato delle date, righe in più in testa.
2. **Controllare l'encoding**: se le lettere accentate escono storte, il file non è UTF-8, e serve `encoding=`.
3. **Caricare un campione**, con `nrows=`.
4. **Ispezionare il campione**: `info()`, `head()`, i tipi delle colonne. Una colonna di numeri letta come `object` vuol dire che qualcosa nel file non è un numero.
5. **Caricare il file completo**, con i parametri trovati: `sep=`, `decimal=`, `encoding=`, `skiprows=`, `dtype=`, `na_values=`.
6. **Convertire le date**, con `pd.to_datetime` o `parse_dates=`, e controllare l'ordine di giorno e mese.
7. **Verificare il risultato**: righe e colonne contro quelle del file (`wc -l`), tipi, mancanti, valori fuori scala.

Il passo 7 sul meteo del 2011:

```python
tDimensioni = dfMeteo.shape
sMancanti = dfMeteo.shape[0] - dfMeteo.count()
sMancantiVeri = sMancanti[sMancanti > 0]
print(tDimensioni)
print(sMancantiVeri)
```

```
(365, 23)
Temperatura maxC               2
Temperatura mediaC             2
Temperatura minC               2
Punto di rugiadaC              2
MeanDew PointC                 2
Min DewpointC                  2
Max Umidità                    2
 Mean Umidità                  2
 Min Umidità                   2
 Max VisibilitàKm             41
 Mean VisibilitàKm            41
 Min VisibilitàkM             41
 Max Velocità RafficaKm/h    341
 CloudCover                   84
 Eventi                      188
dtype: int64
```

365 righe, una per giorno del 2011: il conto torna con il calendario. I mancanti sono **contati**, non solo cercati: `shape[0] - count()` dà, per ogni colonna, le righe meno i valori presenti. Che la raffica manchi in 341 giorni è un'informazione sul file, da sapere prima di farne la media.

---

## 4. Quattro famiglie di operazioni

Dopo il caricamento, le operazioni di `L10` sono di quattro famiglie. Per ciascuna, la domanda a cui risponde, un esempio minimo e il deck dove sta tutto il resto.

### Selezionare — quali righe, quali colonne (`L10_b`)

La domanda: *quali giorni hanno avuto una minima sotto zero, e quanto?* Una condizione su una colonna dà una **maschera**, una Series di `True` e `False`; la maschera fra parentesi quadre tiene le righe vere.

```python
mGelo = dfMeteo["Temperatura minC"] < 0
dfGelo = dfMeteo.loc[mGelo, ["CET", "Temperatura minC"]]
iGiorniGelo = mGelo.sum()
print(iGiorniGelo)
print(dfGelo.head(3))
```

```
83
        CET  Temperatura minC
0  2011-1-1              -4.0
1  2011-1-2              -5.0
2  2011-1-3              -3.0
```

La somma di una maschera conta i `True`. Due condizioni si combinano con `&` (e), `|` (oppure), `~` (non), **ciascuna fra parentesi tonde**: `(cond1) & (cond2)`. Le etichette 0, 1, 2 dell'uscita sono quelle di `dfMeteo`: il filtro le conserva.

### Riassumere e raggruppare — una statistica, o una per gruppo (`L10_c`)

La domanda: *quanto fa freddo, in media, mese per mese?* `groupby` divide le righe per valore della chiave, calcola la statistica su ciascun gruppo, e rimette insieme i risultati.

```python
dfMeteo["CET"] = pd.to_datetime(dfMeteo["CET"])
dfMeteo["MESE"] = dfMeteo["CET"].dt.month
sMinimaMese = dfMeteo.groupby("MESE")["Temperatura minC"].mean().round(1)
iMeseFreddo = sMinimaMese.idxmin()
print(sMinimaMese.head(4))
print(iMeseFreddo)
```

```
MESE
1   -2.3
2   -0.5
3    3.2
4    9.1
Name: Temperatura minC, dtype: float64
12
```

Il mese più freddo del 2011, per le minime, è **dicembre**, non gennaio: è la risposta che `L09_aula` aveva trovato con un ciclo e un dizionario. `idxmin` dà l'**etichetta** del minimo, qui il mese; `min` darebbe il valore.

### Combinare — più tabelle in una (`L10_d`)

Due operazioni diverse. **`concat`** mette le tabelle **una sotto l'altra**, quando hanno le stesse colonne: due anni dello stesso file. **`merge`** le mette **una accanto all'altra**, accoppiando le righe sui valori di una chiave: due tabelle che descrivono le stesse cose da due lati.

```python
dfMeteo12 = pd.read_csv(dati / "MeteoMilano2012.csv")
dfMeteo12["CET"] = pd.to_datetime(dfMeteo12["CET"])
dfMeteo12["MESE"] = dfMeteo12["CET"].dt.month
dfMese11 = dfMeteo.groupby("MESE", as_index=False)["Temperatura minC"].mean()
dfMese12 = dfMeteo12.groupby("MESE", as_index=False)["Temperatura minC"].mean()
dfConfronto = pd.merge(dfMese11, dfMese12, on="MESE", how="inner", suffixes=("_2011", "_2012"), validate="1:1")
print(dfConfronto.round(1).head(3))
```

```
   MESE  Temperatura minC_2011  Temperatura minC_2012
0     1                   -2.3                   -4.1
1     2                   -0.5                   -6.4
2     3                    3.2                    3.2
```

Tre parametri da scrivere sempre: **`how=`**, che dice che cosa fare delle righe senza coppia (`"inner"` le perde, `"outer"` le tiene tutte); **`suffixes=`**, per le colonne con lo stesso nome; **`validate=`**, che ferma il merge con un errore se una chiave si ripete dove non dovrebbe. Senza `validate`, una chiave ripetuta **moltiplica le righe** in silenzio.

### Classificare e tabulare — classi, conteggi, tabelle (`L10_e`)

La domanda: *quante notti di gelo, fredde, miti?* `pd.cut` trasforma un numero in una **classe**, definita da soglie; `value_counts` e `crosstab` contano le classi, `pivot_table` calcola una statistica per ogni coppia di valori.

```python
dfMeteo["NOTTE"] = pd.cut(dfMeteo["Temperatura minC"], bins=[-20, 0, 10, 30], labels=["gelo", "fredda", "mite"])
sNotti = dfMeteo["NOTTE"].value_counts(sort=False)
iFuori = dfMeteo["NOTTE"].isnull().sum()
print(sNotti)
print(iFuori)
```

```
NOTTE
gelo       94
fredda    108
mite      161
Name: count, dtype: int64
2
```

Le soglie fanno intervalli **chiusi a destra**: `(-20, 0]` contiene lo 0 e non il -20. Per questo le notti di gelo sono 94 e non 83 come nel filtro di prima, che chiedeva `< 0`: le 11 notti a zero gradi stanno nella classe del gelo.

Contare i mancanti dopo `pd.cut` dice se qualche valore è rimasto fuori da tutte le classi. Qui sono 2, e non sono valori rimasti fuori: sono i due giorni senza minima, già mancanti prima, come aveva detto il passo 7. Il conto si confronta sempre con quello di partenza.

La tabella finale di `L10_e`, «Quale strumento», mette in fila le domande e gli strumenti: va letta per ultima, quando i cinque deck sono fatti.

---

## 5. Gli errori che pandas non segnala

In Python di base un errore si fa quasi sempre notare: un `TypeError`, un `IndexError`, il programma che si ferma. In pandas molti errori **producono un risultato**, che ha l'aspetto giusto ed è sbagliato. L'elenco raccoglie quelli dei cinque deck; per ciascuno, il controllo che lo rivela.

| L'errore | Che cosa succede | Il controllo |
|:---|:---|:---|
| un codice letto come numero | `00101` diventa `101`, e `== "00101"` trova zero righe (`L10_a`) | `dtypes`; `dtype={"colonna": str}` |
| il separatore sbagliato | una colonna sola, con dentro le righe intere, o un errore molte righe più in basso (`L10_a`) | `shape` contro il file |
| uno spazio nel nome di una colonna | `df["Eventi"]` dà `KeyError`, la colonna è `" Eventi"` (`L10_a`, `L10_c`) | `df.columns`; `columns.str.strip()` |
| le date con il giorno prima del mese | `01/11/09` diventa l'11 gennaio, e resta una data (`L10_a`) | guardare qualche data; `format=` |
| i mancanti saltati nei calcoli | `mean()` è la media dei presenti, non di tutte le righe (`L10_c`) | `count()` contro `shape[0]` |
| `groupby` su una chiave con mancanti | le righe con la chiave mancante spariscono dai gruppi (`L10_c`) | il totale prima e dopo; `dropna=False` |
| un risultato non assegnato | `df.sort_values(...)` da solo non cambia `df` (`L10_b`) | stampare `df` dopo |
| `and` al posto di `&`, `&` senza parentesi | un errore, questa volta: ma il messaggio non aiuta (`L10_b`) | una maschera per condizione |
| una modifica dopo un filtro | `SettingWithCopyWarning`, e la colonna forse non cambia (`L10_b`) | `.copy()` dopo il filtro |
| `concat` senza `ignore_index` | etichette ripetute, e `loc[0]` restituisce più righe (`L10_d`) | `ignore_index=True` |
| un merge su una chiave ripetuta | le righe si moltiplicano (`L10_d`) | le righe prima e dopo; `validate=` |
| un merge senza `how=` | `"inner"` perde le righe senza coppia (`L10_d`) | scrivere `how=` sempre |
| categorie scritte diversamente dai dati | i valori diventano `NaN` (`L10_e`) | `value_counts(dropna=False)` |
| il primo bordo di `pd.cut` | il valore uguale alla prima soglia resta fuori (`L10_e`) | `isnull().sum()`; `include_lowest=True` |
| testo in ordine alfabetico | nel `groupby` l'autunno viene prima dell'inverno (`L10_e`) | una categoria ordinata |

La regola che li copre quasi tutti: **ogni passaggio finisce con un conto**, fatto per un'altra strada. Le righe prima e dopo un filtro o un merge, la somma prima e dopo un raggruppamento, i mancanti prima e dopo una conversione. Quando un conto non torna, è lì che c'è qualcosa da capire.

---

## 6. Come si studia L10

1. **I cinque deck, in ordine**, da `L10_a` a `L10_e`. Il codice dei deck si può copiare ed eseguire: farlo, e cambiare qualcosa per vedere che cosa succede, vale più di rileggerlo.
2. **`L10_esercizi.md`**: tre gradini, seguire il codice, trovare l'errore, scrivere. Le soluzioni sono sotto ogni esercizio.
3. **L'autovalutazione `A05`**, prima della sessione in aula.
4. **La challenge `L10_challenge.md`**, in aula alla fine di `A05`: per chi vuole spingersi più in là.

**Il riepilogo delle funzioni**, `riepilogo_funzioni_python.md`, ha le sezioni di pandas: è il vocabolario dell'esame FOD, e conviene tenerlo aperto mentre si fanno gli esercizi.
