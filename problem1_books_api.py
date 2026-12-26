import requests
import sqlite3


# Assumptions:
# 1. Open Library Search API is used to retrieve book information.
# 2. Missing authors are stored as "Unknown"; missing years as NULL.
# 3. Each run refreshes the database with the latest five books.
# 4. If the API returns no books, existing database records are preserved.


def fetch_books():
    url = "https://openlibrary.org/search.json"

    params = {
        "q": "python programming",
        "limit": 5,
        "fields": "title,author_name,first_publish_year"
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        data = response.json()
        books = data.get("docs", [])

        print("Book data fetched successfully!")
        print("Number of books:", len(books))

        return books

    except requests.exceptions.RequestException as error:
        print("Error while fetching book data:", error)
        return None

    except ValueError:
        print("Invalid JSON response received from the API.")
        return None


def save_books(books):
    connection = sqlite3.connect("books.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                author TEXT,
                publication_year INTEGER
            )
        """)

        # Remove previous records before inserting new ones
        cursor.execute("DELETE FROM books")

        for book in books:
            title = book.get("title") or "Unknown"

            authors = book.get("author_name", [])

            if isinstance(authors, list):
                author = ", ".join(authors) if authors else "Unknown"
            elif isinstance(authors, str):
                author = authors
            else:
                author = "Unknown"

            year = book.get("first_publish_year")

            cursor.execute("""
                INSERT INTO books (title, author, publication_year)
                VALUES (?, ?, ?)
            """, (title, author, year))

        connection.commit()
        print("\nBooks saved successfully in SQLite.")

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def display_books():
    connection = sqlite3.connect("books.db")

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM books")
        saved_books = cursor.fetchall()

        print("\nBooks stored in SQLite database:\n")

        for book in saved_books:
            print("ID:", book[0])
            print("Title:", book[1])
            print("Author:", book[2])
            print("Publication Year:", book[3])
            print("-" * 40)

        print("Total books stored:", len(saved_books))

    finally:
        connection.close()


def main():
    books = fetch_books()

    if not books:
        print("No books received from the API. Database was not changed.")
        return

    try:
        save_books(books)
        display_books()

    except sqlite3.Error as error:
        print("Database error:", error)


if __name__ == "__main__":
    main()