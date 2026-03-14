# Prompt: Inizializzazione Backend

Usa l'agente **backend-dev** e incolla questo prompt.

---

## Inizializza il backend del progetto Calcolatore Fatture

Riferimenti: `docs/REQUIREMENTS.md` e `.cursor/rules/backend-python.mdc`. Segui i requisiti e le rules del progetto.

### Cosa creare

1. **Progetto FastAPI** nella cartella `backend/`
   - Struttura:
     - `backend/api/routes/` – extract.py, calculate.py
     - `backend/api/deps.py` – dipendenze
     - `backend/services/` – ocr_service.py, calc_service.py
     - `backend/schemas/` – extract.py, calculate.py
     - `backend/core/` – config.py, exceptions.py
     - `backend/main.py`

2. **POST /api/extract**
   - Riceve file immagine (multipart/form-data)
   - Validazione: tipo (jpeg, png), dimensione max 10 MB
   - Usa img2table + Tesseract (lingua `ita` o `ita+eng`)
   - Response: `{ "headers": [...], "rows": [[...], ...] }`
   - Incapsula logica OCR in `services/ocr_service.py`
   - Gestione errori: InvalidImageError, ExtractionError con handler globali

3. **POST /api/calculate**
   - Body: `{ "table": { headers, rows }, "columns": [...], "iva_percent": float, "profit_percent": float }`
   - Validazione Pydantic: columns non vuoto, iva e profit in range 0-100
   - Logica calcoli in `services/calc_service.py`
   - Response: tabella con colonne originali + nuove colonne (prezzo netto, +IVA, +margine, totale riga)
   - Gestione valori non numerici: skip o conversione dove possibile

4. **Core**
   - `core/config.py` – pydantic-settings per .env (es. CORS_ORIGINS, MAX_UPLOAD_SIZE)
   - `core/exceptions.py` – ExtractionError, InvalidImageError
   - Exception handler che ritornano `{"detail": "...", "code": "..."}`

5. **Altre configurazioni**
   - CORS per origine frontend (configurabile via env)
   - requirements.txt con: fastapi, uvicorn, img2table, python-multipart, pydantic-settings
   - Tesseract deve essere installato sul sistema (documenta in README)

6. **Type hints obbligatori** su tutte le funzioni

### Note

- Le route chiamano i service, non contengono logica business
- Logging su upload e errori
- API documentata (OpenAPI) con descrizioni endpoint
