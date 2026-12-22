import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
DB_NAME = "books.db"


def fetch_books(query="python", limit=10):
    """Open Library API se books fetch karta hai."""
    params = {"q": query, "limit": limit,
              "fields": "title,author_name,first_publish_year"}
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()

    books = []
    for doc in response.json().get("docs", []):
        authors = doc.get("author_name") or ["Unknown"]   # author list hoti hai
        books.append((
            doc.get("title", "Untitled"),
            ", ".join(authors),
            doc.get("first_publish_year"),
        ))
    return books


def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT,
                year INTEGER,
                UNIQUE(title, author)
            )""")


def save_books(books):
    """Books insert karta hai, duplicates skip karta hai. Naye rows ki count return karta hai."""
    with sqlite3.connect(DB_NAME) as conn:
        before = conn.total_changes
        conn.executemany(
            "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
            books)
        return conn.total_changes - before


def get_books():
    with sqlite3.connect(DB_NAME) as conn:
        return conn.execute("SELECT id, title, author, year FROM books").fetchall()


if __name__ == "__main__":
    try:
        init_db()
        new_rows = save_books(fetch_books())
        print(f"{new_rows} new books saved.\n")
        for row in get_books():
            print(row)
    except requests.RequestException as e:
        print("API error:", e)