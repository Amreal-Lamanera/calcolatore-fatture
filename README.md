# Calcolatore Fatture

App per estrarre tabelle da foto di fatture e ricalcolare importi con IVA e margine.

## Descrizione

- Carica una foto di fattura
- Estrae automaticamente la tabella (intestazioni + valori) via OCR
- Seleziona le colonne su cui calcolare
- Inserisci % IVA e % guadagno
- Visualizza i valori ricalcolati

## Stack

- **Frontend**: Vue 3, Vite
- **Backend**: Python, FastAPI
- **OCR**: img2table + Tesseract/EasyOCR

## Struttura progetto

```
calcolatore_fatture/
  frontend/     # App Vue 3
  backend/      # API FastAPI
  docs/         # Documentazione, requisiti
  prompts/      # Prompt di inizializzazione (storico)
  .cursor/      # Agenti e rules
```

## Avvio in locale

### Prerequisiti

- **Node.js** 18+ (LTS consigliata)
- Backend e Tesseract richiesti solo quando il backend sarà implementato

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

L'app sarà disponibile su **http://localhost:5173**.

> Se `npm install` restituisce errori di peer dependencies, usa: `npm install --legacy-peer-deps`

### Backend

<!-- Da aggiungere quando la cartella backend/ sarà creata -->

## Deploy

<!-- TODO: istruzioni per deploy -->

## Documentazione

- [Requisiti](docs/REQUIREMENTS.md)
- [Avvio in locale](docs/LOCAL_SETUP.md)
- [Prompt di inizializzazione](prompts/README.md)
