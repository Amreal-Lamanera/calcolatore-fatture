<script setup lang="ts">
export type ButtonVariant = 'primary' | 'secondary' | 'outline' | 'ghost' | 'danger'

const props = withDefaults(
  defineProps<{
    variant?: ButtonVariant
    type?: 'button' | 'submit' | 'reset'
    disabled?: boolean
  }>(),
  {
    variant: 'primary',
    type: 'button',
    disabled: false
  }
)

defineEmits<{
  click: [event: MouseEvent]
}>()

const variantClasses: Record<ButtonVariant, string> = {
  primary:
    'bg-accent border-accent text-white hover:bg-accent-hover hover:border-accent-hover',
  secondary:
    'bg-primary-tertiary border-[#2e303a] text-gray-100 hover:bg-[#2e303a]',
  outline:
    'border-accent bg-transparent text-accent hover:bg-accent/15',
  ghost:
    'border-transparent bg-transparent text-gray-100 hover:bg-primary-tertiary',
  danger:
    'bg-danger border-danger text-white hover:bg-danger-hover hover:border-danger-hover'
}
</script>

<template>
  <button
    :type="props.type"
    :disabled="props.disabled"
    :class="[
      'inline-flex min-h-11 min-w-11 cursor-pointer items-center justify-center rounded-lg border px-5 py-3 text-base font-medium transition-colors',
      variantClasses[props.variant],
      props.disabled && 'cursor-not-allowed opacity-50'
    ]"
    @click="$emit('click', $event)"
  >
    <slot />
  </button>
</template>
