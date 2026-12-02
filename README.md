# progetto-meteo-python
Progetto sulle previsioni meteo basate su paese e città, realizzato in Python e JSON, in cui i dati meteo vengono presi da Internet tramite API

## Funzionalità e come funziona

Il progetto permette di consultare le condizioni meteo attuali in base a un **paese** e a una **città** inseriti dall'utente tramite terminale, appoggiandosi a servizi web esterni e salvando le risposte in formato JSON.

### Funzionalità principali
* Ricerca della località tramite inserimento di paese e città
* Recupero automatico delle coordinate geografiche (`latitude` e `longitude`)
* Richiesta dei dati meteo attuali tramite API a partire da una URL costruita con le coordinate
* Visualizzazione di data/ora, temperatura, temperatura percepita, indicazione giorno/notte, pioggia e neve con relative unità di misura
* Salvataggio dei dati ricevuti in file JSON (`geo.json` e `meteo.json`) e ciclo continuo di richiesta con gestione degli errori di input

### Come funziona
* L'utente inserisce prima il paese e poi la città da tastiera
* Lo script invia una richiesta all'API di geocodifica con il nome della città e salva il risultato in `geo.json`
* Tra i risultati trovati viene cercata la corrispondenza con il paese indicato per ricavare latitudine e longitudine
* Con queste coordinate viene composta la richiesta all'API meteo per i parametri attuali (`temperature_2m`, `rain`, `apparent_temperature`, `snowfall`, `is_day`) e la risposta viene salvata in `meteo.json`
* Infine l'orario viene formattato e tutti i dati vengono stampati a schermo in modo leggibile, dopodiché il programma ricomincia il ciclo per una nuova ricerca