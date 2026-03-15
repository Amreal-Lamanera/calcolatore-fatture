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
  backend/      # API FastAPI (requirements.txt, .env qui dentro)
  docs/         # Documentazione, requisiti
  prompts/      # Prompt di inizializzazione (storico)
  .cursor/      # Agenti e rules
```

## Avvio in locale

Frontend e backend sono entrambi inizializzati. Per avvio completo (FE + BE in due terminali), vedi [docs/LOCAL_SETUP.md](docs/LOCAL_SETUP.md).

### Prerequisiti

- **Node.js** 18+ (LTS consigliata)
- **Python** 3.9+ (backend)
- **Tesseract** (OCR, va installato sul sistema e nel PATH)

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

L'app sarà disponibile su **http://localhost:5173**. Attualmente il frontend usa mock; il prossimo passo è l'integrazione con le API backend reali.

> Se `npm install` restituisce errori di peer dependencies, usa: `npm install --legacy-peer-deps`

### Backend

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload
```

L'API sarà su **http://localhost:8000**; documentazione: http://localhost:8000/docs

> **Nota**: Tesseract deve essere installato sul sistema per l'OCR. [Scarica Tesseract](https://github.com/tesseract-ocr/tesseract).

> Il frontend usa dati mock; il prossimo passo è l’integrazione con le API del backend.

## Deploy

<!-- TODO: istruzioni per deploy -->

## Documentazione

- [Requisiti](docs/REQUIREMENTS.md)
- [Avvio in locale](docs/LOCAL_SETUP.md)
- [Prompt di inizializzazione](prompts/README.md)
