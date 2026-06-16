<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

import BookForm from '../components/BookForm.vue'
import { createBook } from '../api/booksApi'

const router = useRouter()

const errorMessage = ref('')
const isSaving = ref(false)

async function handleCreateBook(book) {
  isSaving.value = true
  errorMessage.value = ''

  try {
    await createBook(book)
    router.push({ name: 'books' })
  } catch (error) {
    errorMessage.value = 'Не удалось создать книгу.'
  } finally {
    isSaving.value = false
  }
}
</script>

<template>
  <section class="card">
    <h2>Добавление книги</h2>
    <p>
      Заполните bibliographic данные книги и добавьте её в электронный каталог.
    </p>

    <p v-if="errorMessage" class="error-message">
      {{ errorMessage }}
    </p>

    <p v-if="isSaving" class="info-message">
      Сохраняем книгу...
    </p>

    <BookForm
      submit-text="Добавить книгу"
      @submit-form="handleCreateBook"
    />
  </section>
</template>