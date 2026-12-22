# -*- coding: utf-8 -*-
# Challenge L11 - Quanti saremo, in figura
#
# Il file ha due parti.
#
# PARTE PRIMA, le challenge 1-6, ha la forma del tema d'esame FOD: quesiti numerati, ciascuno con il suo testo e il suo print("--- N ---"). Il codice di ogni quesito va scritto sotto il suo print, e usa i DataFrame costruiti nei quesiti precedenti. I nomi dei DataFrame sono fissati dal testo: usali.
#
# PARTE SECONDA, le challenge 7-10, è libera: ci sono solo gli enunciati.
#
# Alle domande di ragionamento, in fondo al file, rispondi nei commenti.
#
# Ogni grafico si salva in un file pdf nella cartella di questo script, `ch_<numero>.pdf`, dopo `tight_layout()`. Aprilo e guardalo: un grafico salvato e mai guardato non è controllato.
#
# Alla fine `python3 ch_piramidi.py`, da un terminale appena aperto, non deve dare errori.

import pathlib as pl
import pandas as pd
import matplotlib.pyplot as plt

"""
### I dati

Le previsioni ISTAT della popolazione residente in Italia, base 1° gennaio 2017, anno per anno dal 2017 al 2065: le stesse delle challenge di L09 e di L10. I due file sono nella cartella di questo script, e sono quelli che producono le challenge di L10: se le hai fatte, puoi mettere al loro posto i tuoi.

* File `piramidi.csv`, quello della challenge 10 di L10. Separatore `,`, codifica UTF-8. Una riga per anno, sesso e classe d'età:
    * `anno` - l'anno della previsione, dal 2017 al 2065
    * `sesso` - "maschi" o "femmine"
    * `classe` - la classe d'età, di cinque anni: "0-4", "5-9", ..., "95-99", e "100+"
    * `popolazione` - le persone, secondo lo scenario mediano

* File `totali.csv`, le righe "Totale" della challenge 2 di L10. Separatore `,`, codifica UTF-8. Una riga per anno e sesso:
    * `anno` - l'anno della previsione
    * `sesso` - "maschi", "femmine" o "totale"
    * `p05`, `p10`, `p25`, `p50`, `p75`, `p90`, `p95` - la popolazione, nei sette percentili degli scenari simulati dall'ISTAT; `p50` è lo scenario mediano

L'indice di vecchiaia è il numero di anziani (65 anni e più) ogni cento giovani (da 0 a 14 anni). L'indice di dipendenza è il numero di giovani e anziani insieme ogni cento persone in età attiva (da 15 a 64 anni).
"""

pCartella = pl.Path(__file__).parent
fPiramidi = pCartella / "piramidi.csv"
fTotali = pCartella / "totali.csv"

lClassi = ["0-4", "5-9", "10-14", "15-19", "20-24", "25-29", "30-34", "35-39", "40-44", "45-49", "50-54", "55-59", "60-64", "65-69", "70-74", "75-79", "80-84", "85-89", "90-94", "95-99", "100+"]


##########################################################
# PARTE PRIMA - le challenge 1-6, in forma d'esame
##########################################################

"""
1. Caricare il file `piramidi.csv` nel DataFrame `dfPiramidi` e stampare a video le dimensioni e i tipi delle colonne.
Costruire con `pivot_table` il DataFrame `dfPiramide2017`, con una riga per classe e una colonna per sesso, della popolazione del 2017, e stampare a video le prime cinque righe: in che ordine sono le classi?
Mettere le righe nell'ordine di `lClassi` e disegnare la piramide delle età del 2017: un grafico a barre orizzontali con le classi sull'asse y, la più giovane in basso, i maschi a sinistra (valori negativi) e le femmine a destra, in migliaia di persone. Salvarlo in `ch_1.pdf`.
"""
print("--- 1 ---")


"""
2. Ridisegnare la piramide del 2017 perché si legga: le etichette dell'asse x in migliaia senza il segno meno, l'asse x simmetrico attorno allo zero, il nome dell'asse con l'unità di misura, un titolo, la legenda dei due sessi. I due colori dei sessi stanno nel dizionario `dColori`, con le chiavi "maschi" e "femmine", e si leggono anche senza distinguere il rosso dal verde.
Stampare a video, per ciascun sesso, la classe più numerosa e la sua popolazione. Salvare il grafico in `ch_2.pdf`.
"""
print("--- 2 ---")


"""
3. Costruire il DataFrame `dfPiramide2065`, come `dfPiramide2017` ma per il 2065, e disegnare le due piramidi in una figura con due pannelli affiancati, il 2017 a sinistra e il 2065 a destra, con gli stessi colori e le stesse scale sui due assi. Salvare il grafico in `ch_3.pdf`.
Stampare a video, per ciascun sesso, in quante classi la popolazione del 2065 è maggiore di quella del 2017, e quali sono.
"""
print("--- 3 ---")


"""
4. Caricare il file `totali.csv` nel DataFrame `dfTotali` e costruire il DataFrame `dfItalia`, con indice `anno` e le righe del sesso "totale", in milioni di persone.
Disegnare la popolazione dal 2017 al 2065: una linea per lo scenario mediano, una banda fra il 5° e il 95° percentile e una banda, più scura, fra il 25° e il 75°, con la legenda. Salvare il grafico in `ch_4.pdf`.
Stampare a video l'anno in cui lo scenario mediano è massimo, e l'ampiezza delle due bande, in milioni con due cifre decimali, nel 2030, nel 2050 e nel 2065.
"""
print("--- 4 ---")


"""
5. Costruire il DataFrame `dfIndici`, con indice `anno` e le colonne GIOVANI, ATTIVI, ANZIANI (la popolazione di maschi e femmine insieme) e gli indici VECCHIAIA e DIPENDENZA, con una cifra decimale, calcolati da `dfPiramidi`.
Stampare a video gli indici del 2017, del 2030, del 2050 e del 2065, e l'anno in cui ciascuno dei due è massimo, con il suo valore.
Disegnare i due indici in una figura con due pannelli affiancati, uno per indice, con l'anno sull'asse x. Nel pannello della vecchiaia una linea orizzontale tratteggiata segna il valore 200, due anziani per ogni giovane: stampare a video il primo anno in cui l'indice lo supera. Salvare il grafico in `ch_5.pdf`.
"""
print("--- 5 ---")


"""
6. Costruire il DataFrame `dfVariazione`, con una riga per anno e una colonna per classe nell'ordine di `lClassi`, della variazione percentuale della popolazione (maschi e femmine insieme) rispetto al 2017.
Stampare a video la variazione minima e la massima, con la classe e l'anno in cui si trovano.
Disegnare `dfVariazione` come heatmap, con una scala di colore divergente centrata sullo zero e la sua barra dei colori: le classi sull'asse x, gli anni sull'asse y, una tacca ogni dieci anni. Salvare il grafico in `ch_6.pdf`.
"""
print("--- 6 ---")


##########################################################
# PARTE SECONDA - le challenge 7-10, libere
#
# Usa i DataFrame costruiti nella parte prima.
##########################################################

# Challenge 7 - Quattro piramidi (difficoltà: 3/3)
#
# Disegna in una figura sola le piramidi del 2017, del 2030, del 2050 e del 2065, in una griglia due per due, con le stesse scale in tutti e quattro i pannelli. Le scelte che si ripetono (i colori, le etichette dell'asse x, i limiti) stanno in un posto solo, e la legenda compare una volta. Salva il grafico in ch_7.pdf.

print("\nChallenge 7\n")



# Challenge 8 - Maschi e femmine (difficoltà: 3/3)
#
# Il rapporto di mascolinità è il numero di maschi ogni cento femmine. Calcolalo per classe, nel 2017, nel 2030, nel 2050 e nel 2065, e disegnalo: una linea per anno, le classi sull'asse x, una linea di riferimento a 100. Per ogni anno stampa la prima classe in cui le femmine sono più dei maschi. Salva il grafico in ch_8.pdf.

print("\nChallenge 8\n")



# Challenge 9 - Quattro colonne in un grafico (difficoltà: 3/3)
#
# Disegna un grafico a dispersione con un punto per anno: l'indice di vecchiaia sull'asse x, l'indice di dipendenza sull'asse y, la popolazione totale sulla dimensione del punto e l'anno sul colore, con la sua barra dei colori. Unisci i punti in ordine di anno con una linea sottile.
# La dimensione deve essere spiegata da una legenda: tre punti grigi di riferimento, per esempio 50, 55 e 60 milioni.
# Salva il grafico in ch_9.pdf.

print("\nChallenge 9\n")



# Challenge 10 - Una figura per un report (difficoltà: 3/3)
#
# Una figura sola, di tre pannelli, che racconti a chi non ha fatto queste challenge che cosa dicono le previsioni dell'ISTAT. Scegli tu quali grafici, fra quelli che hai fatto o altri. I titoli dei pannelli sono frasi che dicono che cosa si vede, non il nome della colonna; i colori e le scelte sono coerenti fra i pannelli. Salvala in ch_10.pdf e in ch_10.png, a 200 punti per pollice, e apri tutti e due i file.

print("\nChallenge 10\n")



##########################################################
# DOMANDE DI RAGIONAMENTO - rispondi nei commenti
##########################################################
#
# 1a. In che ordine mette le classi `pivot_table`? Perché "100+" viene subito dopo "10-14"? Nel file di L10 le classi erano una categoria ordinata: dove si è perso l'ordine?
# 1b. Se disegni la piramide con l'indice di `pivot_table` così com'è, matplotlib ti avvisa? Come te ne accorgi?
#
# 2a. Perché la piramide si disegna con i maschi negativi, e poi si tolgono i segni meno dalle etichette? Che cosa vedrebbe chi leggesse "-2000" sull'asse?
#
# 3a. Con le scale libere, come cambierebbe la piramide del 2065? Quale delle due figure, con le scale libere o con le stesse, risponde alla domanda «quanti saremo»?
# 3b. Le due piramidi hanno la classe più numerosa in posti diversi. Chi sono, nel 2065, quelli che stanno nella classe più numerosa?
#
# 4a. Perché la banda nel 2017 ha ampiezza zero, e perché si allarga con gli anni?
# 4b. Perché la banda della popolazione totale si prende da `totali.csv` e non si somma da `piramidi.csv`? Che cosa succederebbe sommando il 5° percentile di ogni classe?
#
# 5a. L'indice di vecchiaia è già sopra 100 nel 2017. Che cosa vuol dire? Dopo il massimo l'indice cala: la popolazione ringiovanisce?
#
# 6a. Hai provato prima una scala sequenziale, come viridis? Dove è lo zero, in quella figura?
# 6b. La variazione va da -38% a quasi +600%. Che cosa succede alle classi che calano se la scala è simmetrica attorno al massimo? Quale scelta hai fatto, e che cosa nasconde?
# 6c. Nella heatmap si vede una diagonale che sale verso destra. Che cosa è?
#
# 7a. Come hai fatto a scrivere le scelte una volta sola? Quante righe cambieresti per passare da quattro a sei anni?
#
# 8a. Perché il rapporto parte sopra 100 nella prima classe, e scende con l'età? Perché nel 2065 le femmine passano avanti più tardi?
#
# 9a. Quale delle quattro colonne si legge meglio, e quale peggio? Perché?
# 9b. La popolazione cala del 10% dal 2017 al 2065: si vede nella dimensione dei punti? Se la dimensione partisse da 50 milioni invece che da zero, il calo si vedrebbe: sarebbe onesto?
# 9c. Verso la fine i punti tornano indietro. Senza il colore, sapresti in che ordine vanno?
#
# 10a. Chi è il lettore della tua figura? Che cosa deve ricordare, dopo averla guardata?
# 10b. Che differenza vedi fra il pdf e il png, ingrandendo molto?
#
# 1a.
# 1b.
# 2a.
# 3a.
# 3b.
# 4a.
# 4b.
# 5a.
# 6a.
# 6b.
# 6c.
# 7a.
# 8a.
# 9a.
# 9b.
# 9c.
# 10a.
# 10b.
