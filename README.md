# Отчёт по практическому заданию

## Разработка SPA-приложения «Электронная библиотека» на Vue 3 и Python FastAPI

## 1. Титульная часть

**Автор:** Дарья Ежелева, Агаларова Айсел
**Группа:** P3269
**Дата:** 17.06.2026
**Название работы:** Создание frontend-составляющей и backend-составляющей приложения электронной библиотеки
**Название проекта:** ElectoLibrary

**Ссылка на репозиторий:**
https://github.com/DariaE8/electolibrary.git

---

## 2. Цель работы

Цель работы — разработать мини-приложение электронной библиотеки в формате SPA-приложения с использованием Vue 3 для клиентской части и Python FastAPI для серверной части.

В ходе выполнения работы осваивались:

* создание frontend-проекта через Vite;
* работа с компонентами Vue 3;
* использование директив `v-for`, `v-if`, `v-model`;
* работа с props и событиями между компонентами;
* настройка Vue Router;
* создание форм с валидацией;
* взаимодействие frontend с backend через API;
* создание CRUD-сервера на FastAPI;
* хранение данных в SQLite;
* сборка frontend-приложения;
* запуск проекта через Docker Compose.

---

## 3. Реализованный функционал

В проекте реализовано SPA-приложение **ElectoLibrary**, предназначенное для работы с электронным каталогом книг.

### 3.1. Реализованные страницы

В приложении созданы следующие страницы:

* `/` — главная страница приложения;
* `/books` — электронный каталог книг;
* `/books/new` — страница создания новой книги;
* `/books/:id/edit` — страница редактирования книги;
* `/books/collections` — страница тематических подборок;
* `/about` — страница о приложении;
* `/about/author` — вложенная страница об авторе;
* `/:pathMatch(.*)*` — страница 404.

### 3.2. Реализованные компоненты

В проекте созданы следующие Vue-компоненты:

* `AppHeader.vue` — верхнее меню приложения;
* `AppFooter.vue` — нижняя панель приложения;
* `BookList.vue` — компонент списка книг;
* `BookItem.vue` — компонент одной книги;
* `BookForm.vue` — форма создания и редактирования книги;
* `LayoutCard.vue` — переиспользуемый компонент карточки со слотами.

### 3.3. Работа со списком книг

На странице `/books` реализовано:

* отображение списка книг через `v-for`;
* условный рендеринг через `v-if`;
* фильтрация книг по статусу;
* сортировка книг по дате добавления;
* сортировка книг по алфавиту;
* удаление книги;
* изменение статуса книги;
* бронирование книги;
* добавление книги в список любимых.

### 3.4. Формы создания и редактирования

На страницах `/books/new` и `/books/:id/edit` используется общий компонент `BookForm.vue`.

В форме реализованы поля:

* заголовок книги;
* автор;
* описание;
* год издания;
* издательство;
* возрастная категория;
* загрузка обложки в формате JPG.

В форме используются:

* `v-model.trim` для текстовых полей;
* `v-model.number` для года издания;
* `select` для выбора издательства;
* `radio` для выбора возрастной категории;
* валидация перед отправкой формы;
* отправка данных на сервер.

### 3.5. Использование computed и watch

В проекте используется `computed` для фильтрации и сортировки книг.

Пример использования:

```js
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
```

Также используется `watch` в компоненте `BookForm.vue`, чтобы при редактировании книги заполнить форму начальными данными:

```js
watch(
  () => props.initialBook,
  (book) => {
    fillForm(book)
  },
  { immediate: true }
)
```

### 3.6. Использование слотов

В проекте создан компонент `LayoutCard.vue`, в котором используются:

* обычный слот;
* именованный слот;
* слот с ограниченной областью видимости.

Фрагмент кода:

```vue
<slot>
  <p>Содержимое карточки не передано.</p>
</slot>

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

<slot
  name="footer"
  :items="items"
  :count="count"
>
  <span>Книг в подборке: {{ count }}</span>
</slot>
```

Компонент используется на странице подборок книг `/books/collections`.

### 3.7. Маршрутизация

Маршрутизация реализована с помощью Vue Router.

В проекте используются:

* обычные маршруты;
* вложенные маршруты;
* именованные маршруты;
* программная навигация;
* страница 404.

Фрагмент маршрутов:

```js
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
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: NotFoundView,
  },
]
```

Пример программной навигации:

```js
router.push({ name: 'books' })
```

### 3.8. Серверная часть

Серверная часть реализована на Python с использованием FastAPI.

Реализованы CRUD-методы:

```text
GET    /api/books
GET    /api/books/{id}
POST   /api/books
PUT    /api/books/{id}
DELETE /api/books/{id}
```

Также добавлен маршрут:

```text
GET /api/boooks/{id}
```

Он оставлен из-за опечатки в формулировке задания.

Данные сохраняются в SQLite-базу:

```text
data/tasks.db
```

При первом запуске сервер создаёт таблицу `books` и добавляет демонстрационные данные.

---

## 4. Скриншоты интерфейса

### 4.1. Главная страница

![Главная страница](docs/imgs/home.png)

### 4.2. Список книг

![Список книг](docs/imgs/books.png)

### 4.3. Фильтрация и сортировка

![Фильтрация и сортировка](docs/imgs/filters-sort.png)

### 4.4. Форма создания книги

![Форма создания книги](docs/imgs/create-form.png)

### 4.5. Форма редактирования книги

![Форма редактирования книги](docs/imgs/edit-form.png)

### 4.6. Страница 404

![Страница 404](docs/imgs/not-found.png)

---

## 5. Примеры кода

### 5.1. Вывод списка книг через компонент

```vue
<BookItem
  v-for="book in books"
  :key="book.id"
  :book="book"
  @delete-book="$emit('delete-book', $event)"
  @toggle-status="$emit('toggle-status', $event)"
  @toggle-favorite="$emit('toggle-favorite', $event)"
  @reserve-book="$emit('reserve-book', $event)"
/>
```

### 5.2. Получение книг с backend

```js
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/books'

export async function getBooks() {
  const response = await fetch(API_URL)
  return handleResponse(response)
}
```

### 5.3. Создание книги

```js
export async function createBook(book) {
  const response = await fetch(API_URL, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(book),
  })

  return handleResponse(response)
}
```

### 5.4. Пример формы с `v-model`

```vue
<input
  v-model.trim="form.title"
  type="text"
  placeholder="Например: Мастер и Маргарита"
>

<input
  v-model.number="form.year"
  type="number"
  min="1000"
>
```

### 5.5. Пример backend-роута

```python
@app.get("/api/books", response_model=List[Book])
def get_books():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM books ORDER BY added_at DESC")
    rows = cursor.fetchall()

    connection.close()
    return [row_to_book(row) for row in rows]
```

---

## 6. JSON или SQLite-данные

Данные хранятся в SQLite-базе данных:

```text
data/tasks.db
```

Пример данных, которые возвращает API:

```json
[
  {
    "id": 1,
    "title": "Мастер и Маргарита",
    "author": "Михаил Булгаков",
    "description": "Роман о Москве, мистике, любви и свободе.",
    "publisher": "Азбука",
    "year": 1967,
    "category": "16+",
    "status": "available",
    "favorite": true,
    "reserved": false,
    "cover_url": "",
    "added_at": "2026-06-17T12:00:00"
  },
  {
    "id": 2,
    "title": "Преступление и наказание",
    "author": "Фёдор Достоевский",
    "description": "Классический роман о нравственном выборе.",
    "publisher": "Эксмо",
    "year": 1866,
    "category": "16+",
    "status": "available",
    "favorite": false,
    "reserved": false,
    "cover_url": "",
    "added_at": "2026-06-17T12:00:00"
  }
]
```

Данные можно посмотреть через браузер по адресу:

```text
http://localhost:8000/api/books
```

---

## 7. Инструкция по запуску

### 7.1. Локальный запуск backend

```bash
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend будет доступен по адресу:

```text
http://localhost:8000
```

Swagger-документация:

```text
http://localhost:8000/docs
```

### 7.2. Локальный запуск frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend будет доступен по адресу:

```text
http://localhost:5173
```

### 7.3. Сборка frontend

```bash
cd frontend
npm run build
```

После сборки создаётся папка:

```text
frontend/dist
```

### 7.4. Запуск через Docker

Из корня проекта:

```bash
docker compose build
docker compose up
```

Или одной командой:

```bash
docker compose up --build
```

После запуска:

Frontend:

```text
http://localhost:8080
```

Backend:

```text
http://localhost:8000
```

Swagger:

```text
http://localhost:8000/docs
```

---

## 8. Структура проекта

```text
/
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   │   └── booksApi.js
│   │   ├── components/
│   │   │   ├── AppFooter.vue
│   │   │   ├── AppHeader.vue
│   │   │   ├── BookForm.vue
│   │   │   ├── BookItem.vue
│   │   │   ├── BookList.vue
│   │   │   └── LayoutCard.vue
│   │   ├── router/
│   │   │   └── index.js
│   │   ├── views/
│   │   │   ├── AboutView.vue
│   │   │   ├── AuthorView.vue
│   │   │   ├── BookEditView.vue
│   │   │   ├── BookNewView.vue
│   │   │   ├── BooksLayout.vue
│   │   │   ├── BooksView.vue
│   │   │   ├── CollectionsView.vue
│   │   │   ├── HomeView.vue
│   │   │   └── NotFoundView.vue
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── style.css
│   ├── public/
│   ├── package.json
│   ├── vite.config.js
│   ├── nginx.conf
│   └── Dockerfile
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── data/
│   └── tasks.db
│
├── docs/
│   └── imgs/
│       ├── home.png
│       ├── books.png
│       ├── filters-sort.png
│       ├── create-form.png
│       ├── edit-form.png
│       └── not-found.png
│
├── docker-compose.yml
└── README.md
```

---

## 9. Выводы

В ходе выполнения практического задания было разработано SPA-приложение электронной библиотеки с клиентской и серверной частями.

В процессе работы были изучены и применены:

* структура проекта Vue 3;
* создание проекта через Vite;
* компонентный подход;
* передача данных через props;
* передача событий от дочернего компонента к родительскому;
* директивы `v-for`, `v-if`, `v-model`;
* модификаторы `v-model.trim` и `v-model.number`;
* вычисляемые свойства `computed`;
* наблюдение за изменениями через `watch`;
* обычные, именованные и scoped-слоты;
* настройка Vue Router;
* вложенные маршруты;
* именованные маршруты;
* программная навигация;
* обработка страницы 404;
* работа с формами и валидацией;
* взаимодействие frontend с backend через Fetch API;
* создание REST API на FastAPI;
* выполнение CRUD-операций;
* хранение данных в SQLite;
* сборка frontend-приложения;
* контейнеризация frontend и backend через Docker;
* запуск приложения через Docker Compose.

В результате был создан прототип приложения **ElectoLibrary**, который позволяет просматривать, создавать, редактировать, удалять, фильтровать, сортировать, бронировать книги и добавлять их в список любимых.
