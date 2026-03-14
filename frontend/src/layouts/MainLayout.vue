<script setup lang="ts">
import { RouterView } from 'vue-router'
</script>

<template>
  <div class="flex min-h-svh flex-col">
    <header
      class="flex-shrink-0 border-b border-[#2e303a] bg-primary-secondary px-5 py-4 sm:px-6 sm:py-4 md:px-8 md:py-5"
    >
      <h1 class="m-0 text-xl font-semibold text-gray-100 sm:text-xl md:text-2xl">
        Calcolatore Fatture
      </h1>
    </header>
    <main
      class="min-h-0 flex-1 overflow-x-hidden px-5 py-5 sm:px-6 sm:py-6 md:mx-auto md:max-w-4xl md:px-8 md:py-8 md:w-full"
    >
      <RouterView />
    </main>
    <footer
      class="flex-shrink-0 border-t border-[#2e303a] bg-primary-secondary px-5 py-4"
    >
      <span class="text-sm text-gray-500">
        Calcolatore Fatture – Tool per estrarre e ricalcolare fatture
      </span>
    </footer>
  </div>
</template>
