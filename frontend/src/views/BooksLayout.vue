<script setup>
import { RouterView } from 'vue-router'
</script>

<template>
  <section>
    <div class="page-heading">
      <p class="eyebrow">Каталог</p>
      <h1>Электронный каталог книг</h1>
      <p>
        Здесь будет список книг, фильтрация, сортировка, создание, редактирование и удаление.
      </p>
    </div>

    <div class="tabs">
      <RouterLink :to="{ name: 'books' }">Все книги</RouterLink>
      <RouterLink :to="{ name: 'book-new' }">Добавить книгу</RouterLink>
      <RouterLink :to="{ name: 'collections' }">Подборки</RouterLink>
    </div>

    <RouterView />
  </section>
</template>