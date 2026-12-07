# -*- coding: utf-8 -*-
# il commento sopra serve per le lettere accentate,
# per favore non modificate queste prime righe

# E05 - Lavorare su un DataFrame: la spesa degli atenei per gli studenti.
# Copiate questo file fuori dal repository del corso prima di modificarlo.
# Alla fine `python3 E05_esercizio.py`, da un terminale appena aperto, non deve dare errori.

import pathlib as pl
import pandas as pd

nomeEsercizio = "spesaAtenei"

pDati = pl.Path.home() / "InfoCourse" / "03_FocusOnData" / "data"
fSpesa = pDati / "2009-2013_spesa_interventi.csv"
fStrutture = pDati / "2009-2013_strutture.csv"

"""
### Esercizio

#### Dati

I due file sono nella cartella `data` di `03_FocusOnData`, nel repository del corso, e i loro percorsi sono gia' nelle variabili qui sopra. Li ha pubblicati il Ministero dell'Universita' e della Ricerca, come i file degli iscritti e del gettito che avete visto a lezione.

* File `2009-2013_spesa_interventi.csv`.
    La spesa degli atenei italiani per gli interventi a favore degli studenti (borse di studio, mobilita', mense, alloggi, prestiti), dal 2008 al 2012. Il separatore e' `;`. Ogni riga e' una voce di spesa di un ateneo in un anno:
    * `ANNO_SOLARE` - l'anno della spesa
    * `COD_ATENEO` - il codice dell'ateneo, di cinque cifre
    * `NOME_ATENEO` - il nome dell'ateneo, preceduto dalla citta'
    * `CODICE_SPESA` - il codice della voce di spesa
    * `DESCRIZIONE_SPESA` - la descrizione della voce di spesa
    * `SPESA_TOTALE` - la spesa della voce, in euro
    * `SPESA_DI_CUI_REGIONALE` - la parte della spesa finanziata dalla Regione, in euro

    Le voci di spesa sono organizzate a gerarchia: alcune sono totali di altre. Leggete con attenzione la colonna `DESCRIZIONE_SPESA`.

* File `2009-2013_strutture.csv`.
    Le mense e le residenze degli atenei italiani, rilevate una volta all'anno dal 2009 al 2013. Il separatore e' `;`. Serve solo per la domanda 14:
    * `DATA` - la data della rilevazione
    * `COD_Ateneo` - il codice dell'ateneo
    * `NOME_ATENEO` - il nome dell'ateneo
    * `CODICE_STRUTTURA` - il codice del tipo di struttura
    * `DESCRIZIONE_STRUTTURA` - il tipo di struttura
    * `NUMERO_STRUTTURE` - quante strutture di quel tipo ha l'ateneo
    * `POSTI_DISPONIBILI` - i posti disponibili

Rispondete alle domande seguenti, nell'ordine: ogni domanda usa il DataFrame come l'ha lasciato la precedente.
Scrivete il codice sotto ciascuna domanda, dopo la riga `print("--- N ---")`.
Quando la domanda chiede di spiegare qualcosa, scrivete la risposta come commento nel codice.
Prima di scrivere codice guardate il file: aprite le prime righe con `head` dal terminale.
"""


##########################################################
# INIZIO DELLA PARTE DA EDITARE
##########################################################

cognome = "Sostituiscimi con il cognome"  # inserisci qua il tuo cognome
nome = "Sostituiscimi con il nome"  # inserisci qua il tuo nome


"""
1. Caricare il contenuto del file `2009-2013_spesa_interventi.csv` nel DataFrame `dfSpesa`, indicando il solo separatore. Che errore si ottiene, e perche'? Aggiungere a `read_csv` il parametro che manca, scrivendo come commento il tentativo che non funziona.
Successivamente stampare a video la dimensione del DataFrame, i primi 5 record e gli ultimi 5.
"""
print("--- 1 ---")


"""
2. Stampare a video il tipo delle colonne di `dfSpesa`. Rispondere come commento:
    * perche' `SPESA_TOTALE` e `SPESA_DI_CUI_REGIONALE` non sono numeri? Trovare e stampare a video quante righe di `SPESA_TOTALE` contengono il carattere che lo impedisce, e le prime tre;
    * che cosa e' successo al codice dell'ateneo `00101`?
Ricaricare il file in `dfSpesa` con i parametri che servono, in modo che le due spese siano numeri e il codice dell'ateneo resti una stringa di cinque cifre, e stampare di nuovo il tipo delle colonne.
"""
print("--- 2 ---")


"""
3. Stampare a video il numero di valori mancanti per ciascuna colonna di `dfSpesa`.
Successivamente stampare a video di quali anni e di quali voci di spesa (`CODICE_SPESA`) sono le righe con un valore mancante, e confrontare con il numero di righe di ciascun anno.
"""
print("--- 3 ---")


"""
4. Stampare a video quante righe di `dfSpesa` hanno `CODICE_SPESA` uguale a `"S300"`. Il risultato e' plausibile? Stampare a video i primi cinque valori distinti della colonna e spiegare come commento che cosa non va.
Correggere la colonna `CODICE_SPESA` in `dfSpesa` e ripetere il conteggio.
"""
print("--- 4 ---")


"""
5. Stampare a video quanti codici di ateneo distinti e quanti nomi di ateneo distinti contiene `dfSpesa`.
I due numeri sono diversi: costruire e stampare a video l'elenco dei codici di ateneo che compaiono con piu' di un nome e, per ciascuno, i nomi con cui compaiono e il primo anno in cui compare ciascun nome.
"""
print("--- 5 ---")


"""
6. Stampare a video l'elenco dei nomi distinti degli atenei che contengono `Milano`, e quanti sono.
Ripetere cercando `Milano -`, con lo spazio e il trattino, come compare nei nomi: quanti sono adesso? Quale ateneo manca, e perche'?
"""
print("--- 6 ---")


"""
7. Calcolare e stampare a video, in milioni di euro con una cifra decimale, la somma della colonna `SPESA_TOTALE` per tutte le righe del 2012.
Calcolare e stampare a video, nello stesso modo, la spesa totale degli atenei per gli studenti nel 2012, usando la sola voce `S300`.
Stampare a video il rapporto fra i due numeri e spiegare come commento perche' sono cosi' diversi. Quale dei due e' la spesa del 2012?
"""
print("--- 7 ---")


"""
8. Per l'Universita' di Milano-Bicocca nel 2012 stampare a video la spesa delle voci `S300`, `S310` e `S320`, e verificare che la prima sia la somma delle altre due.
"""
print("--- 8 ---")


"""
9. Costruire il DataFrame `dfTotali2012` con le sole righe della voce `S300` del 2012, una per ateneo, e stamparne a video il numero di righe.
Stampare a video il nome e la spesa dei cinque atenei che hanno speso di piu', e la posizione in classifica dell'Universita' di Milano-Bicocca (1 per l'ateneo che ha speso di piu').
"""
print("--- 9 ---")


"""
10. Stampare a video il nome, la spesa del 2012 e la posizione in classifica nazionale degli atenei di Milano, dal piu' al meno generoso.
"""
print("--- 10 ---")


"""
11. Aggiungere a `dfTotali2012` la colonna `QUOTA_REGIONALE`, la percentuale della spesa finanziata dalla Regione.
Stampare a video il numero di valori mancanti della nuova colonna, e il nome e le due spese degli atenei per cui manca. Da dove vengono?
Eliminare da `dfTotali2012` le righe senza `QUOTA_REGIONALE` e stampare a video le statistiche descrittive della colonna, e i tre atenei con la quota piu' alta.
Spiegare come commento perche' media e mediana sono cosi' diverse.
"""
print("--- 11 ---")


"""
12. Stampare a video quante righe di `dfSpesa` hanno una `SPESA_TOTALE` negativa, quali valori assume la colonna in quelle righe, di quali anni e di quali atenei sono.
Stampare a video quante righe hanno una `SPESA_DI_CUI_REGIONALE` maggiore di `SPESA_TOTALE`, e i valori delle due colonne in quelle righe.
Spiegare come commento che cosa sono quei valori negativi. Ricaricare il file in `dfSpesa` in modo da trattarli come valori mancanti, ripetere la correzione della domanda 4 e stampare a video il numero di valori mancanti per ciascuna colonna.
Ripetere i due conteggi di questa domanda.
"""
print("--- 12 ---")


"""
13. Costruire il DataFrame `dfBicocca` con la spesa della voce `S300` dell'Universita' di Milano-Bicocca, una riga per anno, con l'anno come indice.
Aggiungere la colonna `MILIONI`, con la spesa in milioni di euro arrotondata a una cifra decimale, e stampare a video `dfBicocca`.
Calcolare e stampare a video la variazione percentuale della spesa dal 2008 al 2012, usando l'indice per scegliere i due anni.
"""
print("--- 13 ---")


"""
14. Caricare il contenuto del file `2009-2013_strutture.csv` nel DataFrame `dfStrutture`, con il codice dell'ateneo come stringa.
Convertire la colonna `DATA` in date senza indicare il formato e stampare a video le prime tre: e' la data giusta? Convertirla poi indicando il formato.
Aggiungere la colonna `ANNO`, l'anno della rilevazione, e stampare a video quante righe ci sono per ciascun anno.
Un anno ha circa il doppio delle righe degli altri: spiegare perche', stampando a video quello che serve per mostrarlo.
"""
print("--- 14 ---")
