# Changelog

Tutte le modifiche rilevanti per ransomNews sono documentate in questo file.
Il formato è ispirato allo standard "Keep a Changelog" e mantiene un tracciamento chiaro e leggibile delle evoluzioni del progetto.

---


## [2.3.0] - 2027-01-02

### Aggiunto
- Voci "Databreach Tracker" (https://databreach.ransomnews.online/) e "Press" nel menu in alto, dopo "Guida"
- Anteprima social del link di ogni rivendicazione, creata automaticamente: "Copia link" fornisce il nuovo indirizzo con immagine dedicata
- Pulsante "CSV" nella barra di ricerca della pagina Press

### Modificato
- Dati pubblicati in TB calcolati con 1 TB = 1.024 GB
- Barra superiore adattata agli schermi tra 1440 e 1639 px
- Pagina Press: menu "Regioni" e "Settori" con freccia vicina al testo, come nella dashboard

### Rimosso
- Pulsante "PRESS" nella barra superiore, sostituito dalla voce di menu (sul telefono resta l'icona)

---


## [2.2.0] - 2026-12-13

### Aggiunto
- Mini dashboard della provincia: totali, rivendicazioni dell'anno, dati pubblicati, prima e ultima rivendicazione, andamento degli ultimi 24 mesi, gruppi e settori colpiti, elenco completo delle rivendicazioni e pulsante "Apri nell'archivio"
- Box "Province colpite" accanto alla mappa, con le prime 7 province
- Pulsanti del periodo (Mese precedente, 30 giorni, Anno, Dal 2020) nei box Province colpite, Gruppi più attivi e Settori ATECO
- Link "Mostra tutte" / "Mostra tutti" nell'intestazione dei box accanto alla mappa, con classifica completa del periodo, quota sul totale e variazione
- Filtro per provincia nell'archivio, con etichetta "Provincia: X ✕", mantenuto nell'indirizzo condivisibile

### Modificato
- Classifiche accanto alla mappa (Regioni, Province, Gruppi più attivi, Settori ATECO) a 7 voci, con il periodo scelto indicato accanto al titolo
- Il clic su regioni, province, gruppi e settori apre la loro mini dashboard con il periodo del box di partenza
- Statistiche riorganizzate senza dati duplicati: le classifiche di gruppi, regioni e settori sono ora solo nei box accanto alla mappa; restano box degli anni, aree NUTS 1 e Top 5 dati pubblicati (dal 2020 e anno in corso), sotto il titolo "Anni, aree e dati pubblicati"
- Guida aggiornata (Funzioni e Novità), con le mini dashboard in evidenza
- Rimosso codice obsoleto della grafica precedente, senza alcun cambiamento visibile

### Corretto
- Indirizzo condivisibile dell'archivio: i link con un anno selezionato si aprivano con l'archivio vuoto; ora anno, filtri e pagina delle card vengono ripristinati correttamente

---

## [2.1.0] - 2026-12-12

### Aggiunto
- Link DLS (siti di pubblicazione) di ogni gruppo del catalogo nella scheda del gruppo, con pulsante per copiare l'indirizzo
- Numero di link DLS e voce "Apri la scheda" nelle card del Catalogo Gruppi
- Pulsanti "Attivi" (anno in corso) e "Tutti" nel Catalogo Gruppi, aggiornati automaticamente al cambio d'anno
- Linguetta "Servizio whistleblowing" nella Guida, per segnalare attacchi a desk@ransomnews.online
- Icona mail nella barra superiore (desk@ransomnews.online)
- Periodo "Mese precedente" nella mappa dell'Italia
- Collegamento al changelog ufficiale nella Guida
- Pagina di documentazione delle API (api.html) con endpoint, campi e feed RSS
- Campo `uid` (anno-id) nelle API JSON delle rivendicazioni, univoco tra anni diversi
- Pulsante "Catalogo Gruppi" nella barra di ricerca, che apre e chiude il catalogo con un clic

### Modificato
- Variazioni percentuali con indicazione "da 0" quando nel periodo precedente non c'erano rivendicazioni
- Titolo e sottotitolo che vanno a capo sugli schermi più stretti
- Unificati i gruppi duplicati: "clop" in "cl0p" e "arcusmedia" in "arcus" (catalogo: 137 gruppi)
- Aggiunto al catalogo il gruppo "h4x0r laab"
- Barra di ricerca riorganizzata: linguette degli anni allineate a destra, con spazio per i prossimi anni
- Menu "Regioni" e "Settori" con nomi brevi e freccia vicina al testo; pulsanti Catalogo Gruppi, CSV e JSON uniformi

### Corretto
- Zona NUTS nel feed RSS per Emilia Romagna, Friuli Venezia Giulia e Trentino Alto Adige
- Voce "Semestrali" del menu: la sezione si ferma correttamente sotto la barra di ricerca anche a fine pagina
- Settore ATECO della rivendicazione ACLI (da N a T)
- Campi data della barra di ricerca tagliati sugli schermi da 14"


---


## [2.0.0] - 2026-11-21

### Aggiunto
- Trend mensile in apertura della dashboard
- Mini-grafici degli ultimi 12 mesi nei contatori principali
- Contatore dei dati pubblicati totali, espresso in TB
- Contatori dell'attività recente a 7, 30 e 90 giorni
- Sagoma della regione colpita nelle ultime rivendicazioni
- Mappa interattiva dell'Italia con filtro dell'archivio per regione
- Pulsante "Mostra tutte" nelle classifiche complete
- Statistiche individuali nelle schede dei gruppi e nel Catalogo Gruppi
- Schede dedicate a regioni, aree NUTS 1 e settori, con pulsante "Apri nell'archivio"
- Link diretto e pulsante "Copia link" per ogni rivendicazione
- Suggerimenti di ricerca e funzione "Forse cercavi"
- Guida accessibile dal menu principale

### Modificato
- Rinnovata completamente la grafica della dashboard, mantenendo invariati dati, numerazione delle card e funzionalità esistenti
- Introdotta una barra di navigazione superiore fissa, con menu compatto sugli schermi più stretti
- Rinnovata la visualizzazione delle ultime rivendicazioni
- Ampliate le classifiche con percentuali a due decimali
- Inserita la voce "Sconosciuta" nelle classifiche delle aree NUTS 1, anche per l'anno in corso
- Potenziato il motore di ricerca con supporto a più parole, ricerca su più campi e gestione degli accenti
- Evidenziate le parole cercate nei risultati
- Rinnovata la pagina PRESS, ora coerente con lo stile della dashboard
- Migliorati il contrasto dei colori, l'accessibilità e la navigazione da tastiera

### Corretto
- Automatizzato il passaggio d'anno, senza necessità di aggiornamenti manuali


---


## [1.0.5] - 2026-03-22

### Aggiunto
- completato inserimento dei dati 2024

### Modificato
-

### Corretto
- 

---

## [1.0.4] - 2026-03-19

### Aggiunto
- implementata legenda gruppi dopo riscontro effettivo sul totale 2024

### Modificato
-

### Corretto
- allineamento box 

---

## [1.0.3] - 2026-03-18

### Aggiunto
- implementata suddivisione geografica automatica:
  - Nord Italia
  - Centro Italia
  - Sud Italia
  - Isole
  - Sconosciuta
- calcolo dinamico delle macro-aree basato sulle regioni presenti nei dataset
- aggiornamento automatico delle percentuali per ogni macro-area
- aggiunta funzione globale `recomputeDashboard()` per ricalcolo completo dati
- automatizzazione del footer:
  - data aggiornata automaticamente
  - versione gestita tramite variabile centralizzata
- aggiunta visualizzazione percentuale nei box geografici

### Modificato
- riorganizzazione layout HERO:
  - ridotta altezza del contenitore principale
  - migliorato allineamento tra blocco sinistro e destro
- ristrutturazione sezione TOP:
  - separazione in contenitore dedicato
  - aggiunta terzo box (nuovo contenitore)
- spostamento legenda impatto (Critico / Alto / Medio / Basso):
  - da area statistiche a intestazione tabella
  - integrazione visiva con sistema tab
- uniformazione completa tipografica UI:
  - allineati font, colori e pesi tra tab, legenda e intestazioni
- miglioramento ordinamento dinamico macro-aree (basato sui valori)
- aggiornamento struttura rendering dashboard:
  - sincronizzazione tra buildStats, buildTop5, buildGeoDivision e buildTrendChart

### Corretto
- risolto bug rendering grafico trend mensile (box vuoto)
- corretta posizione legenda (precedentemente non applicata)
- rimosso highlight grafico indesiderato su “Nord Italia”
- eliminati elementi residui:
  - "IN ATTESA"
  - "BOX NUOVO"
- corretta gestione aggregazione regioni (inclusa Valle d’Aosta e varianti)
- risolti problemi di coerenza tra totale dashboard e macro-aree
- sistemato allineamento elementi nella sezione HERO
- corretto comportamento di aggiornamento automatico dopo inserimento nuove rivendicazioni

---


## [1.0.2] - 2026-03-17

### Aggiunto
- implementata nuova scala colori basata sull’impatto dei dati pubblicati:
  - GRIGIO (0 – 9,99 GB) → basso impatto
  - GIALLO (10 – 49,99 GB) → medio
  - ARANCIONE (50 – 99,99 GB) → alto
  - ROSSO (≥ 100 GB) → critico
 
- aggiunta legenda colori (impatto attacco):
  - Critico / Alto / Medio / Basso
  - design uniforme con indicatori quadrati

### Modificato
- restyling grafico sezione TOP 5:
  - barre più pulite e leggibili
  - layout ottimizzato e coerente
- uniformati i nomi dei gruppi: tutti in minuscolo (standardizzazione dataset)
- aggiunto nuovo gruppo: bashe (mantenendo i dati storici separati)

### Corretto
- correzione gestione dati mancanti: valori vuoti ora impostati automaticamente a 0

---

## [1.0.1] - 2026-03-16

### Aggiunto
- miglioramenti funzionali all'esecuzione del codice interno HTML

### Modificato
- 

### Corretto
-

---

## [1.0.0] - 2026-03-12

### Aggiunto
- prima release pubblica della nuova dashboard in HTML (human maintained)
- deploy tramite GitHub Pages
- dashboard HTML statica per la visualizzazione delle rivendicazioni ransomware

### Modificato
- 

### Corretto
- 

---

## [0.1.0] - 2026-03-10

### Aggiunto
- struttura iniziale del repository
- cartella dataset per il tracciamento ransomware
- layout HTML di base

### Modificato
- 

### Corretto
- 
