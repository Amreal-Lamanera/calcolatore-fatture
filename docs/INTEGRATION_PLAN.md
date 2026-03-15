# Piano di integrazione FE–BE – Calcolatore Fatture

Documento per lo sviluppo dell’integrazione tra frontend Vue 3 e backend FastAPI.  
**Output:** specifiche, user stories, criteri di accettazione e note per frontend-dev e backend-dev.

---

## 1. Piano di integrazione (ordine e dipendenze)

### Ordine dei passi

| # | Passo | Dipendenze | Responsabile |
|---|-------|------------|--------------|
| 1 | Configurazione base API (base URL, client HTTP) | Nessuna | frontend-dev |
| 2 | Integrazione Upload → POST /api/extract | Passo 1 | frontend-dev |
| 3 | Gestione errori e loading per extract | Passo 2 | frontend-dev |
| 4 | Integrazione Calcola → POST /api/calculate | Passo 1 | frontend-dev |
| 5 | Gestione errori e loading per calculate | Passo 4 | frontend-dev |
| 6 | Validazione frontend (colonne min 1, % 0–100) | Passo 4 | frontend-dev |
| 7 | Test end-to-end e messaggi utente | Passi 2–6 | frontend-dev |

### Dipendenze tecniche

- **Frontend**: serve un client HTTP (fetch o axios) e una variabile d’ambiente per l’URL del backend.
- **Backend**: nessuna modifica richiesta per l’integrazione base; CORS già configurato per `localhost:5173`.
- **Formato dati**: gli schemi Pydantic (`ExtractResponse`, `CalculateRequest`, `CalculateResponse`) sono già allineati con la struttura usata dal frontend.

---

## 2. User stories per l’integrazione

### US-1: Upload foto e estrazione tabella

**Come** utente dell’app  
**voglio** caricare una foto della fattura e ottenere la tabella estratta  
**affinché** possa selezionare le colonne e impostare i parametri di calcolo.

**Flusso:**
1. L’utente seleziona un file (JPEG, PNG, WebP) tramite UploadSection.
2. L’app invia il file a `POST /api/extract` (multipart/form-data).
3. Durante l’elaborazione viene mostrato “Analisi in corso…”.
4. Alla risposta positiva: tabella (headers + rows) mostrata in ExtractedTableSection.
5. In caso di errore: messaggio chiaro e possibilità di riprovare.

---

### US-2: Selezione colonne e parametri

**Come** utente  
**voglio** selezionare le colonne da usare nei calcoli e inserire % IVA e % guadagno  
**affinché** il calcolo sia applicato correttamente.

**Flusso:**
1. Dopo l’estrazione, l’utente vede la tabella con checkbox per colonna.
2. Seleziona almeno una colonna (default: tutte).
3. Inserisce % IVA e % guadagno (0–100).
4. Clicca “Calcola”.

---

### US-3: Calcolo e visualizzazione risultati

**Come** utente  
**voglio** ottenere la tabella con i valori ricalcolati (Netto, Con IVA, Con margine)  
**affinché** possa usare i nuovi prezzi.

**Flusso:**
1. L’utente clicca “Calcola”.
2. L’app invia a `POST /api/calculate` tabella, colonne selezionate, % IVA, % guadagno.
3. Durante il calcolo viene mostrato uno stato di caricamento.
4. Alla risposta positiva: ResultsSection mostra la tabella con colonne aggiuntive.
5. In caso di errore: messaggio chiaro e possibilità di correggere e ricalcolare.

---

### US-4: Ricalcolo con nuovi parametri

**Come** utente  
**voglio** modificare % IVA o % guadagno e ricalcolare  
**affinché** possa confrontare scenari diversi senza ricaricare la foto.

**Flusso:**
1. Con risultati già visualizzati, l’utente modifica i parametri.
2. Clicca “Calcola”.
3. I risultati si aggiornano senza rifare l’estrazione.

---

## 3. Criteri di accettazione per flusso

### Flusso Upload → Extract

| ID | Criterio | Stato |
|----|----------|-------|
| E1 | Il file viene inviato come `multipart/form-data` con campo `file` | ⏳ |
| E2 | Durante la richiesta viene mostrato “Analisi in corso…” (o equivalente) | ⏳ |
| E3 | Risposta 200: `{ headers: string[], rows: Record<string, string>[] }` → tabella mostrata | ⏳ |
| E4 | Risposta 422 (INVALID_IMAGE): messaggio “File immagine non valido” o dettaglio dal backend | ⏳ |
| E5 | Risposta 422 (EXTRACTION_FAILED): messaggio “Estrazione tabella fallita” o dettaglio | ⏳ |
| E6 | Errore di rete/timeout: messaggio “Impossibile contattare il server. Riprova.” | ⏳ |
| E7 | Dopo errore, l’utente può caricare un altro file senza ricaricare la pagina | ⏳ |
| E8 | File > 10 MB: messaggio chiaro (backend o frontend) | ⏳ |
| E9 | Formato non supportato (es. PDF): messaggio chiaro | ⏳ |

### Flusso Calcola → Risultati

| ID | Criterio | Stato |
|----|----------|-------|
| C1 | Body: `{ table: { headers, rows }, columns: string[], iva_percent, profit_percent }` | ⏳ |
| C2 | Durante la richiesta viene mostrato stato di caricamento (es. “Calcolo in corso…”) | ⏳ |
| C3 | Risposta 200: tabella con colonne Netto, Con IVA, Con margine → ResultsSection | ⏳ |
| C4 | Risposta 422 (INVALID_COLUMNS): messaggio con colonne mancanti | ⏳ |
| C5 | Risposta 422 (validazione Pydantic): messaggio con dettaglio errore | ⏳ |
| C6 | Errore di rete/timeout: messaggio chiaro e possibilità di ricalcolare | ⏳ |
| C7 | Se nessuna colonna selezionata: validazione frontend, pulsante disabilitato o messaggio | ⏳ |
| C8 | % IVA e % guadagno: validazione 0–100 lato frontend (già presente in AppInput) | ⏳ |

### Flusso Ricalcolo

| ID | Criterio | Stato |
|----|----------|-------|
| R1 | Modifica % IVA o % guadagno e nuovo “Calcola” → risultati aggiornati | ⏳ |
| R2 | Modifica selezione colonne e nuovo “Calcola” → risultati aggiornati | ⏳ |
| R3 | Nessuna nuova chiamata a /api/extract durante il ricalcolo | ⏳ |

---

## 4. Gestione errori e stati di caricamento

### Stati da gestire

| Stato | Dove | Comportamento UI |
|-------|------|------------------|
| Idle | Upload | Area drop/click per caricare |
| Extracting | Dopo upload | “Analisi in corso…” (sostituisce area tabella) |
| Extracted | Dopo extract OK | Tabella + form + (eventualmente risultati precedenti nascosti) |
| Calculating | Dopo click Calcola | “Calcolo in corso…” su pulsante o area risultati |
| Calculated | Dopo calculate OK | ResultsSection visibile |
| Error (extract) | Dopo extract KO | Messaggio errore + possibilità di nuovo upload |
| Error (calculate) | Dopo calculate KO | Messaggio errore + possibilità di ricalcolare |

### Codici errore backend (da mappare in messaggi utente)

| Codice | HTTP | Messaggio suggerito FE |
|--------|------|------------------------|
| INVALID_IMAGE | 422 | “File non valido. Usa JPEG, PNG o WebP (max 10 MB).” |
| EXTRACTION_FAILED | 422 | “Impossibile estrarre la tabella. Prova con un’immagine più nitida.” |
| INVALID_COLUMNS | 422 | “Colonne non trovate: [lista]. Verifica la selezione.” |
| (validazione Pydantic) | 422 | “Parametri non validi: [dettaglio].” |
| (rete/timeout) | - | “Impossibile contattare il server. Verifica la connessione e riprova.” |

### Raccomandazioni

- Usare un componente o slot per messaggi di errore (es. banner sopra il contenuto).
- Non nascondere il form parametri in caso di errore calculate: l’utente può correggere e ricalcolare.
- In caso di errore extract: nascondere tabella e risultati, mostrare solo upload + messaggio.

---

## 5. Modifiche minime a API e frontend

### Backend (opzionali, nessuna obbligatoria)

| Modifica | Priorità | Motivazione |
|----------|----------|-------------|
| Aggiungere `code` in risposta 422 per validazione Pydantic | Bassa | Uniformità con eccezioni custom; utile per messaggi FE |
| Endpoint `/health` già presente | - | Può essere usato per check connettività prima dell’upload |

**Conclusione:** nessuna modifica backend necessaria per l’MVP. Gli endpoint e gli schemi sono già compatibili.

### Frontend (necessarie)

| Modifica | Dove | Descrizione |
|----------|------|-------------|
| Variabile `VITE_API_BASE_URL` | `.env`, `.env.example` | Base URL backend (default `http://localhost:8000`) |
| Client HTTP | Nuovo file `api/client.ts` o simile | Funzione `extractTable(file)` e `calculateTable(payload)` |
| Sostituire mock in `onUploaded` | HomeView.vue | Chiamata a `extractTable(file)` invece di `setTimeout` + MOCK |
| Sostituire `mockCalculate` in `onCalculate` | HomeView.vue | Chiamata a `calculateTable(...)` invece di funzione locale |
| Stato `loading` per extract | HomeView.vue | Già presente; assicurarsi che copra tutta la richiesta |
| Stato loading per calculate | HomeView.vue | Aggiungere (es. `calculating`) e disabilitare pulsante durante la richiesta |
| Gestione errori | HomeView.vue o componente dedicato | `errorMessage` ref, visualizzazione banner, reset su nuovo upload/calcolo |
| Validazione colonne | ExtractedTableSection / HomeView | Se `selectedColumns.length === 0`: disabilitare Calcola o mostrare avviso |

### Contratto API (riferimento)

**POST /api/extract**
- Request: `multipart/form-data`, campo `file` (immagine)
- Response 200: `{ headers: string[], rows: Record<string, string>[] }`
- Response 422: `{ detail: string, code?: string }`

**POST /api/calculate**
- Request: `application/json`
  ```json
  {
    "table": { "headers": ["..."], "rows": [{ "col": "val" }] },
    "columns": ["Prezzo unitario", "Quantità"],
    "iva_percent": 22,
    "profit_percent": 10
  }
  ```
- Response 200: `{ headers: string[], rows: Record<string, string|number>[] }`
- Response 422: `{ detail: string, code?: string }`

**Nota:** il backend usa `iva_percent` e `profit_percent`; il frontend usa `ivaPercent` e `profitPercent`. Serve mapping camelCase ↔ snake_case nel client API.

---

## 6. Prompt per agenti

### Per frontend-dev

```
Integra il frontend Vue con le API del backend Calcolatore Fatture.

1. Crea un client API (es. src/api/client.ts) che:
   - Usa VITE_API_BASE_URL (default http://localhost:8000)
   - Espone extractTable(file: File) → POST /api/extract
   - Espone calculateTable(table, columns, ivaPercent, profitPercent) → POST /api/calculate
   - Mappa snake_case (backend) ↔ camelCase (frontend) dove necessario
   - Gestisce errori HTTP e restituisce { ok, data?, error? }

2. In HomeView.vue:
   - Sostituisci il mock in onUploaded con la chiamata a extractTable
   - Sostituisci mockCalculate in onCalculate con calculateTable
   - Aggiungi stato errorMessage e visualizzazione errori
   - Aggiungi stato calculating e disabilita pulsante Calcola durante la richiesta
   - Gestisci tutti i casi di errore secondo docs/INTEGRATION_PLAN.md

3. Validazione: se selectedColumns.length === 0, disabilita il pulsante Calcola o mostra avviso.

4. Crea .env.example con VITE_API_BASE_URL=http://localhost:8000
```

### Per backend-dev

```
Nessuna modifica richiesta per l'integrazione base. Gli endpoint e gli schemi sono pronti.

Opzionale: se vuoi uniformare le risposte 422 di validazione Pydantic con le eccezioni custom,
aggiungi un handler che includa "code" nella risposta. Non bloccante per l'MVP.
```

---

## 7. Checklist pre-release

- [ ] Upload foto → tabella estratta funziona con backend reale
- [ ] Calcola → risultati corretti (Netto, Con IVA, Con margine)
- [ ] Messaggi di errore chiari per INVALID_IMAGE, EXTRACTION_FAILED, INVALID_COLUMNS
- [ ] Messaggio di errore per rete/timeout
- [ ] Loading states visibili durante extract e calculate
- [ ] Ricalcolo senza rifare extract
- [ ] Validazione colonne (almeno 1 selezionata)
- [ ] CORS e VITE_API_BASE_URL configurati per dev e (futuro) produzione
