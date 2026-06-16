import { createRouter, createWebHistory } from 'vue-router'

import HomeView from '../views/HomeView.vue'
import BooksLayout from '../views/BooksLayout.vue'
import BooksView from '../views/BooksView.vue'
import BookNewView from '../views/BookNewView.vue'
import BookEditView from '../views/BookEditView.vue'
import CollectionsView from '../views/CollectionsView.vue'
import AboutView from '../views/AboutView.vue'
import AuthorView from '../views/AuthorView.vue'
import NotFoundView from '../views/NotFoundView.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    component: HomeView,
  },
  {
    path: '/books',
    component: BooksLayout,
    children: [
      {
        path: '',
        name: 'books',
        component: BooksView,
      },
      {
        path: 'new',
        name: 'book-new',
        component: BookNewView,
      },
      {
        path: ':id/edit',
        name: 'book-edit',
        component: BookEditView,
        props: true,
      },
      {
        path: 'collections',
        name: 'collections',
        component: CollectionsView,
      },
    ],
  },
  {
    path: '/about',
    name: 'about',
    component: AboutView,
    children: [
      {
        path: 'author',
        name: 'author',
        component: AuthorView,
      },
    ],
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: NotFoundView,
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router