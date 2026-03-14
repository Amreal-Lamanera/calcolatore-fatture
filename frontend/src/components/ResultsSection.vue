<script setup lang="ts">
import { computed } from 'vue'
import AppCard from './common/AppCard.vue'
import DataTable from './common/DataTable.vue'
import type { DataTableHeader } from './common/DataTable.vue'

const props = defineProps<{
  headers: string[]
  rows: Record<string, unknown>[]
}>()

const dataTableHeaders = computed<DataTableHeader[]>(() =>
  props.headers.map((h, i) => ({
    key: h,
    label: h,
    align: typeof props.rows[0]?.[h] === 'number' ? ('right' as const) : ('left' as const),
    hiddenBelow: i >= 2 ? ('md' as const) : undefined
  }))
)

const items = computed(() => props.rows)
</script>

<template>
  <AppCard title="Risultati">
    <DataTable :headers="dataTableHeaders" :items="items">
      <template v-for="h in headers" :key="h" #[`cell-${h}`]="{ item }">
        <span v-if="typeof item[h] === 'number'" class="tabular-nums">
          {{ Number.isFinite(item[h] as number) ? (item[h] as number).toFixed(2) : item[h] }}
        </span>
        <span v-else>{{ item[h] }}</span>
      </template>
    </DataTable>
  </AppCard>
</template>
