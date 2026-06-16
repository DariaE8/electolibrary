<template>
  <section class="card">
    <h2>404</h2>
    <p>Такой страницы не существует.</p>

    <RouterLink class="primary-link" :to="{ name: 'home' }">
      Вернуться на главную
    </RouterLink>
  </section>
</template>