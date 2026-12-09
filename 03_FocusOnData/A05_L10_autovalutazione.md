# Autovalutazione — pandas

**Lezione coperta:** `L10` — pandas: leggere i dati, selezionare, lavorare su un DataFrame, combinare più DataFrame, tabelle e categorie

**Quando farla.** Da solo, **prima** della sessione `A05`. In aula la commentiamo insieme: chi arriva avendola fatta sa già su che cosa chiedere.

**Come funziona.** Due parti.

- **Otto domande a risposta multipla.** Sotto ciascuna trovi la risposta giusta **e il motivo per cui le altre sono sbagliate**: quelle spiegazioni sono la parte che insegna, quindi leggile anche quando hai indovinato.
- **Sei programmi da scrivere.** Aprili nell'editor, uno per file, e **mandali in esecuzione**: è scrivendo il codice che scopri se hai capito davvero. I primi quattro hanno un **caso piccolo**, una sola scuola che puoi controllare a occhio, e tutti hanno un **controllo** sull'intero file, che dice se il programma regge. Il sesto parte da un file di cui non ti diciamo niente: caricarlo da solo è l'esercizio.

**Non è un voto.** Serve a scoprire che cosa non sai prima che te lo chieda qualcun altro. Se sbagli, segna il numero e portalo in aula.

## I dati

I primi cinque programmi usano quattro file del Ministero dell'Istruzione, tutti dell'anno scolastico 2017/18 e delle sole scuole statali. Sono in `~/InfoCourse/03_FocusOnData/data/`, compressi: pandas legge un `.csv.gz` come un `.csv`, senza bisogno di decomprimerlo. Il separatore è la virgola.

- **`ALUCORSOINDCLASTA20171820180831.csv.gz`** — le classi. Una riga per scuola e anno di corso:
    - `ANNOSCOLASTICO` — l'anno scolastico, `201718`
    - `CODICESCUOLA` — il codice della scuola, dieci caratteri
    - `ORDINESCUOLA` — primaria, secondaria di primo grado, secondaria di secondo grado
    - `ANNOCORSOCLASSE` — l'anno di corso: da 1 a 5 per la primaria, **7 per le pluriclassi**, cioè le classi che raggruppano più anni di corso; da 1 a 3 per la secondaria di primo grado; da 1 a 6 per quella di secondo grado
    - `CLASSI` — quante classi
    - `ALUNNIMASCHI`, `ALUNNIFEMMINE` — quanti alunni e quante alunne
- **`ALUITASTRACITSTA20171820180831.csv.gz`** — la cittadinanza. Una riga per scuola e anno di corso, con `ANNOCORSO` da 1 a 5 per la primaria:
    - `ANNOSCOLASTICO`, `CODICESCUOLA`, `ORDINESCUOLA`, `ANNOCORSO`
    - `ALUNNI` — il totale
    - `ALUNNICITTADINANZAITALIANA`, `ALUNNICITTADINANZANONITALIANA`
    - `ALUNNICITTADINANZANONITALIANAPAESIUE`, `ALUNNICITTADINANZANONITALIANAPAESINONUE` — i non italiani, divisi fra paesi dell'Unione Europea e no
- **`SCUANAGRAFESTAT20171820170901.csv.gz`** — l'anagrafe delle scuole. Una riga per scuola, venti colonne: fra le altre `AREAGEOGRAFICA`, `REGIONE`, `PROVINCIA`, `CODICESCUOLA`, `DENOMINAZIONESCUOLA`, `CAPSCUOLA`, `DESCRIZIONECOMUNE`, `DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA` (scuola dell'infanzia, primaria, liceo scientifico, ...), `SITOWEBSCUOLA`. Quando un dato manca, il campo contiene `Non Disponibile`.
- **`ALUCORSOETASTA20171820180831.csv.gz`** — l'età. Una riga per scuola, anno di corso e fascia d'età:
    - `ANNOSCOLASTICO`, `CODICESCUOLA`, `ORDINESCUOLA`, `ANNOCORSO`
    - `FASCIAETA` — l'età, come testo: `14 anni`, `< di 14 anni`, `> di 18 anni`, `Non Classificabile`, ...
    - `ALUNNI` — quanti alunni

Prima di scrivere il caricamento **guarda il file**. Un file compresso non si legge con `head`, ma si decomprime al volo:

```bash
gzip -dc ~/InfoCourse/03_FocusOnData/data/ALUCORSOINDCLASTA20171820180831.csv.gz | head -5
```

---

# Parte 1 — Domande

## 1 — Un anno che è un numero

```python
dfClassi = pd.read_csv(dati / "ALUCORSOINDCLASTA20171820180831.csv.gz")
print(dfClassi.describe())
```

Nella prima colonna dell'uscita compare:

```
       ANNOSCOLASTICO
count        119106.0
mean         201718.0
std               0.0
min          201718.0
```

Che cosa conviene fare?

- **A** niente: la media è giusta, tutte le righe sono dello stesso anno
- **B** convertire la colonna con `pd.to_datetime(dfClassi["ANNOSCOLASTICO"])`
- **C** leggere il file con `dtype={"ANNOSCOLASTICO": str}`
- **D** togliere la colonna con `drop`, perché ha un solo valore

<details>
<summary>Mostra la risposta</summary>

**C**. `201718` non è una quantità ma un **codice**: l'anno scolastico 2017/18 scritto senza barra. pandas vede solo cifre e lo legge come `int64`, quindi `describe` ne calcola media e deviazione standard. Letto come stringa, esce dalle statistiche e resta quello che è.

- *A* — i numeri sono giusti, ma non vogliono dire niente: è la media di un'etichetta. E il tipo sbagliato morde più avanti: un `merge` su questa colonna con un DataFrame che l'ha letta come stringa si ferma con `ValueError: You are trying to merge on object and int64 columns`;
- *B* — `pd.to_datetime` legge un intero come **nanosecondi dal 1° gennaio 1970**, e dà `1970-01-01 00:00:00.000201718`. Nessun errore, una data senza senso;
- *D* — in questo file la colonna è costante, ma è l'unica cosa che dice di che anno sono i dati: se domani se ne aggiunge un secondo anno, serve. Toglierla non corregge il tipo.

</details>

---

## 2 — Il CAP

Nell'anagrafe delle scuole i dati mancanti sono scritti `Non Disponibile`. Si legge così:

```python
dfAnagrafe = pd.read_csv(dati / "SCUANAGRAFESTAT20171820170901.csv.gz", na_values=["Non Disponibile"])
print(dfAnagrafe["CAPSCUOLA"].head(3).tolist())
```

Il file, nelle prime tre righe, contiene i CAP `32020`, `09170` e `20050`. Che cosa stampa?

- **A** `['32020', '09170', '20050']`
- **B** `[32020, 9170, 20050]`
- **C** `[32020.0, 9170.0, 20050.0]`
- **D** `[nan, nan, nan]`

<details>
<summary>Mostra la risposta</summary>

**C**, `[32020.0, 9170.0, 20050.0]`, con un `DtypeWarning: Columns (9) have mixed types`. Il CAP di Oristano ha perso lo zero.

Senza `na_values` la colonna conteneva anche il testo `Non Disponibile`, e pandas era costretto a leggerla tutta come stringhe: il CAP restava giusto **per caso**. Tolto il testo, restano solo cifre e mancanti, e pandas prova a farne numeri: `float` e non `int`, perché `NaN` è un `float`. Il file è grande, pandas lo legge a pezzi, e in qualche pezzo la colonna resta testo: da qui l'avviso di tipi misti.

- *A* — è quello che serve, e si ottiene dicendolo: `dtype={"CAPSCUOLA": str}`, insieme a `na_values`. Un CAP è un codice, come il codice dell'ateneo in `E05`;
- *B* — un intero non può contenere `NaN`, e nel file ci sono 744 CAP mancanti;
- *D* — `na_values` trasforma in mancante solo il testo indicato, non le cifre.

</details>

---

## 3 — Cercare un nome

Con l'anagrafe letta con `na_values=["Non Disponibile"]` e il CAP come stringa:

```python
mGalilei = dfAnagrafe["DENOMINAZIONESCUOLA"].str.contains("GALILEI")
print(mGalilei.sum())
print(dfAnagrafe[mGalilei].shape)
```

Che cosa succede?

- **A** stampa `297` e poi `(297, 20)`
- **B** stampa `297`, poi si ferma con un errore
- **C** si ferma con un errore alla prima riga
- **D** stampa `0` e poi `(0, 20)`, perché i nomi sono in maiuscolo

<details>
<summary>Mostra la risposta</summary>

**B**: stampa `297`, poi `ValueError: Cannot mask with non-boolean array containing NA / NaN values`. Quindici scuole hanno il nome `Non Disponibile`, diventato `NaN`, e su un mancante `str.contains` non risponde né `True` né `False`: risponde `NaN`. La somma ignora i mancanti, come ogni statistica di pandas, e dà 297; il filtro invece vuole solo vero o falso, e si ferma.

Si dice che cosa fare dei mancanti: `str.contains("GALILEI", na=False)`, e il filtro funziona.

- *A* — sarebbe vero senza `na_values`: allora `Non Disponibile` è un testo come gli altri, e non contiene `GALILEI`. È lo stesso `na_values` della domanda 2 che sposta il problema;
- *C* — `str.contains` su una colonna con mancanti non dà errore: restituisce una Series con dentro dei `NaN`;
- *D* — i nomi nel file **sono** in maiuscolo, e anche la ricerca: `"Galilei"` invece darebbe 0, perché `str.contains` distingue maiuscole e minuscole, a meno di `case=False`.

</details>

---

## 4 — Quanti alunni in una classe

Con la colonna `ALUNNI`, somma di maschi e femmine, due modi di calcolare quanti alunni ha in media una classe:

```python
print((dfClassi["ALUNNI"] / dfClassi["CLASSI"]).mean())          # 18.77
print(dfClassi["ALUNNI"].sum() / dfClassi["CLASSI"].sum())       # 20.11
```

Quale dei due risponde alla domanda «quanti alunni ha, in media, una classe italiana»?

- **A** il primo, perché calcola la media riga per riga
- **B** il secondo
- **C** tutti e due: la differenza viene dagli arrotondamenti
- **D** nessuno dei due: bisogna togliere prima le pluriclassi

<details>
<summary>Mostra la risposta</summary>

**B**, 20,11: tutti gli alunni divisi per tutte le classi.

- *A* — la media dei rapporti dà a ogni **riga** lo stesso peso. Ma una riga è una scuola in un anno di corso, e può contenere una classe o ventinove: la riga con una classe di un solo alunno conta quanto una riga con ventinove classi piene. Le righe piccole sono le scuole piccole, con classi poco numerose, e abbassano la media a 18,77. È la media giusta per un'altra domanda, «quanti alunni per classe ha in media una scuola, anno per anno»;
- *C* — 1,3 alunni non sono un arrotondamento: le due espressioni calcolano due cose diverse;
- *D* — le pluriclassi sono classi vere, con alunni veri: toglierle cambierebbe di poco il numero, non il metodo. Sono un problema quando si conta per anno di corso, non quando si conta per classe — vedi la domanda 6.

</details>

---

## 5 — Contare le classi

```python
print(dfClassi.groupby("ORDINESCUOLA")["CLASSI"].count())
```

Per la scuola primaria stampa `69182`. Quante classi di scuola primaria ci sono?

- **A** 69182
- **B** più di 69182
- **C** meno di 69182, perché alcune scuole compaiono più volte
- **D** non si può sapere da questo file

<details>
<summary>Mostra la risposta</summary>

**B**: 132256. `count()` conta le **righe** del gruppo che hanno un valore, non somma il loro contenuto; e una riga, qui, è una scuola in un anno di corso, che può avere più sezioni. Le classi si ottengono con `sum()`:

```python
print(dfClassi.groupby("ORDINESCUOLA")["CLASSI"].sum())
```

- *A* — 69182 è il numero di coppie scuola–anno di corso della primaria: la riga dei numeri che `count()` restituisce è la stessa per ogni colonna, perché nel file non ci sono mancanti;
- *C* — una scuola compare più volte, una per anno di corso, ed è giusto così: ciascuna riga ha le sue classi, e vanno sommate tutte;
- *D* — la colonna `CLASSI` dice proprio quante classi ha ogni riga.

</details>

---

## 6 — Due righe o cinque

La stessa scuola primaria nei due file:

```
classi:        ANNOCORSOCLASSE  CLASSI  ALUNNI
                             7       2      24
                             1       1      14

cittadinanza:  ANNOCORSO  ALUNNI
                       5       9
                       4       5
                       3       5
                       2       5
                       1      14
```

Perché il primo file ha due righe e il secondo cinque?

- **A** i due file sono di anni diversi, e la scuola è cambiata
- **B** il primo file ha perso tre righe
- **C** nel primo file gli alunni dal secondo al quinto anno sono in pluriclassi, e il secondo file li conta anno per anno
- **D** il primo file conta solo gli alunni italiani

<details>
<summary>Mostra la risposta</summary>

**C**. Il secondo, il terzo, il quarto e il quinto anno sono troppo piccoli per avere ciascuno una classe: stanno in **due pluriclassi**, e il file delle classi le registra con `ANNOCORSOCLASSE` uguale a 7. Il file della cittadinanza conta gli alunni, non le classi, e li mette ciascuno nel suo anno: 9 + 5 + 5 + 5 = 24. I totali coincidono, 38 e 38.

La conseguenza va oltre questa scuola: gli alunni di prima primaria sono **481586** nel file delle classi e **486490** in quello della cittadinanza. I 4904 di differenza sono nelle pluriclassi. Nessuno dei due file è sbagliato: rispondono a due domande diverse, e lo dice la descrizione delle colonne.

- *A* — i due file hanno la stessa data, e `ANNOSCOLASTICO` è lo stesso;
- *B* — i totali coincidono: non manca nessuno;
- *D* — il file delle classi conta maschi e femmine, di qualunque cittadinanza.

</details>

---

## 7 — Quante righe dopo il merge

`dfClassi` ha 119106 righe, più righe per scuola. `dfGeo` ha 51216 righe, una per scuola: è l'anagrafe con poche colonne. Ogni codice di `dfClassi` è anche in `dfGeo`; 22828 scuole di `dfGeo` non sono in `dfClassi`.

```python
dfTutto = pd.merge(dfClassi, dfGeo, on="CODICESCUOLA", how="outer")
print(dfTutto.shape[0])
```

Che cosa stampa?

- **A** `119106`
- **B** `141934`
- **C** `170322`
- **D** `51216`

<details>
<summary>Mostra la risposta</summary>

**B**, 141934: le 119106 righe di `dfClassi`, ciascuna con i dati della sua scuola, più una riga per ognuna delle 22828 scuole che stanno solo nell'anagrafe. Con `indicator=True` la colonna `_merge` le separa: 119106 `both`, 22828 `right_only`, nessuna `left_only`. Sono soprattutto scuole dell'infanzia, 13673, che il file delle classi non rileva, e istituti comprensivi, 4896, che sono la sede amministrativa di altre scuole e non hanno alunni propri.

Nelle 22828 righe in più le colonne di `dfClassi` sono vuote, e quindi `CLASSI` e `ALUNNI` diventano `float`: `NaN` è un `float`.

- *A* — è il numero di righe con `how="inner"` o `how="left"`: qui coincidono, perché ogni scuola di `dfClassi` trova la sua riga nell'anagrafe;
- *C* — 119106 + 51216 è un `concat`, uno sotto l'altro, non un `merge`;
- *D* — sarebbe vero con una riga per scuola da tutte e due le parti. Qui la chiave si ripete a sinistra: è un merge **molti a uno**, e `validate="m:1"` lo dichiara e lo controlla. Con `validate="1:1"` pandas si ferma: `MergeError: Merge keys are not unique in left dataset`.

</details>

---

## 8 — In che ordine stanno le età

Nella secondaria di secondo grado:

```python
dfSecondaria = dfEta[dfEta["ORDINESCUOLA"] == "SCUOLA SECONDARIA II GRADO"]
print(dfSecondaria["FASCIAETA"].value_counts().sort_index().index.tolist())
```

Che cosa stampa?

- **A** `['< di 14 anni', '14 anni', '15 anni', '16 anni', '17 anni', '18 anni', '> di 18 anni', 'Non Classificabile']`
- **B** `['14 anni', '15 anni', '16 anni', '17 anni', '18 anni', '< di 14 anni', '> di 18 anni', 'Non Classificabile']`
- **C** le fasce dalla più numerosa alla meno numerosa
- **D** `['Non Classificabile', '< di 14 anni', '> di 18 anni', '14 anni', '15 anni', '16 anni', '17 anni', '18 anni']`

<details>
<summary>Mostra la risposta</summary>

**B**. `FASCIAETA` è testo, e `sort_index` ordina il testo **carattere per carattere**, secondo il codice di ciascun carattere: le cifre vengono prima di `<` e `>`, e questi prima delle lettere maiuscole. `< di 14 anni` finisce così dopo `18 anni`.

L'ordine giusto non si ricava dal testo: va dichiarato, con una categoria ordinata.

```python
lOrdine = ["< di 14 anni", "14 anni", "15 anni", "16 anni", "17 anni", "18 anni", "> di 18 anni", "Non Classificabile"]
dfSecondaria["FASCIAETA"] = pd.Categorical(dfSecondaria["FASCIAETA"], categories=lOrdine, ordered=True)
```

Da quel momento `sort_index`, `groupby`, `crosstab` e i confronti come `dfSecondaria["FASCIAETA"] > "16 anni"` seguono `lOrdine`.

- *A* — è l'ordine che si vuole, ma pandas non sa che `< di 14 anni` vuol dire «meno di 14»;
- *C* — è l'ordine di `value_counts()` **senza** `sort_index`;
- *D* — mette le lettere prima delle cifre: è il contrario dell'ordine dei codici dei caratteri.

</details>

---

# Parte 2 — Programmi

Ogni programma va scritto in un suo file, per esempio `a05_p1.py`, ed eseguito con `python3 a05_p1.py`. Il percorso dei file si costruisce con `pathlib`, come in `E05`:

```python
import pathlib as pl
import pandas as pd

dati = pl.Path.home() / "InfoCourse" / "03_FocusOnData" / "data"
```

Dove il programma chiede di spiegare qualcosa, la risposta va scritta come commento nel codice.

Nelle soluzioni ogni risultato è prima salvato in una variabile, con il prefisso del suo tipo, e poi stampato: quello che restituisce un metodo è un oggetto, e il prefisso obbliga a chiedersi quale.

## Programma 1 — Le classi

Con il file delle classi, `dfClassi`:

1. caricalo con `ANNOSCOLASTICO` come stringa, e stampa dimensioni, tipi delle colonne e quante scuole distinte contiene;
2. aggiungi la colonna `ALUNNI`, somma di maschi e femmine, e stampa i totali di alunne, alunni e `ALUNNI`, e la percentuale di femmine con una cifra decimale;
3. verifica che ogni coppia scuola–anno di corso compaia **una volta sola**;
4. stampa la media di alunni per classe nei due modi della domanda 4, con due decimali;
5. aggiungi la colonna `PERCLASSE`, alunni diviso classi, e stampa la riga con il valore più alto.

**Caso piccolo:** la scuola `MIEE301011`, la primaria del Convitto Nazionale Longone di Milano, ha **5** righe, **5** classi, **92** alunni di cui **47** femmine, il **51,1%**; **18,4** alunni per classe.

**Controllo:** **119106** righe e **28388** scuole; **3233521** alunne, **3434565** alunni, **6668086** in tutto, femmine al **48,5%**; nessuna coppia ripetuta; **18,77** e **20,11** alunni per classe; la classe più affollata è una terza di secondaria di secondo grado, `GRTF01150R`, con **77** alunni in una classe sola.

<details>
<summary>Mostra la soluzione</summary>

```python
dfClassi = pd.read_csv(dati / "ALUCORSOINDCLASTA20171820180831.csv.gz", dtype={"ANNOSCOLASTICO": str})
tDimensioni = dfClassi.shape
sTipi = dfClassi.dtypes
iScuole = dfClassi["CODICESCUOLA"].nunique()
print(tDimensioni)
print(sTipi)
print(iScuole)

dfClassi["ALUNNI"] = dfClassi["ALUNNIMASCHI"] + dfClassi["ALUNNIFEMMINE"]
iFemmine = dfClassi["ALUNNIFEMMINE"].sum()
iMaschi = dfClassi["ALUNNIMASCHI"].sum()
iTotale = dfClassi["ALUNNI"].sum()
fPercFemmine = round(iFemmine / iTotale * 100, 1)
print(iFemmine, iMaschi, iTotale)
print(fPercFemmine)

iCoppieRipetute = dfClassi.duplicated(subset=["CODICESCUOLA", "ANNOCORSOCLASSE"]).sum()
print(iCoppieRipetute)

fMediaDeiRapporti = round((dfClassi["ALUNNI"] / dfClassi["CLASSI"]).mean(), 2)
fRapportoDeiTotali = round(dfClassi["ALUNNI"].sum() / dfClassi["CLASSI"].sum(), 2)
print(fMediaDeiRapporti)
print(fRapportoDeiTotali)

dfClassi["PERCLASSE"] = dfClassi["ALUNNI"] / dfClassi["CLASSI"]
sPiuAffollata = dfClassi.loc[dfClassi["PERCLASSE"].idxmax()]
print(sPiuAffollata)

# caso piccolo
dfPiccolo = dfClassi[dfClassi["CODICESCUOLA"] == "MIEE301011"]
iPiccoloRighe = dfPiccolo.shape[0]
iPiccoloClassi = dfPiccolo["CLASSI"].sum()
iPiccoloAlunni = dfPiccolo["ALUNNI"].sum()
iPiccoloFemmine = dfPiccolo["ALUNNIFEMMINE"].sum()
print(iPiccoloRighe, iPiccoloClassi, iPiccoloAlunni, iPiccoloFemmine)
```

Tre punti dove si sbaglia:

- **contare le scuole**: `dfClassi.shape[0]` conta le righe, 119106, non le scuole. Una scuola compare una volta per anno di corso: servono i codici distinti, `nunique()` oppure `len(dfClassi["CODICESCUOLA"].unique())`;
- **la chiave**: `duplicated(subset=...)` guarda solo le colonne indicate. Senza `subset` controlla le righe intere, e dà 0 anche se la stessa scuola avesse due righe per lo stesso anno con numeri diversi: il controllo passerebbe senza aver controllato niente;
- **la riga del massimo**: `max()` dà il valore, 77, ma non dice di quale scuola. `idxmax()` dà l'etichetta della riga, e `loc` la prende. Una classe di 77 alunni è probabilmente un errore di chi ha compilato i dati, o un corso serale registrato come classe unica: il programma lo trova, ma spiegarlo è un'altra domanda.

</details>

---

## Programma 2 — Per ordine di scuola e anno di corso

Sempre sul file delle classi, con la colonna `ALUNNI`:

1. per ciascun ordine di scuola stampa le classi, le alunne, gli alunni e `ALUNNI`, più due colonne calcolate sui totali: alunni per classe e percentuale di femmine, con una cifra decimale;
2. ripeti per ciascuna coppia ordine di scuola–anno di corso, con `as_index=False`, e stampa la coppia con più alunni per classe;
3. costruisci con `pivot_table` la tabella degli alunni con gli anni di corso sulle righe e gli ordini di scuola sulle colonne. Perché ci sono dei `NaN`? Perché la colonna della primaria ha una riga 7?

**Caso piccolo:** le sole scuole con il codice che comincia per `MI`, la provincia di Milano: **5146** righe; primaria **7948** classi e **170541** alunni, **21,5** per classe; primo grado **4804** e **104027**, **21,7**; secondo grado **6378** e **138800**, **21,8**.

**Controllo:**

| ordine | classi | alunne | alunni | totale | per classe | % femmine |
|:---|---:|---:|---:|---:|---:|---:|
| primaria | 132256 | 1221618 | 1301092 | 2522710 | 19,1 | 48,4 |
| secondaria I grado | 78006 | 783465 | 843804 | 1627269 | 20,9 | 48,1 |
| secondaria II grado | 121381 | 1228438 | 1289669 | 2518107 | 20,7 | 48,8 |

La coppia con più alunni per classe è il **primo anno** della secondaria di secondo grado, **22,84**. Nella tabella pivot la prima primaria ha **481586** alunni e le pluriclassi **26548**.

<details>
<summary>Mostra la soluzione</summary>

```python
lColonne = ["CLASSI", "ALUNNIFEMMINE", "ALUNNIMASCHI", "ALUNNI"]

dfOrdine = dfClassi.groupby("ORDINESCUOLA")[lColonne].sum()
dfOrdine["PERCLASSE"] = (dfOrdine["ALUNNI"] / dfOrdine["CLASSI"]).round(1)
dfOrdine["FEMMINE"] = (dfOrdine["ALUNNIFEMMINE"] / dfOrdine["ALUNNI"] * 100).round(1)
print(dfOrdine)

dfAnno = dfClassi.groupby(["ORDINESCUOLA", "ANNOCORSOCLASSE"], as_index=False)[["CLASSI", "ALUNNI"]].sum()
dfAnno["PERCLASSE"] = (dfAnno["ALUNNI"] / dfAnno["CLASSI"]).round(2)
sAnnoPiuAffollato = dfAnno.loc[dfAnno["PERCLASSE"].idxmax()]
print(dfAnno)
print(sAnnoPiuAffollato)

dfPivot = dfClassi.pivot_table(values="ALUNNI", index="ANNOCORSOCLASSE", columns="ORDINESCUOLA", aggfunc="sum")
print(dfPivot)
# NaN: la secondaria di primo grado non ha un quarto anno, la primaria non ha un sesto.
# Il 7 della primaria sono le pluriclassi: non e' un anno di corso, e' un tipo di classe.

# caso piccolo
dfMilano = dfClassi[dfClassi["CODICESCUOLA"].str.startswith("MI")]
iMilanoRighe = dfMilano.shape[0]
dfMilanoOrdine = dfMilano.groupby("ORDINESCUOLA")[["CLASSI", "ALUNNI"]].sum()
dfMilanoOrdine["PERCLASSE"] = (dfMilanoOrdine["ALUNNI"] / dfMilanoOrdine["CLASSI"]).round(1)
print(iMilanoRighe)
print(dfMilanoOrdine)
```

Tre punti dove si sbaglia:

- **le percentuali si calcolano sui totali**, dopo il `groupby`. La media per gruppo di una colonna `PERCLASSE` calcolata riga per riga dà 18,1 per la primaria invece di 19,1: è la domanda 4, ripetuta dentro ogni gruppo;
- **`count()` al posto di `sum()`**: le classi della primaria verrebbero 69182 — la domanda 5;
- **`pivot_table` senza `aggfunc`** fa la **media**, non la somma: la prima primaria varrebbe 35,6, la media di alunni per riga. Nessun errore, un numero piccolo e plausibile.

</details>

---

## Programma 3 — La cittadinanza

Con il file della cittadinanza, `dfCittadinanza`:

1. caricalo con `ANNOSCOLASTICO` come stringa, e verifica riga per riga che italiani più non italiani diano `ALUNNI`, e che UE più non UE diano i non italiani: stampa quante righe sbagliano;
2. stampa la percentuale di alunni non italiani sul totale, e poi per ordine di scuola, con una cifra decimale;
3. costruisci `dfScuole`, una riga per scuola con il totale degli alunni e dei non italiani, e aggiungi la colonna `QUOTA`, la percentuale di non italiani. Stampa la mediana di `QUOTA` e quante scuole superano il 50%;
4. con `pd.cut` dividi le scuole in quattro classi di `QUOTA`, fino al 10%, dal 10 al 30, dal 30 al 50, oltre il 50, e stampa **le proporzioni** di scuole in ciascuna classe. Controlla che nessuna scuola resti fuori.

**Caso piccolo:** la scuola `MIEE301011` ha 5 righe, **92** alunni, **3** non italiani, il **3,3%**.

**Controllo:** **0** righe sbagliate in tutti e due i controlli; **648737** non italiani su **6668086**, il **9,7%**; per ordine di scuola **11,7%** primaria, **10,3%** secondaria di primo grado, **7,4%** di secondo grado; **28388** scuole, mediana **7,02%**, **270** sopra il 50%; proporzioni **0,621**, **0,326**, **0,044**, **0,010**.

<details>
<summary>Mostra la soluzione</summary>

```python
dfCittadinanza = pd.read_csv(dati / "ALUITASTRACITSTA20171820180831.csv.gz", dtype={"ANNOSCOLASTICO": str})
# il nome della colonna in una variabile: più comodo da scrivere, e senza errori di battitura
NONITA = "ALUNNICITTADINANZANONITALIANA"

mTotale = dfCittadinanza["ALUNNICITTADINANZAITALIANA"] + dfCittadinanza[NONITA] != dfCittadinanza["ALUNNI"]
# NONITA è una stringa: concatenata dà i nomi delle due colonne che cominciano allo stesso modo
mUE = dfCittadinanza[NONITA + "PAESIUE"] + dfCittadinanza[NONITA + "PAESINONUE"] != dfCittadinanza[NONITA]
iSbagliateTotale = mTotale.sum()
iSbagliateUE = mUE.sum()
print(iSbagliateTotale)
print(iSbagliateUE)

iNonItaliani = dfCittadinanza[NONITA].sum()
iAlunni = dfCittadinanza["ALUNNI"].sum()
fPercNonItaliani = round(iNonItaliani / iAlunni * 100, 1)
print(iNonItaliani, iAlunni)
print(fPercNonItaliani)

dfCittOrdine = dfCittadinanza.groupby("ORDINESCUOLA")[["ALUNNI", NONITA]].sum()
sPercOrdine = (dfCittOrdine[NONITA] / dfCittOrdine["ALUNNI"] * 100).round(1)
print(sPercOrdine)

dfScuole = dfCittadinanza.groupby("CODICESCUOLA")[["ALUNNI", NONITA]].sum()
dfScuole["QUOTA"] = dfScuole[NONITA] / dfScuole["ALUNNI"] * 100
iScuole = dfScuole.shape[0]
fMediana = round(dfScuole["QUOTA"].median(), 2)
iSopra50 = (dfScuole["QUOTA"] > 50).sum()
print(iScuole, fMediana, iSopra50)

dfScuole["CLASSE"] = pd.cut(dfScuole["QUOTA"], bins=[0, 10, 30, 50, 100], include_lowest=True)
iFuori = dfScuole["CLASSE"].isnull().sum()
sProporzioni = dfScuole["CLASSE"].value_counts(normalize=True, sort=False).round(3)
print(iFuori)
print(sProporzioni)

# caso piccolo
sPiccolo = dfScuole.loc["MIEE301011"]
print(sPiccolo)
```

Tre punti dove si sbaglia:

- **il controllo riga per riga** si fa con un confronto fra colonne, che dà una colonna di `True` e `False`, e la sua somma conta le righe sbagliate. Confrontare le somme delle colonne dice solo che gli errori, se ci sono, si compensano;
- **il primo bordo**: `pd.cut` costruisce intervalli aperti a sinistra, `(0, 10]`, e lo **0 resta fuori**. Senza `include_lowest=True` le **2393** scuole senza alunni non italiani diventano `NaN`, e le proporzioni sono calcolate sulle altre: la prima classe scende da 0,621 a 0,586 senza nessun errore. Per questo il programma chiede di contare chi resta fuori;
- **`groupby` sulla scuola**: il file ha una riga per scuola e anno di corso, e la quota di una scuola si calcola sui suoi totali, non come media delle quote dei suoi anni — è ancora la domanda 4.

</details>

---

## Programma 4 — L'anagrafe e il merge

Con l'anagrafe delle scuole, `dfAnagrafe`:

1. caricala con `ANNOSCOLASTICO` e `CAPSCUOLA` come stringhe e `Non Disponibile` come mancante. Verifica che `CODICESCUOLA` non si ripeta, e stampa quante regioni ci sono e quali aree geografiche. Le regioni d'Italia sono venti: quali mancano? Cerca il motivo nelle sigle di provincia all'inizio dei codici delle scuole: sono assenti anche in `dfClassi`?
2. stampa quante scuole hanno `GALILEI` nel nome;
3. molti siti web cominciano con `http//`, senza i due punti: contali, correggili nella colonna e ricontali;
4. fai il merge di `dfClassi`, con la colonna `ALUNNI`, con le colonne `CODICESCUOLA`, `AREAGEOGRAFICA`, `REGIONE` e `DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA` dell'anagrafe, con `how="outer"`, `validate="m:1"` e `indicator=True`. Stampa quante righe ci sono per ciascun valore di `_merge`, e i tre tipi di scuola più frequenti fra quelle che stanno solo nell'anagrafe;
5. tenendo le sole righe presenti da tutte e due le parti, stampa gli alunni per area geografica, dalla più popolosa;
6. fai il merge di `dfCittadinanza` con regione e codice dell'anagrafe, e stampa la percentuale di non italiani per regione, dalla più alta, con una cifra decimale.

**Caso piccolo:** la scuola `MIEE301011` è in `LOMBARDIA`, area `NORD OVEST`, CAP `20123`; dopo il merge del punto 4 ha **5** righe, tutte `both`.

**Controllo:** **51216** scuole, nessun codice ripetuto; **18** regioni, **5** aree; **297** scuole `GALILEI`; **3774** siti con `http//`, **0** dopo la correzione; **119106** righe `both`, **22828** `right_only`, **0** `left_only`; fra le sole anagrafe **13673** scuole dell'infanzia, **4896** istituti comprensivi, **1424** istituti superiori; per area **SUD** 1738276, **NORD OVEST** 1664342, **CENTRO** 1312015, **NORD EST** 1164499, **ISOLE** 788954; non italiani dal **16,1%** dell'Emilia-Romagna al **2,6%** della Campania, con la Lombardia seconda al **15,8%**.

<details>
<summary>Mostra la soluzione</summary>

```python
dfAnagrafe = pd.read_csv(dati / "SCUANAGRAFESTAT20171820170901.csv.gz", dtype={"ANNOSCOLASTICO": str, "CAPSCUOLA": str}, na_values=["Non Disponibile"])
iScuoleAnagrafe = dfAnagrafe.shape[0]
iCodiciRipetuti = dfAnagrafe["CODICESCUOLA"].duplicated().sum()
iRegioni = dfAnagrafe["REGIONE"].nunique()
lAree = list(dfAnagrafe["AREAGEOGRAFICA"].unique())
lRegioni = list(dfAnagrafe["REGIONE"].unique())
iRigheAOTNBZ = dfClassi["CODICESCUOLA"].str[:2].isin(["AO", "TN", "BZ"]).sum()
print(iScuoleAnagrafe, iCodiciRipetuti)
print(iRegioni, lAree)
print(lRegioni)
print(iRigheAOTNBZ)
# Mancano Valle d'Aosta e Trentino-Alto Adige: non ci sono nemmeno nelle classi.
# Le loro scuole dipendono dalla Regione e dalle Province autonome, non dal Ministero,
# e questi dati sono solo quelli delle scuole statali gestite dal Ministero.

iGalilei = dfAnagrafe["DENOMINAZIONESCUOLA"].str.contains("GALILEI", na=False).sum()
print(iGalilei)

mSenzaDuePunti = dfAnagrafe["SITOWEBSCUOLA"].str.startswith("http//", na=False)
iPrima = mSenzaDuePunti.sum()
dfAnagrafe["SITOWEBSCUOLA"] = dfAnagrafe["SITOWEBSCUOLA"].str.replace("http//", "http://")
iDopo = dfAnagrafe["SITOWEBSCUOLA"].str.startswith("http//", na=False).sum()
print(iPrima, iDopo)

TIPO = "DESCRIZIONETIPOLOGIAGRADOISTRUZIONESCUOLA"
dfGeo = dfAnagrafe[["CODICESCUOLA", "AREAGEOGRAFICA", "REGIONE", TIPO]]
dfTutto = pd.merge(dfClassi, dfGeo, on="CODICESCUOLA", how="outer", validate="m:1", indicator=True)
sMerge = dfTutto["_merge"].value_counts()
sTipiSoloAnagrafe = dfTutto.loc[dfTutto["_merge"] == "right_only", TIPO].value_counts().head(3)
print(sMerge)
print(sTipiSoloAnagrafe)

dfEntrambi = dfTutto[dfTutto["_merge"] == "both"]
sAlunniArea = dfEntrambi.groupby("AREAGEOGRAFICA")["ALUNNI"].sum().sort_values(ascending=False)
print(sAlunniArea)

dfCittGeo = pd.merge(dfCittadinanza, dfGeo[["CODICESCUOLA", "REGIONE"]], on="CODICESCUOLA", how="left", validate="m:1")
dfRegioni = dfCittGeo.groupby("REGIONE")[["ALUNNI", NONITA]].sum()
dfRegioni["QUOTA"] = (dfRegioni[NONITA] / dfRegioni["ALUNNI"] * 100).round(1)
dfRegioniOrdinate = dfRegioni.sort_values("QUOTA", ascending=False)
print(dfRegioniOrdinate)

# caso piccolo
dfPiccoloAnagrafe = dfAnagrafe.loc[dfAnagrafe["CODICESCUOLA"] == "MIEE301011", ["REGIONE", "AREAGEOGRAFICA", "CAPSCUOLA"]]
sPiccoloMerge = dfTutto.loc[dfTutto["CODICESCUOLA"] == "MIEE301011", "_merge"].value_counts()
print(dfPiccoloAnagrafe)
print(sPiccoloMerge)
```

Quattro punti dove si sbaglia:

- **il CAP**: è la domanda 2. Senza `dtype` per `CAPSCUOLA` il caso piccolo stampa `20123.0`, e i CAP che cominciano con 0, quelli del Lazio, dell'Umbria e della Sardegna, perdono la prima cifra;
- **`na=False`**: è la domanda 3. Il conteggio funziona anche senza, il filtro no;
- **la correzione deve essere riassegnata**: `str.replace` restituisce una colonna nuova, e senza `dfAnagrafe["SITOWEBSCUOLA"] = ...` la colonna del DataFrame resta com'era e il secondo conteggio dà ancora 3774;
- **il merge della cittadinanza**: con `how="left"` e `validate="m:1"` le righe restano 122477, quante ne ha `dfCittadinanza`. Se `dfGeo` avesse un codice ripetuto, il merge **moltiplicherebbe** le righe di quella scuola, e gli alunni sarebbero contati due volte senza nessun errore: `validate` serve a fermarlo.

</details>

---

## Programma 5 — L'età nella secondaria di secondo grado

Con il file dell'età, `dfEta`, e le sole righe della secondaria di secondo grado, `dfSecondaria`:

1. caricalo con `ANNOSCOLASTICO` come stringa, e stampa quante righe e quanti alunni ha `dfSecondaria`;
2. trasforma `FASCIAETA` in una categoria ordinata, come nella domanda 8, e stampa gli alunni per fascia d'età, nell'ordine delle età;
3. con `pd.crosstab` costruisci la tabella degli alunni con gli anni di corso sulle righe e le fasce d'età sulle colonne, e poi la stessa tabella **in proporzione di riga**, con tre decimali;
4. con `map` e un dizionario aggiungi la colonna `ETA`, l'età come numero: 13 per `< di 14 anni`, 19 per `> di 18 anni`, `NaN` per `Non Classificabile`;
5. l'età regolare del primo anno è 14, del secondo 15, e così via. Togli il sesto anno, aggiungi la colonna `RITARDO`, vera quando `ETA` supera l'età regolare, e stampa per ciascun anno di corso la percentuale di alunni in ritardo, con una cifra decimale. Perché il sesto anno va tolto?

**Controllo:** **102225** righe e **2518107** alunni; per fascia **43634**, **465096**, **481969**, **472076**, **461657**, **404227**, **189447** e **1** non classificabile; in proporzione di riga il primo anno ha il **73,2%** di quattordicenni e il **7,5%** sotto i 14; in ritardo il **19,2%** al primo anno, **19,7%** al secondo, **23,8%** al terzo, **23,3%** al quarto, **24,0%** al quinto.

<details>
<summary>Mostra la soluzione</summary>

```python
dfEta = pd.read_csv(dati / "ALUCORSOETASTA20171820180831.csv.gz", dtype={"ANNOSCOLASTICO": str})
dfSecondaria = dfEta[dfEta["ORDINESCUOLA"] == "SCUOLA SECONDARIA II GRADO"].copy()
iRighe = dfSecondaria.shape[0]
iAlunniSecondaria = dfSecondaria["ALUNNI"].sum()
print(iRighe, iAlunniSecondaria)

lOrdine = ["< di 14 anni", "14 anni", "15 anni", "16 anni", "17 anni", "18 anni", "> di 18 anni", "Non Classificabile"]
dfSecondaria["FASCIAETA"] = pd.Categorical(dfSecondaria["FASCIAETA"], categories=lOrdine, ordered=True)
sAlunniFascia = dfSecondaria.groupby("FASCIAETA", observed=False)["ALUNNI"].sum()
print(sAlunniFascia)

dfAnnoFascia = pd.crosstab(dfSecondaria["ANNOCORSO"], dfSecondaria["FASCIAETA"], values=dfSecondaria["ALUNNI"], aggfunc="sum")
dfAnnoFasciaRiga = pd.crosstab(dfSecondaria["ANNOCORSO"], dfSecondaria["FASCIAETA"], values=dfSecondaria["ALUNNI"], aggfunc="sum", normalize="index").round(3)
print(dfAnnoFascia)
print(dfAnnoFasciaRiga)

dEta = {"< di 14 anni": 13, "14 anni": 14, "15 anni": 15, "16 anni": 16, "17 anni": 17, "18 anni": 18, "> di 18 anni": 19}
dfSecondaria["ETA"] = dfSecondaria["FASCIAETA"].astype(str).map(dEta)

# Il sesto anno: l'eta' regolare sarebbe 19, e "> di 18 anni" non dice se lo studente ha 19 anni o di piu'.
dfCinque = dfSecondaria[dfSecondaria["ANNOCORSO"] <= 5].copy()
dfCinque["RITARDO"] = dfCinque["ETA"] > 13 + dfCinque["ANNOCORSO"]
sRitardo = dfCinque[dfCinque["RITARDO"]].groupby("ANNOCORSO")["ALUNNI"].sum()
sTutti = dfCinque.groupby("ANNOCORSO")["ALUNNI"].sum()
sPercRitardo = (sRitardo / sTutti * 100).round(1)
print(sPercRitardo)
```

Quattro punti dove si sbaglia:

- **`.copy()`** dopo il filtro: senza, l'assegnazione della colonna categoria dà `SettingWithCopyWarning`, perché pandas non sa se `dfSecondaria` è una tabella nuova o una vista su `dfEta`;
- **una categoria scritta diversamente dal file** diventa `NaN` senza errori: `"< di 14anni"` nell'elenco, e i 43634 alunni più giovani spariscono dalla tabella. Il controllo è la somma per fascia, che deve tornare 2518107;
- **la proporzione di riga** è `normalize="index"`: ogni anno di corso somma a 1, e si legge «degli alunni del primo anno, il 73,2% ha 14 anni». Con `normalize="columns"` ogni fascia somma a 1, e la stessa cella direbbe «dei quattordicenni, il 91,2% è al primo anno»: un'altra domanda;
- **il mancante nel confronto**: l'alunno non classificabile ha `ETA` uguale a `NaN`, e `NaN > 14` è `False`. Finisce fra quelli **non** in ritardo senza che nessuno l'abbia deciso. Qui è uno su due milioni e mezzo; in un altro file potrebbe essere un quinto delle righe.

</details>

---

## Programma 6 — Un file che non conosci

Il file `Elenco-comuni-italiani.csv`, nella stessa cartella degli altri, è l'elenco dei comuni italiani pubblicato dall'ISTAT, aggiornato a febbraio 2026. Uno dei campi è il **codice catastale** del comune, lo stesso di `CODICECOMUNESCUOLA` nell'anagrafe delle scuole.

**Del file non ti diciamo nient'altro**: separatore, colonne, tipi e valori li scopri tu, guardandolo, come faresti con un file scaricato da un sito. C'è una sola regola: **ogni valore del DataFrame deve essere quello scritto nel file**.

1. Carica il file in `dfComuni`, stampa dimensioni e tipi, e confronta le prime righe con quello che vedi con `head` dal terminale;
2. stampa quanti comuni ha ciascuna regione, quante sigle automobilistiche distinte ci sono e quanti comuni ha la provincia di Napoli;
3. carica l'anagrafe delle scuole come nel programma 4, e fai il merge con `dfComuni` sul codice catastale, con `how="outer"`, `validate="m:1"` e `indicator=True`. Stampa quante scuole non trovano il loro comune, in quanti comuni distinti stanno, e i tre comuni con più scuole senza corrispondenza. Perché succede? Cerca uno dei tre nomi;
4. stampa quanti comuni non hanno nessuna scuola statale e, per le tre regioni dove sono di più in proporzione, la percentuale sui comuni della regione, con una cifra decimale. Perché due regioni sono al 100%?

**Controllo:** **7894** comuni e **27** colonne; l'unica colonna con valori mancanti è `Denominazione altra lingua`, **7770**; il primo comune, `Agliè`, ha codice **`001001`**; **20** regioni, dalla Lombardia con **1501** comuni alla Valle d'Aosta con **74**; **110** sigle automobilistiche, e **92** comuni nella provincia di Napoli; **335** scuole senza comune, in **83** comuni, i primi tre `CORIGLIANO CALABRO` con **57**, `ROSSANO` con **50** e `SASSOCORVARO` con **11**; **1227** comuni senza scuole statali, il **100%** in Valle d'Aosta e in Trentino-Alto Adige, poi il Piemonte con il **29,7%**.

<details>
<summary>Mostra la soluzione</summary>

Il caricamento si costruisce a tentativi, guardando ogni volta che cosa è uscito:

```python
FCOMUNI = dati / "Elenco-comuni-italiani.csv"

# 1. Senza parametri: nessun errore, ma una colonna sola, perche' il separatore e' ";".
# dfComuni = pd.read_csv(FCOMUNI)                       # (7894, 1)

# 2. Con il separatore: 27 colonne, ma i codici hanno perso gli zeri (001001 -> 1001),
#    Napoli ha la sigla "NA" e un comune piemontese si chiama "None":
#    pandas li legge tutti e due come mancanti, 92 sigle e un nome.
# dfComuni = pd.read_csv(FCOMUNI, sep=";")
# print(dfComuni.isnull().sum())

# 3. Tutto come testo, e mancante solo il campo vuoto.
dfComuni = pd.read_csv(FCOMUNI, sep=";", dtype=str, keep_default_na=False, na_values=[""])
tDimensioni = dfComuni.shape
sTipi = dfComuni.dtypes
sMancanti = dfComuni.isnull().sum()
dfPrime = dfComuni.head(3)
print(tDimensioni)
print(sTipi)
print(sMancanti)
print(dfPrime)

REGIONE = "Denominazione Regione"
SIGLA = "Sigla automobilistica"
sComuniRegione = dfComuni[REGIONE].value_counts()
iSigle = dfComuni[SIGLA].nunique()
iComuniNapoli = (dfComuni[SIGLA] == "NA").sum()
print(sComuniRegione)
print(iSigle, iComuniNapoli)

dfAnagrafe = pd.read_csv(dati / "SCUANAGRAFESTAT20171820170901.csv.gz", dtype={"ANNOSCOLASTICO": str, "CAPSCUOLA": str}, na_values=["Non Disponibile"])
dfUnione = pd.merge(dfAnagrafe[["CODICESCUOLA", "CODICECOMUNESCUOLA", "DESCRIZIONECOMUNE"]], dfComuni[["Codice Catastale del Comune", "Denominazione in italiano", REGIONE]], left_on="CODICECOMUNESCUOLA", right_on="Codice Catastale del Comune", how="outer", validate="m:1", indicator=True)
sMerge = dfUnione["_merge"].value_counts()
print(sMerge)

dfSenzaComune = dfUnione[dfUnione["_merge"] == "left_only"]
iScuoleSenzaComune = dfSenzaComune.shape[0]
iComuniDistinti = dfSenzaComune["DESCRIZIONECOMUNE"].nunique()
sPrimiTre = dfSenzaComune["DESCRIZIONECOMUNE"].value_counts().head(3)
print(iScuoleSenzaComune, iComuniDistinti)
print(sPrimiTre)
# Corigliano Calabro e Rossano dal 2018 sono un comune solo, Corigliano-Rossano, con un codice nuovo:
# l'anagrafe e' del 2017, l'elenco dei comuni del 2026, e in mezzo ci sono le fusioni.

dfSenzaScuole = dfUnione[dfUnione["_merge"] == "right_only"]
iComuniSenzaScuole = dfSenzaScuole.shape[0]
sQuota = dfSenzaScuole[REGIONE].value_counts() / dfComuni[REGIONE].value_counts() * 100
sQuotaPrime = sQuota.round(1).sort_values(ascending=False).head(3)
print(iComuniSenzaScuole)
print(sQuotaPrime)
# Valle d'Aosta e Trentino-Alto Adige non sono nell'anagrafe: le loro scuole non dipendono dal Ministero (programma 4).
```

Cinque punti dove si sbaglia:

- **il separatore**: senza `sep=";"` pandas non dà errore, legge **una colonna sola** con dentro le righe intere. Lo dicono `shape` e `head`, non un messaggio: per questo il primo passo è guardare;
- **i codici**: `Codice Comune formato alfanumerico` è `001001` nel file e `1001` nel DataFrame, e così il codice della regione e della provincia. Il nome della colonna dice già che è un codice; ma qui anche le altre colonne numeriche sono codici, e leggere **tutto** come testo è la scelta più semplice. Chi vuole fare conti convertirà una colonna alla volta, sapendo che cosa converte;
- **`NA` e `None`**: sono due valori veri del file, la sigla di Napoli e il nome di un comune in provincia di Torino, ma pandas di default li considera mancanti, come `NULL`, `nan` e altri. Il risultato è una sigla che manca a 92 comuni e un comune senza nome, che ha anche **6 scuole**. Nessun errore: si vedono solo contando i mancanti. `keep_default_na=False` spegne l'elenco di pandas, e `na_values=[""]` lascia mancante solo il campo vuoto;
- **le chiavi hanno nomi diversi** nei due file: `on=` non basta, servono `left_on=` e `right_on=`. E non si fa il merge sul nome della regione: l'anagrafe scrive `FRIULI-VENEZIA G.`, l'ISTAT `Friuli-Venezia Giulia`, e lo stesso nome scritto in due modi non è la stessa chiave;
- **le proporzioni per regione**: la divisione fra due `value_counts()` allinea le regioni per **etichetta**, non per posizione; se l'ordine delle due Series è diverso, il risultato è comunque giusto. Dividere le liste dei valori, invece, appaierebbe regioni diverse.

</details>

---

## Che cosa portare in aula

Segna i numeri che hai sbagliato, e i programmi che non danno il controllo. Se sono raggruppati, dicono qualcosa:

| se hai sbagliato | rivedi |
|:---|:---|
| 1, 2, programma 1 | leggere un file con i tipi giusti: codici come stringhe, `dtype=`, `na_values=` — `L10_a` *Caricare* e *Verificare* |
| 3, programma 4 | le stringhe e i mancanti: `str.contains`, `na=False`, `str.replace` riassegnato — `L10_c` *Mancanti* e *Trasformare* |
| 4, 5, programma 2 | le statistiche e i gruppi: media dei rapporti o rapporto delle somme, `count` o `sum` — `L10_c` *Statistiche* e *Raggruppare* |
| 6 | che cosa conta una riga del file, prima di contare — la descrizione delle colonne, sempre |
| 7, programma 4 | il merge: `how=`, `validate=`, `indicator=` — `L10_d` *Fondere* e *Cardinalità* |
| 8, programmi 3 e 5 | categorie, classi e tabelle: `pd.Categorical`, il primo bordo di `pd.cut`, `crosstab` con `normalize=` — `L10_e` |
| programma 6 | caricare un file da soli: guardarlo prima, `sep=`, `dtype=`, `keep_default_na=`, e controllare i mancanti dopo — `L10_a` *Guardare*, *Caricare* e *Verificare*; `E05` |
