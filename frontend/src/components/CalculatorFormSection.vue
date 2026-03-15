<script setup lang="ts">
import { ref, watch } from 'vue'
import AppCard from './common/AppCard.vue'
import AppInput from './common/AppInput.vue'
import AppButton from './common/AppButton.vue'

const props = defineProps<{
  ivaPercent?: number
  profitPercent?: number
  disabled?: boolean
}>()

const emit = defineEmits<{
  calculate: [payload: { ivaPercent: number; profitPercent: number }]
}>()

const iva = ref(String(props.ivaPercent ?? 22))
const profit = ref(String(props.profitPercent ?? 10))

watch(
  () => [props.ivaPercent, props.profitPercent],
  ([ivaVal, profitVal]) => {
    iva.value = String(ivaVal ?? 22)
    profit.value = String(profitVal ?? 10)
  }
)

function onSubmit() {
  const ivaNum = Number.parseFloat(iva.value) || 0
  const profitNum = Number.parseFloat(profit.value) || 0
  emit('calculate', { ivaPercent: ivaNum, profitPercent: profitNum })
}
</script>

<template>
  <AppCard title="Parametri di calcolo">
    <form class="flex flex-col gap-4 sm:flex-row sm:items-end sm:gap-6" @submit.prevent="onSubmit">
      <div class="min-w-0 flex-1">
        <AppInput
          v-model="iva"
          type="number"
          label="% IVA"
          placeholder="22"
          :min="0"
          :max="100"
          :step="0.01"
        />
      </div>
      <div class="min-w-0 flex-1">
        <AppInput
          v-model="profit"
          type="number"
          label="% Guadagno"
          placeholder="10"
          :min="0"
          :max="100"
          :step="0.01"
        />
      </div>
      <div class="flex-shrink-0">
        <AppButton type="submit" :disabled="disabled">
        {{ disabled ? 'Calcolo in corso...' : 'Calcola' }}
      </AppButton>
      </div>
    </form>
  </AppCard>
</template>
