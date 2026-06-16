<script setup>
import BookItem from './BookItem.vue'

defineProps({
  books: {
    type: Array,
    required: true,
  },
})

defineEmits(['delete-book', 'toggle-status', 'toggle-favorite', 'reserve-book'])
</script>

<template>
  <div class="book-list">
    <BookItem
      v-for="book in books"
      :key="book.id"
      :book="book"
      @delete-book="$emit('delete-book', $event)"
      @toggle-status="$emit('toggle-status', $event)"
      @toggle-favorite="$emit('toggle-favorite', $event)"
      @reserve-book="$emit('reserve-book', $event)"
    />
  </div>
</template>