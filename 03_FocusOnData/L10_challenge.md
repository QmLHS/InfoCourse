# Challenge — Quanti saremo, con pandas

**Lezione coperta:** `L10` — pandas

Si svolge in aula al termine di `A05`. **Senza soluzioni** e **senza consegna**: per parlarne, la lezione dopo o il ricevimento.

---

## I dati

Il file è lo stesso della challenge di `L09`: `02_ProgrammareInPython/data/previsioniISTAT2017.csv`, le **previsioni probabilistiche della popolazione residente in Italia**, per sesso ed età, fatte dall'ISTAT con base 1° gennaio 2017, anno per anno dal 2017 al 2065. Comincia così:

```
"Previsioni probabilistiche della popolazione residente per sesso, età e regione - base 1.1.2017 - Anni 2017/2065"
"Anno: 2017 - Ripartizione: Italia"
"Maschi"
"Età";"Limite inferiore intervallo di confidenza al 90% (5° percentile)";...
0;240100;240100;240100;240100;240100;240100;240100;
1;249511;249511;249511;249511;249511;249511;249511;
```

Separatore `;`, codifica UTF-8. **Non è una tabella**, è un file a blocchi: per ogni anno ci sono tre blocchi, maschi, femmine e totale, e ogni blocco ha la sua intestazione, una riga per età da 0 a «110 e oltre», e una riga «Totale». Ogni riga ha sette valori, i percentili degli scenari simulati dall'ISTAT: il 5°, il 10°, il 25°, la **mediana**, il 75°, il 90° e il 95°.

In `L09` lo hai letto riga per riga, riconoscendo ogni riga dal suo inizio. **Qui lo leggi con pandas**, e le domande sono in parte le stesse: i numeri li conosci già, e quello che cambia è lo strumento. Se non hai fatto la challenge di `L09` non importa: questa non la richiede.

`read_csv` non legge il file da solo, ma lo legge **un blocco alla volta**, se gli dici da dove partire e quante righe prendere.

---

## Cosa ti serve

| | |
|:---|:---|
| **la macchina** | la VM del corso (`guida_VM.md`), o il tuo computer se preferisci |
| **l'editor** | Visual Studio Code, `guida_VSCode.md` |
| **il repository** | `~/InfoCourse`, aggiornato con `git pull` (`guida_GitHub.md`) |
| **la traccia** | `03_FocusOnData/L10_challenge/ch_previsioni.py`, un file solo per tutte e dieci |
| **i dati** | `02_ProgrammareInPython/data/previsioniISTAT2017.csv`: la traccia lo trova da sola, con `pathlib` |

---

## Come si lavora

**Copia la cartella della traccia fuori dal repository**, per esempio:

```bash
cp -r ~/InfoCourse/03_FocusOnData/L10_challenge ~/challenge_L10
```

Se lavori dentro `~/InfoCourse`, al prossimo `git pull` le tue modifiche vanno in conflitto con la traccia.

**La traccia ha due parti.**

- **La parte prima, le challenge da 1 a 6, ha la forma del tema d'esame FOD.** Ogni quesito ha il suo testo e il suo `print("--- N ---")`, e il codice va scritto sotto. Il testo fissa i nomi dei DataFrame da costruire, `dfPrevisioni`, `dfTotali` e così via, e i quesiti successivi li usano: è uno script solo, che si legge dall'alto in basso. È il modo in cui è fatto il compito d'esame, e conviene abituarcisi adesso.
- **La parte seconda, le challenge da 7 a 10, è libera**: ci sono solo gli enunciati.

**Le domande di ragionamento**, una o due per challenge, stanno tutte in fondo al file: rispondi nei commenti. All'esame non ci sono; qui sono la parte che conta di più.

Alla fine `python3 ch_previsioni.py`, da un terminale appena aperto, non deve dare errori.

**Le challenge si concatenano**: la 2 costruisce `dfPrevisioni` e `dfTotali`, e tutte le altre partono da lì. La 3 costruisce la tabella dei sessi che la 7 riusa, la 5 le righe del totale che usano la 6, la 8 e la 9.

**Salva ogni risultato in una variabile, poi stampala.** Il risultato di un metodo è un oggetto, un numero, una Series o un DataFrame, e dargli un nome con il prefisso del tipo obbliga a chiedersi quale.

**Ogni caricamento si controlla con un conto**, fatto per un'altra strada: `wc -l`, `grep -c`, o una somma che deve tornare. Pandas legge molte cose sbagliate senza dare errori: quando un conto non torna, è lì che c'è qualcosa da capire.

---

## Le dieci

| # | Parte | Difficoltà | Argomento |
|:-:|:---|:-:|:---|
| 1 | prima — Un blocco solo | • | `skiprows` e `nrows`, e che cosa fa `read_csv` di un `;` in fondo alla riga |
| 2 | prima — Tutto il file | •• | 147 blocchi in un DataFrame solo, e la riga «Totale» da un'altra parte |
| 3 | prima — I conti tornano? | •• | le somme per età contro la riga «Totale», maschi più femmine contro il totale |
| 4 | prima — La popolazione | •• | dal 2017 al 2065, con il suo intervallo |
| 5 | prima — Giovani, attivi, anziani | ••• | classi d'età, indice di vecchiaia e di dipendenza |
| 6 | prima — Il 2017 e il 2065 | ••• | un merge fra due anni, età per età |
| 7 | seconda — Maschi e femmine | ••• | il rapporto di mascolinità, e quando le femmine passano avanti |
| 8 | seconda — L'età mediana | ••• | una somma cumulata, da cercare nella documentazione |
| 9 | seconda — Le generazioni | ••• | seguire i nati di un anno lungo la loro vita |
| 10 | seconda — Le piramidi | ••• | classi di cinque anni, un CSV per disegnare la piramide |

La difficoltà sale **in fretta**. La 1 è un blocco solo, ma ha già la trappola del file; la 2 è il vero caricamento, e chi ci arriva ha fatto la parte difficile. Dalla 7 in poi bisogna ragionare sui dati più che su pandas, e le risposte non si trovano nel codice: si trovano pensando a che cosa vogliono dire i numeri.

---

## Riferimenti

I deck di `L10`: `L10_a` per `read_csv` e i suoi parametri, `L10_c` per `groupby`, `L10_d` per `concat` e `merge`, `L10_e` per `pd.cut`, `pivot_table` e `crosstab`. La challenge di `L09` per il file.
