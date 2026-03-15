# Documento dei requisiti – Calcolatore Fatture

## Stato sviluppo (aggiornato)

| Area | Stato | Note |
|------|-------|------|
| Layout principale | ✅ | MainLayout con header/main/footer |
| AppButton (varianti) | ✅ | primary, secondary, outline, ghost, danger |
| Tema dark | ✅ | Tailwind v4, @theme in style.css |
| PWA | ✅ | vite-plugin-pwa |
| Responsive | ✅ | breakpoint 640, 768, 1024 |
| AppInput, DataTable, AppCard | ✅ | Componenti common completati |
| HomeView (upload, form, risultati) | ✅ | Flusso completo con mock |
| Backend | ✅ | Inizializzato (FastAPI, POST /api/extract, POST /api/calculate, OCR img2table+Tesseract) |
| Integrazione API + gestione errori | ⏳ | Da fare in fase integrazione BE/FE |
| Icone PWA (192x192, 512x512) | ⏳ | Opzionale, manifest usa fallback |

---

## 1. Visione e contesto

- **Progetto interno**: uso limitato, non commerciale
- **Obiettivo**: tool semplice e veloce da sviluppare
- **Priorità**: MVP funzionante in tempi rapidi

---

## 2. Obiettivo dell'applicazione

L'app permette di:

1. Caricare una **foto di una fattura**
2. Estrarre automaticamente la **tabella** con intestazioni e valori
3. **Selezionare le colonne** su cui effettuare i calcoli
4. Inserire **% IVA** e **% guadagno**
5. Ottenere i **valori ricalcolati** (prezzi con nuova IVA e margine)

---

## 3. Flusso utente dettagliato

1. L'utente apre l'app (web o PWA installata)
2. **Upload foto**: carica un'immagine della fattura (da galleria o fotocamera)
3. L'app mostra "Analisi in corso..." durante l'elaborazione
4. Il backend estrae la tabella tramite OCR
5. **Visualizzazione tabella estratta**: intestazioni + righe con checkbox per selezionare le colonne da usare nei calcoli (es. prezzo unitario, quantità)
6. **Form parametri**: l'utente inserisce % IVA e % guadagno
7. Pulsante "Calcola"
8. **Risultati**: tabella con colonne originali + nuove colonne (prezzo netto, +IVA, +margine, totale, ecc.)
9. Possibilità di correggere parametri e ricalcolare
10. (Opzionale) export o copia risultati

---

## 4. Stack tecnico

| Componente | Tecnologia |
|------------|------------|
| Frontend | Vue 3, Vite |
| Backend | Python, FastAPI |
| OCR / estrazione tabelle | img2table |
| Engine OCR | Tesseract (default) o EasyOCR |
| Hosting backend | Render (da confermare) |
| Hosting frontend | Vercel (da confermare) |

---

## 5. Architettura frontend

### Layout principale

- **Un solo layout principale** (es. `MainLayout`, `AppLayout`) che contiene tutta l'app
- Header + area principale (contenuto) + eventuale footer
- Le pagine/views sono montate dentro questo layout

### Struttura componenti

- **Pagine**: composte solo da componenti, nessuna logica di business diretta
- **components/common/**: componenti base riutilizzabili (AppButton, AppInput, DataTable, AppCard, ecc.) con varianti stilistiche e slots
- Ogni parte riutilizzabile diventa un componente con props, slots, emits

### UI/UX

- **Tema**: solo dark mode (nessun light mode)
- **PWA**: manifest e service worker per installabilità su mobile (Add to Home Screen)
- **Responsive**: approccio mobile-first, breakpoint coerenti, touch targets ≥44px
- **Full responsive**: nessun overflow orizzontale, tabelle scrollabili su mobile

---

## 6. Architettura backend

### Endpoint

| Metodo | Path | Descrizione |
|--------|------|-------------|
| POST | `/api/extract` | Riceve immagine, restituisce tabella estratta (headers + rows) |
| POST | `/api/calculate` | Riceve tabella, colonne selezionate, % IVA, % guadagno → restituisce valori ricalcolati |

### Struttura

```
backend/
  api/          # endpoint e dipendenze
  services/     # logica business (OCR, calcoli)
  schemas/      # modelli Pydantic
  core/         # config, eccezioni
  main.py
```

### OCR

- img2table per identificare e estrarre tabelle
- Tesseract (o EasyOCR) per riconoscere il testo
- Lingua: italiano (`ita`) o `ita+eng` per fatture miste

---

## 7. Regole di progetto

### Agenti

| Agente | Ruolo |
|--------|-------|
| product-owner | Analisi, documentazione, spec, prompt. NON scrive codice. Onesto, propone alternative migliori |
| frontend-dev | Senior Vue developer, implementa frontend |
| backend-dev | Senior Python developer, implementa backend |

### Rules

- `.cursor/rules/frontend-vue.mdc`: standard Vue (layout, componenti, PWA, mobile-first)
- `.cursor/rules/backend-python.mdc`: standard Python (struttura, type hints, errori, validazione)

---

## 8. Hosting e deploy

- **Backend**: Render (free tier) – cold start possibile
- **Frontend**: Vercel (free tier)
- Da confermare con lo stakeholder in fase di deploy

---

## 9. Casi limite e vincoli

| Aspetto | Vincolo |
|---------|---------|
| Formati immagine | JPEG, PNG, WebP (come supportato da img2table/OpenCV) |
| Dimensione max file | 10 MB (configurabile via MAX_UPLOAD_SIZE in backend/.env) |
| OCR fallito | Messaggio chiaro all'utente, possibilità di riprovare |
| Tabella non rilevata | Fallback o messaggio esplicito |
| Valori non numerici | Validazione, skip o avviso |
| % IVA / guadagno | Range 0–100, validazione lato backend |

---

## 10. Criteri di successo MVP

| # | Criterio | Stato |
|---|----------|-------|
| 1 | Upload foto e estrazione tabella funzionanti | ✅ FE con mock; BE API pronte, integrazione da fare |
| 2 | Tabella visualizzata con intestazioni e righe | ✅ |
| 3 | Selezione colonne per calcoli tramite UI | ✅ |
| 4 | Form % IVA e % guadagno con validazione | ✅ |
| 5 | Calcolo e visualizzazione dei nuovi valori | ✅ FE con mock; BE API pronte |
| 6 | Layout dark, responsive, mobile-first | ✅ |
| 7 | PWA installabile su mobile | ✅ |
| 8 | Gestione errori (upload fallito, OCR fallito) con messaggi chiari | ⏳ Parziale; completare in fase integrazione |
| 9 | API documentate (OpenAPI) | ✅ `/docs` disponibile |
| 10 | App utilizzabile end-to-end senza blocchi critici | ⏳ Con mock sì; integrazione FE–BE prossimo passo |
