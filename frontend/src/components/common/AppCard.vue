<script setup lang="ts">
defineProps<{
  title?: string
}>()
</script>

<template>
  <div class="rounded-xl border border-[#2e303a] bg-primary-secondary overflow-hidden">
    <div v-if="$slots.header || title" class="border-b border-[#2e303a] px-4 py-4 sm:px-5 sm:py-4">
      <slot name="header">
        <h2 v-if="title" class="m-0 text-lg font-semibold text-gray-100">{{ title }}</h2>
      </slot>
    </div>
    <div class="px-4 py-4 sm:px-5 sm:py-5">
      <slot />
    </div>
    <div v-if="$slots.footer" class="border-t border-[#2e303a] px-4 py-4 sm:px-5 sm:py-4">
      <slot name="footer" />
    </div>
  </div>
</template>
