<script setup lang="ts">
const props = withDefaults(
  defineProps<{
    modelValue?: string | number
    type?: 'text' | 'number' | 'email' | 'password'
    label?: string
    placeholder?: string
    disabled?: boolean
    min?: number | string
    max?: number | string
    step?: number | string
  }>(),
  {
    modelValue: '',
    type: 'text',
    label: '',
    placeholder: '',
    disabled: false
  }
)

const emit = defineEmits<{
  'update:modelValue': [value: string | number]
}>()

function onInput(e: Event) {
  const target = e.target as HTMLInputElement
  const val = props.type === 'number' ? (target.valueAsNumber ?? target.value) : target.value
  emit('update:modelValue', val)
}
</script>

<template>
  <div class="flex flex-col gap-2">
    <label
      v-if="label"
      :for="`app-input-${$attrs.id ?? Math.random().toString(36).slice(2)}`"
      class="text-sm font-medium text-gray-300"
    >
      {{ label }}
    </label>
    <input
      :id="`app-input-${$attrs.id ?? 'default'}`"
      :value="modelValue"
      :type="props.type"
      :placeholder="placeholder"
      :disabled="disabled"
      :min="props.min"
      :max="props.max"
      :step="props.step"
      class="min-h-11 rounded-lg border border-[#2e303a] bg-primary-tertiary px-4 py-3 text-gray-100 placeholder-gray-500 transition-colors focus:border-accent focus:outline-none focus:ring-1 focus:ring-accent disabled:cursor-not-allowed disabled:opacity-50"
      @input="onInput"
    />
  </div>
</template>
