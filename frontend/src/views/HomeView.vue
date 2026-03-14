<script setup lang="ts">
import { ref, watch } from 'vue'
import UploadSection from '../components/UploadSection.vue'
import ExtractedTableSection from '../components/ExtractedTableSection.vue'
import CalculatorFormSection from '../components/CalculatorFormSection.vue'
import ResultsSection from '../components/ResultsSection.vue'

// Mock extracted data
const MOCK_EXTRACTED = {
  headers: ['Prodotto', 'Prezzo unitario', 'Quantità', 'Totale'],
  rows: [
    { Prodotto: 'Articolo A', 'Prezzo unitario': '10.00', Quantità: '5', Totale: '50.00' },
    { Prodotto: 'Articolo B', 'Prezzo unitario': '25.50', Quantità: '2', Totale: '51.00' },
    { Prodotto: 'Articolo C', 'Prezzo unitario': '8.00', Quantità: '10', Totale: '80.00' }
  ]
}

// Mock results with calculated columns
function mockCalculate(
  rows: Record<string, unknown>[],
  headers: string[],
  ivaPercent: number,
  profitPercent: number
): Record<string, unknown>[] {
  const priceCol = headers.find((h) =>
    /prezzo|unitario|price/i.test(String(h))
  ) ?? headers[1]
  const qtyCol = headers.find((h) =>
    /quantit|qty|quant/i.test(String(h))
  ) ?? headers[2]

  return rows.map((row) => {
    const price = Number.parseFloat(String(row[priceCol] ?? 0)) || 0
    const qty = Number.parseFloat(String(row[qtyCol] ?? 0)) || 1
    const netto = price * qty
    const withIva = netto * (1 + ivaPercent / 100)
    const withProfit = withIva * (1 + profitPercent / 100)
    return {
      ...row,
      Netto: Number(netto.toFixed(2)),
      'Con IVA': Number(withIva.toFixed(2)),
      'Con margine': Number(withProfit.toFixed(2))
    }
  })
}

const extractedData = ref<{ headers: string[]; rows: Record<string, unknown>[] } | null>(null)
const selectedColumns = ref<string[]>([])
const ivaPercent = ref(22)
const profitPercent = ref(10)
const results = ref<Record<string, unknown>[] | null>(null)
const loading = ref(false)

function onUploaded(_file: File) {
  loading.value = true
  setTimeout(() => {
    extractedData.value = {
      headers: [...MOCK_EXTRACTED.headers],
      rows: MOCK_EXTRACTED.rows.map((r) => ({ ...r }))
    }
    selectedColumns.value = [...MOCK_EXTRACTED.headers]
    results.value = null
    loading.value = false
  }, 800)
}

function onColumnsSelected(columns: string[]) {
  selectedColumns.value = columns
}

function onCalculate(payload: { ivaPercent: number; profitPercent: number }) {
  ivaPercent.value = payload.ivaPercent
  profitPercent.value = payload.profitPercent
  if (!extractedData.value) return
  results.value = mockCalculate(
    extractedData.value.rows,
    selectedColumns.value.length ? selectedColumns.value : extractedData.value.headers,
    payload.ivaPercent,
    payload.profitPercent
  )
}

const resultsHeaders = ref<string[]>([])
const resultsRows = ref<Record<string, unknown>[]>([])

function updateResultsDisplay() {
  if (!results.value || results.value.length === 0) {
    resultsHeaders.value = []
    resultsRows.value = []
    return
  }
  resultsHeaders.value = Object.keys(results.value[0]) as string[]
  resultsRows.value = results.value
}

watch(results, updateResultsDisplay, { immediate: true })
</script>

<template>
  <div class="space-y-6">
    <UploadSection @uploaded="onUploaded" />

    <div v-if="loading" class="rounded-xl border border-[#2e303a] bg-primary-secondary px-5 py-8 text-center">
      <p class="text-gray-400">Analisi in corso...</p>
    </div>

    <template v-else-if="extractedData">
      <ExtractedTableSection
        :headers="extractedData.headers"
        :rows="extractedData.rows"
        @columns-selected="onColumnsSelected"
      />
      <CalculatorFormSection
        :iva-percent="ivaPercent"
        :profit-percent="profitPercent"
        @calculate="onCalculate"
      />
      <ResultsSection
        v-if="results && results.length > 0"
        :headers="resultsHeaders"
        :rows="resultsRows"
      />
    </template>
  </div>
</template>
