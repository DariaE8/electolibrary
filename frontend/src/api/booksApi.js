const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/books'

async function handleResponse(response) {
  if (!response.ok) {
    throw new Error('Ошибка при работе с сервером')
  }

  return response.json()
}

export async function getBooks() {
  const response = await fetch(API_URL)
  return handleResponse(response)
}

export async function getBookById(id) {
  const response = await fetch(`${API_URL}/${id}`)
  return handleResponse(response)
}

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

export async function updateBook(id, book) {
  const response = await fetch(`${API_URL}/${id}`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(book),
  })

  return handleResponse(response)
}

export async function deleteBook(id) {
  const response = await fetch(`${API_URL}/${id}`, {
    method: 'DELETE',
  })

  return handleResponse(response)
}