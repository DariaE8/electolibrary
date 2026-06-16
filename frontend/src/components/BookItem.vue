<script setup>
defineProps({
  book: {
    type: Object,
    required: true,
  },
})

defineEmits(['delete-book', 'toggle-status', 'toggle-favorite', 'reserve-book'])
</script>

<template>
  <article class="book-item">
    <div class="book-cover">
    <img
        v-if="book.cover_url"
        :src="book.cover_url"
        :alt="`Обложка книги ${book.title}`"
    >
    <span v-else>📚</span>
    </div>

    <div class="book-content">
      <div class="book-title-row">
        <h3>{{ book.title }}</h3>

        <button
          class="icon-button"
          type="button"
          :title="book.favorite ? 'Убрать из любимого' : 'Добавить в любимое'"
          @click="$emit('toggle-favorite', book)"
        >
          {{ book.favorite ? '♥' : '♡' }}
        </button>
      </div>

      <p class="book-author">{{ book.author }}</p>

      <p class="book-description">
        {{ book.description || 'Описание отсутствует.' }}
      </p>

      <dl class="book-meta">
        <div>
          <dt>Издательство</dt>
          <dd>{{ book.publisher || 'Не указано' }}</dd>
        </div>

        <div>
          <dt>Год</dt>
          <dd>{{ book.year || '—' }}</dd>
        </div>

        <div>
          <dt>Категория</dt>
          <dd>{{ book.category }}</dd>
        </div>

        <div>
          <dt>Статус</dt>
          <dd>
            <span
              class="status"
              :class="book.status === 'available' ? 'status-available' : 'status-reserved'"
            >
              {{ book.status === 'available' ? 'В наличии' : 'Забронирована' }}
            </span>
          </dd>
        </div>
      </dl>

      <div class="book-actions">
        <RouterLink
          class="secondary-button"
          :to="{ name: 'book-edit', params: { id: book.id } }"
        >
          Редактировать
        </RouterLink>

        <button
          class="secondary-button"
          type="button"
          @click="$emit('toggle-status', book)"
        >
          Изменить статус
        </button>

        <button
          class="secondary-button"
          type="button"
          :disabled="book.reserved"
          @click="$emit('reserve-book', book)"
        >
          {{ book.reserved ? 'Уже забронирована' : 'Забронировать' }}
        </button>

        <button
          class="danger-button"
          type="button"
          @click="$emit('delete-book', book.id)"
        >
          Удалить
        </button>
      </div>
    </div>
  </article>
</template>