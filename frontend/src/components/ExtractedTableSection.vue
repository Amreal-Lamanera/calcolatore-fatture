<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import AppCard from './common/AppCard.vue'
import DataTable from './common/DataTable.vue'
import type { DataTableHeader } from './common/DataTable.vue'

const props = defineProps<{
  headers: string[]
  rows: Record<string, unknown>[]
}>()

const emit = defineEmits<{
  'columns-selected': [columns: string[]]
}>()

const dataTableHeaders = computed<DataTableHeader[]>(() =>
  props.headers.map((h, i) => ({
    key: h,
    label: h,
    // Nasconde colonne dalla 3ª in poi su schermi < md (responsive)
    hiddenBelow: i >= 2 ? 'md' as const : undefined
  }))
)

const items = computed(() => props.rows)

const selectedColumns = ref<Set<string>>(new Set())

watch(
  () => props.headers,
  (headers) => {
    selectedColumns.value = new Set(headers)
    emit('columns-selected', headers)
  },
  { immediate: true }
)

function toggleColumn(header: string) {
  const next = new Set(selectedColumns.value)
  if (next.has(header)) next.delete(header)
  else next.add(header)
  selectedColumns.value = next
  emit('columns-selected', Array.from(next))
}

function toggleAll(checked: boolean) {
  selectedColumns.value = checked ? new Set(props.headers) : new Set()
  emit('columns-selected', Array.from(selectedColumns.value))
}
</script>

<template>
  <AppCard title="Tabella estratta">
    <template #header>
      <div class="flex items-center gap-2">
        <label class="flex cursor-pointer items-center gap-2 text-sm text-gray-300">
          <input
            type="checkbox"
            :checked="selectedColumns.size === headers.length"
            :indeterminate="selectedColumns.size > 0 && selectedColumns.size < headers.length"
            class="h-5 min-w-5 rounded border-[#2e303a] bg-primary-tertiary text-accent focus:ring-accent"
            @change="toggleAll(($event.target as HTMLInputElement).checked)"
          />
          Seleziona colonne per il calcolo
        </label>
      </div>
    </template>
    <DataTable :headers="dataTableHeaders" :items="items">
      <template v-for="h in headers" :key="h" #[`header-${h}`]>
        <label class="flex cursor-pointer items-center gap-2">
          <input
            type="checkbox"
            :checked="selectedColumns.has(h)"
            class="h-4 min-w-4 rounded border-[#2e303a] bg-primary-tertiary text-accent focus:ring-accent"
            @change="toggleColumn(h)"
          />
          <span class="text-sm font-medium text-gray-300">{{ h }}</span>
        </label>
      </template>
    </DataTable>
  </AppCard>
</template>
