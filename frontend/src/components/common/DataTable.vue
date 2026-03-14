<template>
  <div class="w-full overflow-x-auto">
    <div v-if="error" class="p-8 text-center text-danger">
      Errore nel caricamento dati: {{ typeof error === 'object' && error !== null && 'message' in error ? (error as Error).message : error }}
    </div>

    <table v-else class="w-full text-left text-sm text-gray-400">
      <thead class="bg-primary-tertiary text-xs uppercase text-gray-300">
        <tr>
          <th v-if="hasHiddenColumns" class="w-10 px-2 py-3" :class="chevronClass"></th>
          <th
            v-for="header in headers"
            :key="header.key"
            scope="col"
            :class="[
              'whitespace-nowrap px-3 py-3 md:px-6',
              header.align === 'right' ? 'text-right' : header.align === 'center' ? 'text-center' : 'text-left',
              header.class,
              responsiveClass(header)
            ]"
          >
            <slot :name="`header-${header.key}`" :header="header">
              {{ header.label }}
            </slot>
          </th>
        </tr>
      </thead>
      <tbody class="divide-y divide-[#2e303a]">
        <template v-for="(item, index) in items" :key="rowKey && item[rowKey] ? String(item[rowKey]) : index">
          <tr
            class="border-b border-[#2e303a] bg-primary-secondary transition-colors hover:bg-primary-tertiary/80"
            :class="{ 'border-b-0': expandedRows.has(index) }"
          >
            <td v-if="hasHiddenColumns" class="w-10 px-2 py-4" :class="chevronClass">
              <button
                type="button"
                class="rounded-md p-1 text-gray-400 transition-all hover:bg-primary-tertiary hover:text-gray-200"
                :aria-label="expandedRows.has(index) ? 'Chiudi dettagli' : 'Espandi dettagli'"
                @click="toggleRow(index)"
              >
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  viewBox="0 0 20 20"
                  fill="currentColor"
                  class="h-4 w-4 transition-transform duration-200"
                  :class="{ 'rotate-90': expandedRows.has(index) }"
                >
                  <path
                    fill-rule="evenodd"
                    d="M7.21 14.77a.75.75 0 01.02-1.06L11.168 10 7.23 6.29a.75.75 0 111.04-1.08l4.5 4.25a.75.75 0 010 1.06l-4.5 4.25a.75.75 0 01-1.06-.02z"
                    clip-rule="evenodd"
                  />
                </svg>
              </button>
            </td>
            <td
              v-for="header in headers"
              :key="header.key"
              :class="[
                'px-3 py-4 md:px-6',
                header.align === 'right' ? 'text-right' : header.align === 'center' ? 'text-center' : 'text-left',
                responsiveClass(header)
              ]"
            >
              <slot :name="`cell-${header.key}`" :item="item" :index="index">
                {{ item[header.key] }}
              </slot>
            </td>
          </tr>

          <tr
            v-if="hasHiddenColumns && expandedRows.has(index)"
            class="border-b border-[#2e303a] bg-primary-secondary/80"
            :class="chevronClass"
          >
            <td :colspan="headers.length + 1" class="px-4 py-3">
              <div class="flex flex-wrap justify-center gap-8">
                <div
                  v-for="header in hiddenHeaders"
                  :key="header.key"
                  :class="inverseResponsiveClass(header)"
                >
                  <span class="mb-0.5 block text-xs font-semibold uppercase tracking-wide text-gray-500">
                    {{ header.label }}
                  </span>
                  <div class="text-sm font-medium text-gray-200">
                    <slot :name="`cell-${header.key}`" :item="item" :index="index">
                      {{ item[header.key] ?? '—' }}
                    </slot>
                  </div>
                </div>
              </div>
            </td>
          </tr>
        </template>

        <tr v-if="items.length === 0">
          <td :colspan="headers.length + (hasHiddenColumns ? 1 : 0)" class="p-8 text-center text-gray-500">
            <slot name="empty">Nessun dato trovato.</slot>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import type { PropType } from 'vue'

/**
 * DataTable – tabella responsive con colonne espandibili.
 * Su schermi piccoli le colonne con hiddenBelow vengono nascoste
 * e mostrate in riga espandibile (accordion).
 *
 * Slot: header-{key}, cell-{key}, empty
 */
export interface DataTableHeader {
  key: string
  label: string
  align?: 'left' | 'right' | 'center'
  class?: string
  /** Breakpoint sotto cui la colonna viene nascosta: sm, md, lg, xl, 2xl */
  hiddenBelow?: 'sm' | 'md' | 'lg' | 'xl' | '2xl'
}

const props = defineProps({
  headers: {
    type: Array as PropType<DataTableHeader[]>,
    required: true
  },
  items: {
    type: Array as PropType<Record<string, unknown>[]>,
    default: () => []
  },
  loading: Boolean,
  error: [Object, String] as PropType<Error | string | null>,
  rowKey: {
    type: String,
    default: 'id'
  }
})

const expandedRows = ref<Set<number>>(new Set())

function toggleRow(index: number) {
  const next = new Set(expandedRows.value)
  if (next.has(index)) next.delete(index)
  else next.add(index)
  expandedRows.value = next
}

const breakpointMap: Record<string, string> = {
  sm: 'hidden sm:table-cell',
  md: 'hidden md:table-cell',
  lg: 'hidden lg:table-cell',
  xl: 'hidden xl:table-cell',
  '2xl': 'hidden 2xl:table-cell'
}

const inverseClassMap: Record<string, string> = {
  sm: 'block sm:hidden',
  md: 'block md:hidden',
  lg: 'block lg:hidden',
  xl: 'block xl:hidden',
  '2xl': 'block 2xl:hidden'
}

function responsiveClass(header: DataTableHeader): string {
  return header.hiddenBelow ? (breakpointMap[header.hiddenBelow] || '') : ''
}

function inverseResponsiveClass(header: DataTableHeader): string {
  return header.hiddenBelow ? (inverseClassMap[header.hiddenBelow] || '') : ''
}

const chevronClass = computed(() => {
  const breakpoints = props.headers.map((h) => h.hiddenBelow).filter(Boolean) as string[]
  if (breakpoints.includes('2xl')) return '2xl:hidden'
  if (breakpoints.includes('xl')) return 'xl:hidden'
  if (breakpoints.includes('lg')) return 'lg:hidden'
  if (breakpoints.includes('md')) return 'md:hidden'
  if (breakpoints.includes('sm')) return 'sm:hidden'
  return ''
})

const hasHiddenColumns = computed(() => props.headers.some((h) => !!h.hiddenBelow))

const hiddenHeaders = computed(() => props.headers.filter((h) => !!h.hiddenBelow))
</script>
