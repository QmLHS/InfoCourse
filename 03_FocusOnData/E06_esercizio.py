# -*- coding: utf-8 -*-
# il commento sopra serve per le lettere accentate,
# per favore non modificate queste prime righe

# E06 - Grafici con matplotlib: la spesa degli atenei per gli studenti, il file di E05.
# Copiate questo file fuori dal repository del corso prima di modificarlo.
# Alla fine `python3 E06_esercizio.py`, da un terminale appena aperto, non deve dare errori.
# I grafici si salvano nella cartella da cui lanciate lo script: apriteli e guardateli.

import pathlib as pl
import pandas as pd
import matplotlib.pyplot as plt

nomeEsercizio = "spesaAteneiGrafici"

pDati = pl.Path.home() / "InfoCourse" / "03_FocusOnData" / "data"
fSpesa = pDati / "2009-2013_spesa_interventi.csv"
fGrafico9 = pl.Path.home() / "InfoCourse" / "03_FocusOnData" / "images" / "E06_9.pdf"

"""
### Esercizio

#### Dati

Il file e' lo stesso di E05, nella cartella `data` di `03_FocusOnData`, e il suo percorso e' gia' nella variabile qui sopra.

* File `2009-2013_spesa_interventi.csv`.
    La spesa degli atenei italiani per gli interventi a favore degli studenti, dal 2008 al 2012. Ogni riga e' una voce di spesa di un ateneo in un anno:
    * `ANNO_SOLARE` - l'anno della spesa
    * `COD_ATENEO` - il codice dell'ateneo, di cinque cifre
    * `NOME_ATENEO` - il nome dell'ateneo, preceduto dalla citta'
    * `CODICE_SPESA` - il codice della voce di spesa
    * `DESCRIZIONE_SPESA` - la descrizione della voce di spesa
    * `SPESA_TOTALE` - la spesa della voce, in euro
    * `SPESA_DI_CUI_REGIONALE` - la parte della spesa finanziata dalla Regione, in euro

    Le voci che servono oggi sono tre: `S300`, il totale degli interventi a favore degli studenti, e le sue due parti, `S310` (borse di studio) e `S320` (altri interventi).

Ogni grafico ha un titolo o, se e' in un gruppo, un titolo per pannello; gli assi hanno un nome e, dove serve, l'unita' di misura. Ogni grafico si salva in un file pdf, `E06_<numero della domanda>.pdf`, dopo `tight_layout()`.

#### Domande
"""


"""
0. Il caricamento e' quello a cui siete arrivati alla fine di E05, ed e' gia' scritto qui sotto.
Leggetelo e dite, per ciascun parametro di `read_csv` e per la riga dopo, quale problema del file risolve.
Il DataFrame `dfTotali` contiene solo le righe della voce `S300`, con la colonna `MILIONI`: la spesa in milioni di euro. Stampate a video la sua forma.
"""
print("--- 0 ---")
dfSpesa = pd.read_csv(fSpesa, sep=";", encoding="iso-8859-1", decimal=",", dtype={"COD_ATENEO": str}, na_values=["-1", "-2", "-3"])
dfSpesa["CODICE_SPESA"] = dfSpesa["CODICE_SPESA"].str.strip()
dfTotali = dfSpesa[dfSpesa["CODICE_SPESA"] == "S300"].copy()
dfTotali["MILIONI"] = dfTotali["SPESA_TOTALE"] / 1e6


"""
1. Calcolare la Series `sNazionale`, la spesa totale di tutti gli atenei in ciascun anno, in milioni di euro, e stamparla a video.
Disegnarla con un grafico a linea, un punto per anno, con gli anni come tacche dell'asse x.
Di quanto, in percentuale, e' scesa la spesa dal 2008 al 2012? Stampare a video anche quanti atenei entrano nella somma in ciascun anno: le cinque somme si possono confrontare?
"""
print("--- 1 ---")


"""
2. Disegnare `sNazionale` con un grafico a barre, in una figura con due pannelli affiancati: a sinistra l'asse y parte da 1200, a destra da zero.
Quanto e' lunga la barra del 2012 rispetto a quella del 2008, in ciascuno dei due pannelli? Stampare a video i due rapporti.
Quale dei due pannelli racconta il calo della domanda 1? E perche' per la linea della domanda 1 l'asse che non parte da zero va bene?
"""
print("--- 2 ---")


"""
3. Costruire il DataFrame `dfPrimi`, i dieci atenei che nel 2012 hanno speso di piu', e stamparlo a video.
Disegnare la classifica con un grafico a barre orizzontali, con il nome dell'ateneo sull'asse y.
Il primo ateneo della classifica deve stare in cima al grafico.
"""
print("--- 3 ---")


"""
4. Disegnare l'istogramma della spesa del 2012, un valore per ateneo, con classi larghe 5 milioni da 0 a 95.
Stampare a video media e mediana: perche' sono cosi' diverse? Quanti atenei hanno speso zero, e chi sono? Quanti meno di 5 milioni?
"""
print("--- 4 ---")


"""
5. Costruire la lista `lGruppi`, con un elemento per anno: la spesa degli atenei in quell'anno.
Disegnare un box plot, una scatola per anno, con gli anni sotto le scatole.
Mancano delle scatole? Trovare la ragione stampando a video le righe che la spiegano, correggere `lGruppi` e ridisegnare il grafico.
"""
print("--- 5 ---")


"""
6. Disegnare gli stessi gruppi con un violin plot, con la mediana e gli anni sotto i violini.
Che cosa mostra il violino che la scatola della domanda 5 non mostra? Stampare a video, per ciascun anno, quanti atenei hanno speso meno di 10 milioni.
"""
print("--- 6 ---")


"""
7. Disegnare in un grafico a linea la spesa, anno per anno, di quattro atenei di Milano: Universita' degli studi (la Statale), Cattolica, Politecnico e Bicocca.
Una linea per ateneo, con la legenda e i nomi brevi; l'asse y parte da zero.
Prima di disegnare, trovare gli atenei di Milano con `str.contains("Milano -")` e stampare a video i loro nomi: ci sono tutti?
"""
print("--- 7 ---")


"""
8. In una figura con due pannelli affiancati, disegnare per la Statale e per la Bicocca la spesa per le borse di studio (`S310`, a sinistra) e per gli altri interventi (`S320`, a destra), anno per anno.
Disegnarla prima con gli assi automatici, poi con la stessa scala sull'asse y nei due pannelli, e salvare la seconda.
Che cosa racconta la prima figura che la seconda smentisce?
"""
print("--- 8 ---")


"""
9. Riprodurre il grafico del file `E06_9.pdf` (il percorso e' nella variabile `fGrafico9`) e salvarlo in un file di tipo pdf.
Il grafico e' un grafico a barre orizzontali che riporta, per ciascun ateneo di Milano, la spesa per gli studenti del 2012 in milioni di euro.
Le barre sono ordinate per valore decrescente, con l'ateneo che spende di piu' in cima; la barra della Bicocca e' arancione, le altre grigie.
Il grafico ha un titolo e il nome dell'asse x, con l'unita' di misura.
"""
print("--- 9 ---")


"""
Se c'e' tempo.

10. Costruire una tabella con un ateneo di Milano per riga e un anno per colonna, la spesa in milioni nelle celle, e disegnarla come heatmap con la sua scala di colore.
Quale ateneo occupa da solo la parte alta della scala? C'e' una cella vuota: perche'?
"""
print("--- 10 ---")


"""
11. Scrivere un dizionario che assegna un colore a ciascuno dei quattro atenei della domanda 7.
In una figura con due pannelli disegnare a sinistra le linee della domanda 7 e a destra le barre orizzontali del 2012 degli stessi quattro atenei, ogni ateneo con il suo colore in entrambi i pannelli.
"""
print("--- 11 ---")
