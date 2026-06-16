<script setup>
import { computed, onMounted, ref } from 'vue'

import LayoutCard from '../components/LayoutCard.vue'
import { getBooks } from '../api/booksApi'

const books = ref([])
const isLoading = ref(false)
const errorMessage = ref('')

const favoriteBooks = computed(() =>
  books.value.filter((book) => book.favorite)
)

const availableBooks = computed(() =>
  books.value.filter((book) => book.status === 'available')
)

const teenBooks = computed(() =>
  books.value.filter((book) => book.category === '12+' || book.category === '16+')
)

const recentBooks = computed(() =>
  [...books.value]
    .sort((a, b) => new Date(b.added_at) - new Date(a.added_at))
    .slice(0, 3)
)

const collections = computed(() => [
  {
    id: 1,
    title: 'Любимые книги',
    subtitle: 'Книги, отмеченные сердечком в электронном каталоге.',
    books: favoriteBooks.value,
  },
  {
    id: 2,
    title: 'В наличии',
    subtitle: 'Книги, которые сейчас доступны для бронирования.',
    books: availableBooks.value,
  },
  {
    id: 3,
    title: '12+ и 16+',
    subtitle: 'Подборка книг для подростков и взрослых читателей.',
    books: teenBooks.value,
  },
  {
    id: 4,
    title: 'Недавно добавленные',
    subtitle: 'Последние книги, добавленные в библиотеку.',
    books: recentBooks.value,
  },
])

async function loadBooks() {
  isLoading.value = true
  errorMessage.value = ''

  try {
    books.value = await getBooks()
  } catch (error) {
    errorMessage.value = 'Не удалось загрузить подборки книг.'
  } finally {
    isLoading.value = false
  }
}

onMounted(() => {
  loadBooks()
})
</script>

<template>
  <section class="card">
    <div class="section-header">
      <div>
        <h2>Подборки книг</h2>
        <p>
          На этой странице книги автоматически собираются в подборки по статусу,
          возрастной категории, избранному и дате добавления.
        </p>
      </div>
    </div>

    <p v-if="isLoading" class="info-message">
      Загружаем подборки...
    </p>

    <p v-else-if="errorMessage" class="error-message">
      {{ errorMessage }}
    </p>

    <div v-else class="collections-grid">
      <LayoutCard
        v-for="collection in collections"
        :key="collection.id"
        :title="collection.title"
        :subtitle="collection.subtitle"
        :items="collection.books"
      >
        <template #header="{ title, subtitle, count }">
          <div>
            <p class="eyebrow">Подборка</p>
            <h3>{{ title }}</h3>
            <p>{{ subtitle }}</p>
            <strong>Всего книг: {{ count }}</strong>
          </div>
        </template>

        <ul v-if="collection.books.length > 0" class="collection-list">
          <li
            v-for="book in collection.books"
            :key="book.id"
          >
            <span>{{ book.title }}</span>
            <small>{{ book.author }}</small>
          </li>
        </ul>

        <p v-else class="info-message">
          В этой подборке пока нет книг.
        </p>

        <template #footer="{ count }">
          <RouterLink
            v-if="count > 0"
            class="text-link"
            :to="{ name: 'books' }"
          >
            Смотреть в каталоге
          </RouterLink>

          <span v-else>
            Добавьте или отметьте книги в каталоге.
          </span>
        </template>
      </LayoutCard>
    </div>
  </section>
</template>