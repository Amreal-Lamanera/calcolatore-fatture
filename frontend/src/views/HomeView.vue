<script setup lang="ts">
import { ref, watch, computed } from 'vue'
import UploadSection from '../components/UploadSection.vue'
import ExtractedTableSection from '../components/ExtractedTableSection.vue'
import CalculatorFormSection from '../components/CalculatorFormSection.vue'
import ResultsSection from '../components/ResultsSection.vue'
import { extractTable, calculateTable } from '../api/client'

const extractedData = ref<{ headers: string[]; rows: Record<string, string>[] } | null>(null)
const selectedColumns = ref<string[]>([])
const ivaPercent = ref(22)
const profitPercent = ref(10)
const results = ref<Record<string, string | number>[] | null>(null)
const loading = ref(false)
const calculating = ref(false)
const errorMessage = ref<string | null>(null)

const canCalculate = computed(() => {
  if (!extractedData.value) return false
  return selectedColumns.value.length > 0
})

function clearError() {
  errorMessage.value = null
}

function onUploaded(file: File) {
  clearError()
  loading.value = true
  extractedData.value = null
  results.value = null

  extractTable(file).then((res) => {
    loading.value = false
    if (!res.ok) {
      errorMessage.value = res.error
      return
    }
    extractedData.value = { headers: res.data.headers, rows: res.data.rows }
    selectedColumns.value = [...res.data.headers]
    results.value = null
  })
}

function onColumnsSelected(columns: string[]) {
  selectedColumns.value = columns
}

function onCalculate(payload: { ivaPercent: number; profitPercent: number }) {
  if (!extractedData.value) return
  if (!canCalculate.value) return

  clearError()
  calculating.value = true

  const columns = selectedColumns.value.length
    ? selectedColumns.value
    : extractedData.value.headers

  calculateTable(
    { headers: extractedData.value.headers, rows: extractedData.value.rows },
    columns,
    payload.ivaPercent,
    payload.profitPercent
  ).then((res) => {
    calculating.value = false
    if (!res.ok) {
      errorMessage.value = res.error
      return
    }
    ivaPercent.value = payload.ivaPercent
    profitPercent.value = payload.profitPercent
    results.value = res.data.rows
  })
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
  resultsRows.value = results.value as Record<string, unknown>[]
}

watch(results, updateResultsDisplay, { immediate: true })
</script>

<template>
  <div class="space-y-6">
    <div
      v-if="errorMessage"
      class="rounded-xl border border-danger/50 bg-danger/10 px-5 py-4 text-danger"
      role="alert"
    >
      <p class="font-medium">{{ errorMessage }}</p>
      <p class="mt-1 text-sm opacity-90">
        Puoi caricare un altro file o correggere i parametri e ricalcolare.
      </p>
    </div>

    <UploadSection @uploaded="onUploaded" />

    <div
      v-if="loading"
      class="rounded-xl border border-[#2e303a] bg-primary-secondary px-5 py-8 text-center"
    >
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
        :disabled="calculating || !canCalculate"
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
