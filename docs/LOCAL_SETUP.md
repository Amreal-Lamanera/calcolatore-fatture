# Avvio in locale – Calcolatore Fatture

## Prerequisiti

- **Node.js** 18+ (LTS consigliata) – per il frontend
- **Python** 3.9+ – per il backend (quando sarà implementato)
- **Tesseract** – per l'OCR (quando il backend sarà implementato)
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

<!-- Istruzioni da aggiungere quando la cartella backend/ sarà creata -->

## Note per Windows

- Usa PowerShell o il terminale integrato di Cursor/VSCode
- Se i percorsi sono lunghi, potresti incontrare limiti; in tal caso sposta il progetto in un path più corto
