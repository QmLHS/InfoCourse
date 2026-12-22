# Challenge — Quanti saremo, in figura

**Lezione coperta:** `L11` — matplotlib

Si svolge in aula al termine di `A06`. **Senza soluzioni** e **senza consegna**: per parlarne, il ricevimento.

---

## I dati

Sono le **previsioni probabilistiche della popolazione residente in Italia** fatte dall'ISTAT con base 1° gennaio 2017, anno per anno dal 2017 al 2065: le stesse delle challenge di `L09` e di `L10`. In `L09` le hai lette riga per riga, in `L10` con pandas; **qui le guardi**.

I due file sono nella cartella della traccia, `L11_challenge/`, e sono quelli che producono le challenge di `L10`:

- **`piramidi.csv`** è il file della challenge 10 di `L10`: una riga per anno, sesso e classe d'età di cinque anni, con la popolazione dello scenario mediano.

  ```
  anno,sesso,classe,popolazione
  2017,femmine,0-4,1215815
  2017,femmine,5-9,1371096
  2017,femmine,10-14,1385602
  ```

- **`totali.csv`** contiene le righe «Totale» della challenge 2 di `L10`: una riga per anno e sesso, con la popolazione nei sette percentili degli scenari simulati.

  ```
  anno,sesso,p05,p10,p25,p50,p75,p90,p95
  2017,maschi,29445741,29445741,29445741,29445741,29445741,29445741,29445741
  ```

Separatore `,`, codifica UTF-8. **Se hai fatto la challenge di `L10`**, puoi mettere i tuoi file al posto di questi: devono dare gli stessi grafici. **Se non l'hai fatta** non importa: questa non la richiede.

---

## Cosa ti serve

| | |
|:---|:---|
| **la macchina** | la VM del corso (`guida_VM.md`), o il tuo computer se preferisci |
| **l'editor** | Visual Studio Code, `guida_VSCode.md` |
| **il repository** | `~/InfoCourse`, aggiornato con `git pull` (`guida_GitHub.md`) |
| **la traccia** | `03_FocusOnData/L11_challenge/ch_piramidi.py`, un file solo per tutte e dieci |
| **i dati** | `piramidi.csv` e `totali.csv`, nella stessa cartella della traccia |

---

## Come si lavora

**Copia la cartella della traccia fuori dal repository**, per esempio:

```bash
cp -r ~/InfoCourse/03_FocusOnData/L11_challenge ~/challenge_L11
```

Se lavori dentro `~/InfoCourse`, al prossimo `git pull` le tue modifiche vanno in conflitto con la traccia.

**La traccia ha due parti**, come quella di `L10`.

- **La parte prima, le challenge da 1 a 6, ha la forma del tema d'esame FOD.** Ogni quesito ha il suo testo e il suo `print("--- N ---")`, e il codice va scritto sotto. Il testo fissa i nomi dei DataFrame da costruire, e i quesiti successivi li usano.
- **La parte seconda, le challenge da 7 a 10, è libera**: ci sono solo gli enunciati.

**Ogni grafico si salva in un pdf**, `ch_<numero>.pdf`, nella cartella dello script. **Aprilo e guardalo.** Matplotlib non segnala quasi mai un errore di significato: una piramide con le classi in disordine, una scala di colore che nasconde lo zero, due pannelli con scale diverse escono senza un avviso. Il controllo è guardare la figura con la domanda in mente.

**Le domande di ragionamento**, una o due per challenge, stanno tutte in fondo al file: rispondi nei commenti. All'esame non ci sono; qui sono la parte che conta di più.

Alla fine `python3 ch_piramidi.py`, da un terminale appena aperto, non deve dare errori.

**Le challenge si concatenano**: la 1 costruisce la piramide che la 2 rende leggibile e la 3 confronta con il 2065; la 5 calcola gli indici che usa la 9; la 7 riusa le scelte della 2. La 10 mette insieme quello che hai fatto.

**Salva ogni risultato in una variabile, poi stampalo**, come in `L10`.

---

## Le dieci

| # | Parte | Difficoltà | Argomento |
|:-:|:---|:-:|:---|
| 1 | prima — La piramide del 2017 | • | barre orizzontali in due direzioni, e l'ordine delle classi riletto da un CSV |
| 2 | prima — Una piramide che si legge | • | tacche, etichette, colori, legenda |
| 3 | prima — Il 2017 e il 2065 | •• | due pannelli con le stesse scale |
| 4 | prima — La popolazione, con la sua incertezza | •• | una linea e due bande |
| 5 | prima — Giovani e anziani | •• | indici di vecchiaia e di dipendenza, e una linea di riferimento |
| 6 | prima — La heatmap delle classi | ••• | una scala di colore divergente, e dove metterne il centro |
| 7 | seconda — Quattro piramidi | ••• | una griglia di pannelli, le scelte in un posto solo |
| 8 | seconda — Maschi e femmine | ••• | il rapporto di mascolinità, classe per classe |
| 9 | seconda — Quattro colonne in un grafico | ••• | posizione, dimensione e colore nello stesso grafico a dispersione |
| 10 | seconda — Una figura per un report | ••• | tre pannelli coerenti per chi non sa niente di queste previsioni |

La difficoltà sale **in fretta**. La 1 è un grafico solo, ma ha già la trappola del file; dalla 6 in poi non basta eseguire, bisogna scegliere: una scala, una griglia, un'estetica per ogni colonna. La 10 non ha una soluzione: ha un lettore.

---

## Riferimenti

I deck di `L11`: `L11_a` per scegliere il grafico, le estetiche e le scale di colore, `L11_b` per matplotlib, dalla struttura della figura al salvataggio. La dispensa `L11_matplotlib.md`. Le challenge di `L10` per i dati.
