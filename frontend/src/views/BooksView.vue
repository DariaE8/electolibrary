<script setup>
import { computed, onMounted, ref } from 'vue'

import BookList from '../components/BookList.vue'
import {
  deleteBook,
  getBooks,
  updateBook,
} from '../api/booksApi'

const books = ref([])
const isLoading = ref(false)
const errorMessage = ref('')

const statusFilter = ref('all')
const sortType = ref('date')

const filteredAndSortedBooks = computed(() => {
  let result = [...books.value]

  if (statusFilter.value === 'available') {
    result = result.filter((book) => book.status === 'available')
  }

  if (sortType.value === 'title') {
    result.sort((a, b) => a.title.localeCompare(b.title))
  }

  if (sortType.value === 'date') {
    result.sort((a, b) => new Date(b.added_at) - new Date(a.added_at))
  }

  return result
})

async function loadBooks() {
  isLoading.value = true
  errorMessage.value = ''

  try {
    books.value = await getBooks()
  } catch (error) {
    errorMessage.value = 'Не удалось загрузить книги с сервера.'
  } finally {
    isLoading.value = false
  }
}

async function handleDeleteBook(id) {
  const isConfirmed = confirm('Удалить эту книгу из коллекции?')

  if (!isConfirmed) {
    return
  }

  try {
    await deleteBook(id)
    books.value = books.value.filter((book) => book.id !== id)
  } catch (error) {
    errorMessage.value = 'Не удалось удалить книгу.'
  }
}

async function handleToggleStatus(book) {
  const updatedBook = {
    ...book,
    status: book.status === 'available' ? 'reserved' : 'available',
    reserved: book.status === 'available',
  }

  try {
    const savedBook = await updateBook(book.id, updatedBook)

    books.value = books.value.map((item) =>
      item.id === book.id ? savedBook : item
    )
  } catch (error) {
    errorMessage.value = 'Не удалось изменить статус книги.'
  }
}

async function handleToggleFavorite(book) {
  const updatedBook = {
    ...book,
    favorite: !book.favorite,
  }

  try {
    const savedBook = await updateBook(book.id, updatedBook)

    books.value = books.value.map((item) =>
      item.id === book.id ? savedBook : item
    )
  } catch (error) {
    errorMessage.value = 'Не удалось изменить список любимых книг.'
  }
}

async function handleReserveBook(book) {
  const updatedBook = {
    ...book,
    reserved: true,
    status: 'reserved',
  }

  try {
    const savedBook = await updateBook(book.id, updatedBook)

    books.value = books.value.map((item) =>
      item.id === book.id ? savedBook : item
    )
  } catch (error) {
    errorMessage.value = 'Не удалось забронировать книгу.'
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
        <h2>Список книг</h2>
        <p>
          Каталог загружается с backend-сервера FastAPI и хранится в SQLite.
        </p>
      </div>

      <RouterLink class="primary-link" :to="{ name: 'book-new' }">
        Добавить книгу
      </RouterLink>
    </div>

    <div class="filters">
      <label>
        Фильтр по статусу
        <select v-model="statusFilter">
          <option value="all">Все</option>
          <option value="available">В наличии</option>
        </select>
      </label>

      <label>
        Сортировка
        <select v-model="sortType">
          <option value="date">По дате добавления</option>
          <option value="title">По алфавиту</option>
        </select>
      </label>
    </div>

    <p v-if="isLoading" class="info-message">
      Загрузка книг...
    </p>

    <p v-else-if="errorMessage" class="error-message">
      {{ errorMessage }}
    </p>

    <p v-else-if="filteredAndSortedBooks.length === 0" class="info-message">
      Книг по выбранному фильтру пока нет.
    </p>

    <BookList
      v-else
      :books="filteredAndSortedBooks"
      @delete-book="handleDeleteBook"
      @toggle-status="handleToggleStatus"
      @toggle-favorite="handleToggleFavorite"
      @reserve-book="handleReserveBook"
    />
  </section>
</template>