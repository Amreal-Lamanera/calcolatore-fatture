# Avvio in locale – Calcolatore Fatture

## Prerequisiti

- **Node.js** 18+ (LTS consigliata) – per il frontend
- **Python** 3.9+ – per il backend
- **Tesseract** – per l'OCR del backend
  - [Scarica Tesseract](https://github.com/tesseract-ocr/tesseract)
  - Su Windows: aggiungere Tesseract al PATH

## Frontend

1. Apri un terminale nella cartella del progetto.

2. Vai nella cartella `frontend`:
   ```powershell
   cd frontend
   ```

3. Installa le dipendenze:
   ```powershell
   npm install
   ```
   In caso di errori di peer dependencies:
   ```powershell
   npm install --legacy-peer-deps
   ```

4. Avvia il server di sviluppo:
   ```powershell
   npm run dev
   ```

5. Apri l'app nel browser: **http://localhost:5173**

### Comandi utili

- `npm run build` – build di produzione
- `npm run preview` – anteprima della build (dopo `npm run build`)

## Backend

1. Assicurati che **Tesseract** sia installato e nel PATH.
   - [Scarica Tesseract](https://github.com/tesseract-ocr/tesseract)
   - Su Windows: installa e aggiungi la cartella di installazione al PATH

2. Dalla **root del progetto**, crea un ambiente virtuale e installa le dipendenze:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r backend/requirements.txt
   ```

3. (Opzionale) Copia `backend/.env.example` in `backend/.env` per personalizzare CORS, dimensione max upload, lingua OCR.

4. Avvia il server:
   ```powershell
   uvicorn backend.main:app --reload
   ```

5. L'API sarà disponibile su **http://localhost:8000**
   - Documentazione Swagger: http://localhost:8000/docs

## Avvio completo (FE + BE)

Per usare l'app con frontend e backend attivi:

1. **Terminale 1** – dalla root del progetto, Backend:
   ```powershell
   cd f:\dev\calcolatore_fatture
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r backend/requirements.txt
   uvicorn backend.main:app --reload
   ```

2. **Terminale 2** – Frontend:
   ```powershell
   cd f:\dev\calcolatore_fatture\frontend
   npm install
   npm run dev
   ```

3. Frontend: **http://localhost:5173** | Backend API: **http://localhost:8000**

> L'integrazione FE–BE (sostituzione mock con chiamate API reali) è il prossimo passo di sviluppo.

## Note per Windows

- Usa PowerShell o il terminale integrato di Cursor/VSCode
- Se i percorsi sono lunghi, potresti incontrare limiti; in tal caso sposta il progetto in un path più corto
