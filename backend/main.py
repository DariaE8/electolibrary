import sqlite3
from datetime import datetime
from pathlib import Path
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models import Book, BookCreate, BookUpdate


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "tasks.db"

DATA_DIR.mkdir(exist_ok=True)


app = FastAPI(title="ElectoLibrary API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            description TEXT,
            publisher TEXT,
            year INTEGER,
            category TEXT,
            status TEXT,
            favorite INTEGER DEFAULT 0,
            reserved INTEGER DEFAULT 0,
            cover_url TEXT,
            added_at TEXT NOT NULL
        )
        """
    )

    cursor.execute("SELECT COUNT(*) FROM books")
    count = cursor.fetchone()[0]

    if count == 0:
        demo_books = [
            (
                "Мастер и Маргарита",
                "Михаил Булгаков",
                "Роман о Москве, мистике, любви и свободе.",
                "Азбука",
                1967,
                "16+",
                "available",
                1,
                0,
                "",
                datetime.now().isoformat()
            ),
            (
                "Преступление и наказание",
                "Фёдор Достоевский",
                "Классический роман о нравственном выборе.",
                "Эксмо",
                1866,
                "16+",
                "available",
                0,
                0,
                "",
                datetime.now().isoformat()
            ),
            (
                "1984",
                "Джордж Оруэлл",
                "Антиутопия о контроле, страхе и свободе мысли.",
                "AST",
                1949,
                "16+",
                "reserved",
                1,
                1,
                "",
                datetime.now().isoformat()
            ),
            (
                "Гарри Поттер и философский камень",
                "Джоан Роулинг",
                "Фэнтези-роман о мальчике, который узнаёт, что он волшебник.",
                "Росмэн",
                1997,
                "12+",
                "available",
                0,
                0,
                "",
                datetime.now().isoformat()
            )
        ]

        cursor.executemany(
            """
            INSERT INTO books (
                title, author, description, publisher, year,
                category, status, favorite, reserved, cover_url, added_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            demo_books
        )

    connection.commit()
    connection.close()


@app.on_event("startup")
def on_startup():
    init_db()


def row_to_book(row) -> Book:
    return Book(
        id=row["id"],
        title=row["title"],
        author=row["author"],
        description=row["description"],
        publisher=row["publisher"],
        year=row["year"],
        category=row["category"],
        status=row["status"],
        favorite=bool(row["favorite"]),
        reserved=bool(row["reserved"]),
        cover_url=row["cover_url"],
        added_at=row["added_at"],
    )


@app.get("/")
def root():
    return {"message": "ElectoLibrary backend is running"}


@app.get("/api/books", response_model=List[Book])
def get_books():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM books ORDER BY added_at DESC")
    rows = cursor.fetchall()

    connection.close()
    return [row_to_book(row) for row in rows]


@app.get("/api/books/{book_id}", response_model=Book)
@app.get("/api/boooks/{book_id}", response_model=Book)
def get_book(book_id: int):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    row = cursor.fetchone()

    connection.close()

    if row is None:
        raise HTTPException(status_code=404, detail="Book not found")

    return row_to_book(row)


@app.post("/api/books", response_model=Book)
def create_book(book: BookCreate):
    connection = get_connection()
    cursor = connection.cursor()

    added_at = datetime.now().isoformat()

    cursor.execute(
        """
        INSERT INTO books (
            title, author, description, publisher, year,
            category, status, favorite, reserved, cover_url, added_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            book.title,
            book.author,
            book.description,
            book.publisher,
            book.year,
            book.category,
            book.status,
            int(book.favorite),
            int(book.reserved),
            book.cover_url,
            added_at,
        ),
    )

    connection.commit()
    new_id = cursor.lastrowid

    cursor.execute("SELECT * FROM books WHERE id = ?", (new_id,))
    row = cursor.fetchone()

    connection.close()
    return row_to_book(row)


@app.put("/api/books/{book_id}", response_model=Book)
def update_book(book_id: int, book: BookUpdate):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    existing = cursor.fetchone()

    if existing is None:
        connection.close()
        raise HTTPException(status_code=404, detail="Book not found")

    cursor.execute(
        """
        UPDATE books
        SET title = ?,
            author = ?,
            description = ?,
            publisher = ?,
            year = ?,
            category = ?,
            status = ?,
            favorite = ?,
            reserved = ?,
            cover_url = ?
        WHERE id = ?
        """,
        (
            book.title,
            book.author,
            book.description,
            book.publisher,
            book.year,
            book.category,
            book.status,
            int(book.favorite),
            int(book.reserved),
            book.cover_url,
            book_id,
        ),
    )

    connection.commit()

    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    row = cursor.fetchone()

    connection.close()
    return row_to_book(row)


@app.delete("/api/books/{book_id}")
def delete_book(book_id: int):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    existing = cursor.fetchone()

    if existing is None:
        connection.close()
        raise HTTPException(status_code=404, detail="Book not found")

    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    connection.commit()
    connection.close()

    return {"message": "Book deleted"}