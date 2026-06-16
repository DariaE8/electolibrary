<script setup>
import { RouterView } from 'vue-router'
</script>

<template>
  <section class="card">
    <h2>О приложении</h2>
    <p>
      ElectoLibrary — учебный прототип электронной библиотеки.
      Приложение разрабатывается на Vue 3, а серверная часть реализуется на Python FastAPI.
    </p>

    <RouterLink class="text-link" :to="{ name: 'author' }">
      Перейти к информации об авторе
    </RouterLink>

    <RouterView />
  </section>
</template>