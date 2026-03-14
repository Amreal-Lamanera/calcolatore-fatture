# Prompt: Inizializzazione Frontend

Usa l'agente **frontend-dev** e incolla questo prompt.

---

## Inizializza il frontend del progetto Calcolatore Fatture

Riferimenti: `docs/REQUIREMENTS.md` e `.cursor/rules/frontend-vue.mdc`. Segui i requisiti e le rules del progetto.

### Cosa creare

1. **Progetto Vue 3 + Vite** nella cartella `frontend/`
   - Usa `npm create vite@latest` (o equivalente) con template Vue + TypeScript
   - La cartella di output deve essere `frontend/`

2. **MainLayout** (layout principale)
   - Componente che contiene tutta l'app: header + main (slot/outlet per contenuto) + footer
   - Tema dark: usa CSS variables (--bg-primary, --text-primary, ecc.)
   - Responsive, mobile-first

3. **components/common/** con componenti base:
   - `AppButton.vue` – varianti: primary, secondary, outline, ghost, danger
   - `AppInput.vue` – varianti base
   - `AppTable.vue` – per visualizzare tabelle, con slot per celle custom
   - `AppCard.vue` – contenitore con slot header/body/footer
   - Ogni componente: props, slots, emits dichiarati

4. **Pagina principale** (Home)
   - Contenuta nel MainLayout
   - Composta SOLO da componenti (nessuna logica diretta in pagina):
     - Area upload foto
     - Area tabella estratta (con checkbox per selezionare colonne) – visibile dopo estrazione
     - Form % IVA e % guadagno
     - Area risultati – visibile dopo calcolo
   - Struttura pronta per ricevere dati da API (props/events)

5. **Routing**
   - Vue Router con route base che mostra la pagina Home dentro MainLayout

6. **PWA**
   - `vite-plugin-pwa` configurato
   - Manifest: name, short_name, description, icons, start_url
   - App installabile su mobile (Add to Home Screen)

7. **Stili**
   - Tema dark only
   - Mobile-first, breakpoint coerenti (640, 768, 1024)
   - Touch targets ≥44px
   - Tabelle scrollabili su mobile

### Note

- Composition API con `<script setup>`
- TypeScript per props e tipi
- Naming: PascalCase componenti, camelCase props/emits
- L'integrazione con le API (chiamate reali) può essere mockata/stub per ora, ma la struttura deve essere pronta
