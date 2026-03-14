# Agenti del progetto Calcolatore Fatture

Questi subagent definiscono i ruoli con cui lavorare sul progetto.

## Come usarli

Chiedi a Cursor di usare l'agente adatto alla task:

- **Product Owner**: `Usa product-owner per [analisi requisiti / documentazione / definire prompt / discutere scelte]`
- **Frontend Dev**: `Usa frontend-dev per [implementare form upload / creare componenti Vue / ...]`
- **Backend Dev**: `Usa backend-dev per [creare endpoint / configurare OCR / ...]`

## Ruoli

| Agente | Ruolo | Scrive codice? |
|--------|-------|----------------|
| product-owner | Analisi, documentazione, spec, prompt | No |
| frontend-dev | Vue 3, UI, integrazione API | Sì (solo FE) |
| backend-dev | FastAPI, OCR, logica calcoli | Sì (solo BE) |
