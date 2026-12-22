import sqlite3
from pathlib import Path
import requests

DB = Path(__file__).with_name('books.db')

def fetch_books():
    response = requests.get('https://openlibrary.org/search.json', params={'q': 'python programming', 'limit': 10, 'fields': 'key,title,author_name,first_publish_year'}, timeout=30)
    response.raise_for_status()
    return [(b['key'], b['title'], ', '.join(b.get('author_name') or ['Unknown']), b.get('first_publish_year')) for b in response.json()['docs']]

def save_books(books):
    with sqlite3.connect(DB) as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS books (id TEXT PRIMARY KEY, title TEXT, author TEXT, year INTEGER)')
        conn.executemany('INSERT OR REPLACE INTO books VALUES (?, ?, ?, ?)', books)
        for row in conn.execute('SELECT title, author, year FROM books ORDER BY title'):
            print(*row, sep=' | ')

if __name__ == '__main__':
    save_books(fetch_books())
