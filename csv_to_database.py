import csv
import sqlite3
from pathlib import Path

BASE = Path(__file__).parent

def main():
    with (BASE / 'users.csv').open(newline='', encoding='utf-8') as file:
        rows = [(r['name'].strip(), r['email'].strip().lower()) for r in csv.DictReader(file)]
    with sqlite3.connect(BASE / 'users.db') as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL)')
        conn.executemany('INSERT INTO users(name,email) VALUES (?,?) ON CONFLICT(email) DO UPDATE SET name=excluded.name', rows)
        print(conn.execute('SELECT * FROM users').fetchall())

if __name__ == '__main__':
    main()
