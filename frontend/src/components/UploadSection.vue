<script setup lang="ts">
const emit = defineEmits<{
  uploaded: [file: File]
}>()

function onFileChange(e: Event) {
  const input = e.target as HTMLInputElement
  const file = input.files?.[0]
  if (file) {
    emit('uploaded', file)
  }
  input.value = ''
}
</script>

<template>
  <div
    class="flex min-h-44 cursor-pointer flex-col items-center justify-center rounded-xl border-2 border-dashed border-[#2e303a] bg-primary-secondary p-6 transition-colors hover:border-accent/50 hover:bg-primary-tertiary"
    @click="($refs.fileInput as HTMLInputElement)?.click()"
  >
    <input
      ref="fileInput"
      type="file"
      accept="image/jpeg,image/png,image/webp"
      class="sr-only"
      @change="onFileChange"
    />
    <span class="text-4xl text-gray-500">📷</span>
    <p class="mt-2 text-sm font-medium text-gray-300">
      Carica una foto della fattura
    </p>
    <p class="mt-1 text-xs text-gray-500">
      JPEG, PNG o WebP
    </p>
  </div>
</template>
