import sqlite3
import requests

def main():
    response = requests.get('https://openlibrary.org/search.json', params={'q':'python programming','limit':20}, timeout=30)
    response.raise_for_status()
    rows = [(b['key'], b['title'], ', '.join(b.get('author_name', [])), b.get('first_publish_year')) for b in response.json()['docs']]
    with sqlite3.connect('books.db') as db:
        db.execute('CREATE TABLE IF NOT EXISTS books (id TEXT PRIMARY KEY, title TEXT NOT NULL, author TEXT, publication_year INTEGER)')
        db.executemany('INSERT INTO books VALUES (?,?,?,?) ON CONFLICT(id) DO UPDATE SET title=excluded.title, author=excluded.author, publication_year=excluded.publication_year', rows)
        for row in db.execute('SELECT title, author, publication_year FROM books ORDER BY title'):
            print(row)

if __name__ == '__main__':
    main()
