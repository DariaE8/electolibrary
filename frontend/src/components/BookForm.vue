<script setup>
import { computed, reactive, ref, watch } from 'vue'

const props = defineProps({
  initialBook: {
    type: Object,
    default: null,
  },
  submitText: {
    type: String,
    default: 'Сохранить',
  },
})

const emit = defineEmits(['submit-form'])

const publishers = [
  'Азбука',
  'Эксмо',
  'AST',
  'Росмэн',
  'Просвещение',
  'МИФ',
]

const categories = ['0+', '6+', '12+', '16+', '18+']

const form = reactive({
  title: '',
  author: '',
  description: '',
  publisher: 'Азбука',
  year: new Date().getFullYear(),
  category: '12+',
  status: 'available',
  favorite: false,
  reserved: false,
  cover_url: '',
})

const errors = ref({})
const fileName = ref('')

const coverPreview = computed(() => form.cover_url)

function fillForm(book) {
  if (!book) {
    return
  }

  form.title = book.title || ''
  form.author = book.author || ''
  form.description = book.description || ''
  form.publisher = book.publisher || 'Азбука'
  form.year = book.year || new Date().getFullYear()
  form.category = book.category || '12+'
  form.status = book.status || 'available'
  form.favorite = Boolean(book.favorite)
  form.reserved = Boolean(book.reserved)
  form.cover_url = book.cover_url || ''
}

watch(
  () => props.initialBook,
  (book) => {
    fillForm(book)
  },
  { immediate: true }
)

function validateForm() {
  const newErrors = {}

  if (!form.title || form.title.length < 2) {
    newErrors.title = 'Введите название книги, минимум 2 символа.'
  }

  if (!form.author || form.author.length < 2) {
    newErrors.author = 'Введите автора, минимум 2 символа.'
  }

  if (!form.description || form.description.length < 10) {
    newErrors.description = 'Описание должно быть не короче 10 символов.'
  }

  if (!form.publisher) {
    newErrors.publisher = 'Выберите издательство.'
  }

  if (!form.year || form.year < 1000 || form.year > new Date().getFullYear()) {
    newErrors.year = 'Введите корректный год издания.'
  }

  if (!form.category) {
    newErrors.category = 'Выберите возрастную категорию.'
  }

  errors.value = newErrors

  return Object.keys(newErrors).length === 0
}

function handleCoverChange(event) {
  const file = event.target.files[0]

  if (!file) {
    return
  }

  if (file.type !== 'image/jpeg') {
    errors.value = {
      ...errors.value,
      cover: 'Можно загрузить только JPG-файл.',
    }
    event.target.value = ''
    return
  }

  fileName.value = file.name

  const reader = new FileReader()

  reader.onload = () => {
    form.cover_url = reader.result
    const { cover, ...restErrors } = errors.value
    errors.value = restErrors
  }

  reader.readAsDataURL(file)
}

function handleSubmit() {
  if (!validateForm()) {
    return
  }

  emit('submit-form', {
    title: form.title,
    author: form.author,
    description: form.description,
    publisher: form.publisher,
    year: form.year,
    category: form.category,
    status: form.status,
    favorite: form.favorite,
    reserved: form.reserved,
    cover_url: form.cover_url,
  })
}
</script>

<template>
  <form class="book-form" @submit.prevent="handleSubmit">
    <div class="form-grid">
      <label class="form-field">
        Заголовок
        <input
          v-model.trim="form.title"
          type="text"
          placeholder="Например: Мастер и Маргарита"
        >
        <span v-if="errors.title" class="field-error">
          {{ errors.title }}
        </span>
      </label>

      <label class="form-field">
        Автор
        <input
          v-model.trim="form.author"
          type="text"
          placeholder="Например: Михаил Булгаков"
        >
        <span v-if="errors.author" class="field-error">
          {{ errors.author }}
        </span>
      </label>

      <label class="form-field">
        Год издания
        <input
          v-model.number="form.year"
          type="number"
          min="1000"
          :max="new Date().getFullYear()"
        >
        <span v-if="errors.year" class="field-error">
          {{ errors.year }}
        </span>
      </label>

      <label class="form-field">
        Издательство
        <select v-model="form.publisher">
          <option
            v-for="publisher in publishers"
            :key="publisher"
            :value="publisher"
          >
            {{ publisher }}
          </option>
        </select>
        <span v-if="errors.publisher" class="field-error">
          {{ errors.publisher }}
        </span>
      </label>
    </div>

    <label class="form-field">
      Описание
      <textarea
        v-model.trim="form.description"
        rows="5"
        placeholder="Краткое описание книги"
      />
      <span v-if="errors.description" class="field-error">
        {{ errors.description }}
      </span>
    </label>

    <fieldset class="form-fieldset">
      <legend>Категория / возрастной рейтинг</legend>

      <label
        v-for="category in categories"
        :key="category"
        class="radio-field"
      >
        <input
          v-model="form.category"
          type="radio"
          :value="category"
        >
        {{ category }}
      </label>

      <span v-if="errors.category" class="field-error">
        {{ errors.category }}
      </span>
    </fieldset>

    <label class="form-field">
      Обложка книги, JPG
      <input
        type="file"
        accept=".jpg,.jpeg,image/jpeg"
        @change="handleCoverChange"
      >
      <span v-if="fileName" class="file-name">
        Выбран файл: {{ fileName }}
      </span>
      <span v-if="errors.cover" class="field-error">
        {{ errors.cover }}
      </span>
    </label>

    <div v-if="coverPreview" class="cover-preview">
      <img :src="coverPreview" alt="Предпросмотр обложки">
    </div>

    <div class="form-actions">
      <button class="primary-button" type="submit">
        {{ submitText }}
      </button>

      <RouterLink class="secondary-button" :to="{ name: 'books' }">
        Отмена
      </RouterLink>
    </div>
  </form>
</template>