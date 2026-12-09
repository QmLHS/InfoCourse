# -*- coding: utf-8 -*-
# Challenge L10 - Quanti saremo, con pandas
#
# Il file ha due parti.
#
# PARTE PRIMA, le challenge 1-6, ha la forma del tema d'esame FOD: quesiti numerati, ciascuno con il suo testo e il suo print("--- N ---"). Il codice di ogni quesito va scritto sotto il suo print, e usa i DataFrame costruiti nei quesiti precedenti. I nomi dei DataFrame sono fissati dal testo: usali.
#
# PARTE SECONDA, le challenge 7-10, è libera: ci sono solo gli enunciati.
#
# Alle domande di ragionamento, in fondo al file, rispondi nei commenti.
#
# Alla fine `python3 ch_previsioni.py`, da un terminale appena aperto, non deve dare errori.

import pathlib as pl
import pandas as pd

"""
### I dati

Il file è lo stesso della challenge di L09: `previsioniISTAT2017.csv`, le previsioni probabilistiche della popolazione residente in Italia, per sesso ed età, fatte dall'ISTAT con base 1° gennaio 2017, anno per anno dal 2017 al 2065. Separatore `;`, codifica UTF-8.

Il file è fatto a blocchi:

    "Previsioni probabilistiche della popolazione residente per sesso, età e regione - base 1.1.2017 - Anni 2017/2065"
    "Anno: 2017 - Ripartizione: Italia"
    "Maschi"
    "Età";"Limite inferiore intervallo di confidenza al 90% (5° percentile)";...
    0;240100;240100;240100;240100;240100;240100;240100;
    1;249511;249511;249511;249511;249511;249511;249511;
    ...
    110 e oltre;...
    Totale;...
    "Femmine"
    ...

Per ogni anno ci sono tre blocchi: "Maschi", "Femmine" e "Totale". Ogni blocco ha la sua intestazione di colonne, una riga per età da 0 a "110 e oltre", e una riga "Totale".

Ogni riga di dati ha l'età e sette valori, i percentili degli scenari simulati: il 5°, il 10°, il 25°, la mediana, il 75°, il 90° e il 95°. Nei DataFrame le sette colonne si chiamano P05, P10, P25, P50, P75, P90, P95; la mediana è P50.
"""

fName = pl.Path.home() / "InfoCourse" / "02_ProgrammareInPython" / "data" / "previsioniISTAT2017.csv"

lPercentili = ["P05", "P10", "P25", "P50", "P75", "P90", "P95"]
lSessi = ["maschi", "femmine", "totale"]


##########################################################
# PARTE PRIMA - le challenge 1-6, in forma d'esame
##########################################################

"""
1. Caricare con `read_csv` il solo primo blocco del file, i maschi del 2017, a partire dalla riga d'intestazione "Età" e fino alla riga "Totale" compresa, nel DataFrame `dfGrezzo`, senza altri parametri oltre al separatore e a quelli che servono per scegliere le righe.
Stampare a video le dimensioni, i tipi delle colonne e le ultime tre righe di `dfGrezzo`.
Successivamente caricare lo stesso blocco nel DataFrame `dfBlocco`, con le sole righe delle età, senza intestazione né riga "Totale", e le colonne ETA, P05, P10, P25, P50, P75, P90, P95.
Stampare a video le dimensioni di `dfBlocco` e la somma della colonna P50: deve essere uguale al valore della riga "Totale".
"""
print("--- 1 ---")


"""
2. Caricare l'intero file nel DataFrame `dfPrevisioni`, con una riga per anno, sesso ed età, e le colonne ANNO (intero), SESSO ("maschi", "femmine" o "totale"), ETA (intero; "110 e oltre" diventa 110) e le sette colonne dei percentili, in quest'ordine. Le righe "Totale" non stanno in `dfPrevisioni`, ma nel DataFrame `dfTotali`, con le colonne ANNO, SESSO e i sette percentili.
Stampare a video le dimensioni dei due DataFrame, i tipi delle colonne e le prime tre righe di `dfPrevisioni`, il numero di anni distinti e il numero di righe per sesso.
Verificare, stampando a video, che le dimensioni siano (16317, 10) e (147, 9).
"""
print("--- 2 ---")


"""
3. Verificare se i conti tornano.
Costruire il DataFrame `dfConfronto`, con una riga per anno e sesso, che affianchi la somma per età di ciascun percentile, calcolata da `dfPrevisioni`, al valore della riga "Totale" in `dfTotali`. Stampare a video, per ciascun percentile, in quanti blocchi la somma è diversa dal totale, e lo scarto massimo, in valore assoluto, per P50.
Successivamente costruire con `pivot_table` il DataFrame `dfSessi`, con una riga per anno ed età e una colonna per sesso, dei valori di P50. Stampare a video in quante righe maschi più femmine è diverso dal totale, e lo scarto massimo in valore assoluto.
"""
print("--- 3 ---")


"""
4. Costruire il DataFrame `dfPopolazione`, con indice ANNO e le colonne P05, P50, P95 della popolazione totale, preso dalle righe "Totale".
Stampare a video la popolazione ogni otto anni, dal 2017 al 2065, l'anno in cui P50 è massimo, il massimo, e quante persone si perdono da quel massimo al 2065.
Stampare infine, per il 2065, la somma per età dei valori di P05 accanto al P05 della riga "Totale".
"""
print("--- 4 ---")


"""
5. Usando le sole righe del sesso "totale", dividere le età in tre classi con `pd.cut`: "giovani" da 0 a 14 anni, "attivi" da 15 a 64, "anziani" da 65 in su. Verificare, stampando a video, che nessuna età resti fuori.
Costruire il DataFrame `dfClassi`, con una riga per anno e una colonna per classe, della popolazione P50, e aggiungere le colonne VECCHIAIA, anziani su giovani per cento, e DIPENDENZA, giovani più anziani su attivi per cento, con una cifra decimale.
Stampare a video i due indici per il 2017, il 2030, il 2050 e il 2065, e l'anno in cui ciascuno dei due è massimo, con il suo valore.
"""
print("--- 5 ---")


"""
6. Con un `merge` sull'età, costruire il DataFrame `dfVariazione` che affianchi, per ogni età del sesso "totale", P50 del 2017 a P05, P50 e P95 del 2065, e aggiungere la colonna VARIAZIONE, la variazione percentuale di P50 dal 2017 al 2065, con una cifra decimale.
Stampare a video le dimensioni di `dfVariazione`, la riga dell'età che cala di più e quella dell'età che cresce di più, e in quante età il valore del 2017 cade dentro l'intervallo fra P05 e P95 del 2065.
"""
print("--- 6 ---")


##########################################################
# PARTE SECONDA - le challenge 7-10, libere
#
# Usa i DataFrame costruiti nella parte prima.
##########################################################

# Challenge 7 - Maschi e femmine (difficoltà: 3/3)
#
# Il rapporto di mascolinità è il numero di maschi ogni cento femmine. Calcolalo per ogni anno ed età, con P50. Nel 2017 e nel 2065, da quale età le femmine superano i maschi? Una volta superati, i maschi tornano mai in maggioranza? Poi, per ogni anno, calcola quante donne ci sono per ogni uomo fra chi ha 85 anni o più, e stampalo per il 2017, il 2030, il 2050 e il 2065.

print("\nChallenge 7\n")



# Challenge 8 - L'età mediana (difficoltà: 3/3)
#
# L'età mediana di un anno è l'età che divide la popolazione in due metà: metà ha quell'età o meno, metà di più. Calcolala per ogni anno, sul sesso "totale" e con P50. Stampala per il 2017, il 2030, il 2050 e il 2065, e trova il primo anno in cui arriva a 50.
#
# Ti serve una somma cumulata, che L10 non ha mostrato: cercala nella documentazione di pandas.

print("\nChallenge 8\n")



# Challenge 9 - Le generazioni (difficoltà: 3/3)
#
# Ogni riga del sesso "totale" è un gruppo di persone nate nello stesso anno: ANNO - ETA. Aggiungi la colonna NASCITA e segui tre generazioni, i nati nel 2017, nel 1990 e nel 1970, dal 2017 al 2065: quante sono, secondo P50, nel 2017, nel 2030, nel 2050 e nel 2065, e in che anno ciascuna è più numerosa. Aggiungi l'ampiezza relativa dell'intervallo, (P95 - P05) / P50 in percentuale, e guarda come cambia lungo la vita di ciascuna generazione. Lascia fuori la riga dei 110 anni: perché?

print("\nChallenge 9\n")



# Challenge 10 - Le piramidi (difficoltà: 3/3)
#
# Nella challenge 10 di L09 la piramide delle età era fatta di caratteri #. Prepara i dati per disegnarla davvero:
#
#   - con `pd.cut` dividi le età di maschi e femmine in classi di cinque anni, "0-4", "5-9", fino a "95-99", e una classe "100+";
#   - costruisci `dfPiramidi`, con le colonne anno, sesso, classe, popolazione e una riga per anno, sesso e classe, per tutti i 49 anni, e salvalo in piramidi.csv, nella cartella di questo script;
#   - rileggi il file e verifica che sia uguale a quello che hai salvato;
#   - con `pd.crosstab` costruisci la tabella delle classi per anno e sesso, per il 2017 e il 2065, in proporzione di colonna;
#   - trova la classe che cresce di più in proporzione dal 2017 al 2065, e quella che cala di più.

print("\nChallenge 10\n")



##########################################################
# DOMANDE DI RAGIONAMENTO - rispondi nei commenti
##########################################################
#
# 1a. Quante colonne ha `dfGrezzo`, e quante ne ha il file in quel blocco? Che cosa c'è nella colonna "Età", e dove sono finite le età? Guarda le ultime tre righe e una riga di dati con `head` dal terminale: quanti `;` ha l'intestazione, quanti una riga di dati?
# 1b. Perché l'ultima colonna di `dfGrezzo` è float e piena di NaN? Nessun errore e nessun avviso: come te ne saresti accorto?
#
# 2a. Quante righe occupa un anno nel file? Come lo hai ricavato, e come lo hai controllato?
# 2b. Perché le righe "Totale" vanno separate prima di trasformare ETA in intero, e non dopo?
#
# 3a. In quanti blocchi tornano tutti i percentili? Quali sono, e perché proprio loro?
# 3b. Per P50 le differenze sono piccole, per gli altri percentili no. Rispondi con la challenge 9 di L09: perché?
#
# 4a. Perché la popolazione per anno si prende dalle righe "Totale" e non si somma da `dfPrevisioni`? Per quale percentile non cambierebbe quasi niente?
# 4b. Nella challenge 7 di L09 queste stesse righe richiedevano un ciclo e un dizionario. Quante righe di codice hai scritto qui?
#
# 5a. Che cosa succede alle età 0 senza `include_lowest=True`? Come te ne accorgi?
# 5b. Gli indici del 2065 sono più bassi di quelli del 2050 e del 2056. Vuol dire che la popolazione ringiovanisce?
#
# 6a. Quale età cala di più, e quale cresce di più? Chi erano, nel 2017, le persone che nel 2065 hanno 98 anni?
# 6b. In quali età il 2017 sta dentro l'intervallo del 2065? Che cosa vuol dire, per quelle età, «nel 2065 saranno di meno»?
#
# 7a. Perché nascono più maschi che femmine, e perché dopo una certa età le femmine sono di più? Perché nel 2065 quell'età è così più alta?
#
# 8a. In quanti anni l'età mediana passa da 45 a 50, e in quanti da 50 a 52? Perché rallenta? Pensa alla generazione del boom, nata fra il 1963 e il 1972.
#
# 9a. La generazione nata nel 2017 cresce fino al 2065. Come è possibile che un gruppo di persone nate nello stesso anno diventi più numeroso?
# 9b. Perché l'incertezza della generazione del 1970 esplode alla fine, e quella del 1990 no?
#
# 10a. Se hai il piramidi.csv della challenge 10 di L09, leggilo con pandas e confrontalo con il tuo per il 2017 e il 2050: con un merge, quante righe hanno la stessa popolazione?
# 10b. In proporzione, la classe 100+ cresce più di tutte. In numero di persone, quale classe cresce di più?
#
# 1a.
# 1b.
# 2a.
# 2b.
# 3a.
# 3b.
# 4a.
# 4b.
# 5a.
# 5b.
# 6a.
# 6b.
# 7a.
# 8a.
# 9a.
# 9b.
# 10a.
# 10b.
