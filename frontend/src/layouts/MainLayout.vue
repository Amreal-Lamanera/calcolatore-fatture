<template>
    <div class="flex min-h-svh flex-col">
        <header
            class="flex-shrink-0 border-b border-[#2e303a] bg-primary-secondary px-5 py-4 sm:px-6 sm:py-4 md:px-8 md:py-5">
            <h1 class="m-0 text-xl font-semibold text-gray-100 sm:text-xl md:text-2xl">
                Calcolatore Fatture
            </h1>
        </header>
        <main
            class="min-h-0 flex-1 overflow-x-hidden px-5 py-5 sm:px-6 sm:py-6 md:mx-auto md:max-w-4xl md:px-8 md:py-8 md:w-full">
            <RouterView />
        </main>
        <footer class="flex-shrink-0 border-t border-[#2e303a] bg-primary-secondary px-5 py-4">
            <div class="text-xs md:text-sm text-gray-500 copy text-center lg:p-0">
                <p>
                    Calcolatore Fatture – Tool per estrarre e ricalcolare fatture. Copyright &copy; {{ getCopyDate() }}
                    Francesco Pieraccini, all Rights Reserved.
                </p>
                <div class="flex items-center justify-center gap-2">
                    Sviluppato da
                    <a title="Visita francescopieraccini.it" class="flex flex-col items-center"
                        href="https://www.francescopieraccini.it/" id="logo-link"
                        aria-label="Home Page di francescopieraccini.it">
                        <img class="block" src="https://www.francescopieraccini.it/my_site/src/img/loghi/light-blue.svg"
                            alt="Logo" id="logo-img">
                        <small id="nome_logo">Francesco Pieraccini</small>
                    </a>
                </div>
            </div>
        </footer>
    </div>
</template>

<script setup lang="ts">
import { RouterView } from 'vue-router'

const getCopyDate = () => {
    const deployDate = 2026;
    const actYear = new Date().getFullYear();

    if (deployDate === actYear) {
        return deployDate;
    } else {
        return deployDate + ' - ' + actYear;
    }
}
</script>

<style scoped>
.custom {
    width: 1.5rem;
    height: 1.5rem;
}

#logo-img {
    width: 2.5rem;
    height: 2.5rem;
    font-size: 1rem;
}

small {
    font-size: 0.5rem;
}

#logo-link:hover {
    transform: scale(1.3);
    text-decoration: underline;
}

#nome_logo {
    font-family: 'Forced Square', sans-serif;
}
</style>