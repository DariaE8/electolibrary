<template>
  <header class="header">
    <RouterLink class="logo" :to="{ name: 'home' }">
      ElectoLibrary
    </RouterLink>

    <nav class="nav">
      <RouterLink :to="{ name: 'home' }">Главная</RouterLink>
      <RouterLink :to="{ name: 'books' }">Каталог</RouterLink>
      <RouterLink :to="{ name: 'collections' }">Подборки</RouterLink>
      <RouterLink :to="{ name: 'about' }">О проекте</RouterLink>
    </nav>
  </header>
</template>