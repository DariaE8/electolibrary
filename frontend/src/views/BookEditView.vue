<script setup>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'

import BookForm from '../components/BookForm.vue'
import { getBookById, updateBook } from '../api/booksApi'

const props = defineProps({
  id: {
    type: String,
    required: true,
  },
})

const router = useRouter()

const book = ref(null)
const isLoading = ref(false)
const isSaving = ref(false)
const errorMessage = ref('')

async function loadBook() {
  isLoading.value = true
  errorMessage.value = ''

  try {
    book.value = await getBookById(props.id)
  } catch (error) {
    errorMessage.value = 'Не удалось загрузить данные книги.'
  } finally {
    isLoading.value = false
  }
}

async function handleUpdateBook(updatedBook) {
  isSaving.value = true
  errorMessage.value = ''

  try {
    await updateBook(props.id, updatedBook)
    router.push({ name: 'books' })
  } catch (error) {
    errorMessage.value = 'Не удалось сохранить изменения.'
  } finally {
    isSaving.value = false
  }
}

onMounted(() => {
  loadBook()
})
</script>

<template>
  <section class="card">
    <h2>Редактирование книги</h2>

    <p v-if="isLoading" class="info-message">
      Загружаем книгу...
    </p>

    <p v-else-if="errorMessage" class="error-message">
      {{ errorMessage }}
    </p>

    <p v-if="isSaving" class="info-message">
      Сохраняем изменения...
    </p>

    <BookForm
      v-if="book"
      :initial-book="book"
      submit-text="Сохранить изменения"
      @submit-form="handleUpdateBook"
    />
  </section>
</template>