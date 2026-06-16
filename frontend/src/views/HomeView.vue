<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

function goToCatalog() {
  router.push({ name: 'books' })
}
</script>

<template>
  <section class="hero">
    <div>
      <p class="eyebrow">Электронная библиотека</p>
      <h1>ElectoLibrary</h1>
      <p class="hero-text">
        Мини-приложение для хранения, просмотра, редактирования и бронирования книг.
      </p>

      <button class="primary-button" @click="goToCatalog">
        Перейти в электронный каталог
      </button>
    </div>
  </section>
</template>