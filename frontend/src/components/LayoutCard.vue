<script setup>
import { computed } from 'vue'

const props = defineProps({
  title: {
    type: String,
    default: '',
  },
  subtitle: {
    type: String,
    default: '',
  },
  items: {
    type: Array,
    default: () => [],
  },
})

const count = computed(() => props.items.length)
</script>

<template>
  <article class="layout-card">
    <header class="layout-card-header">
      <slot
        name="header"
        :title="title"
        :subtitle="subtitle"
        :count="count"
      >
        <div>
          <h3>{{ title }}</h3>
          <p v-if="subtitle">{{ subtitle }}</p>
        </div>
      </slot>
    </header>

    <div class="layout-card-body">
      <slot>
        <p>Содержимое карточки не передано.</p>
      </slot>
    </div>

    <footer class="layout-card-footer">
      <slot
        name="footer"
        :items="items"
        :count="count"
      >
        <span>Книг в подборке: {{ count }}</span>
      </slot>
    </footer>
  </article>
</template>