import csv
import sqlite3
from pathlib import Path

def import_users(path):
    with open(path, newline='', encoding='utf-8') as f:
        rows = [(r['name'].strip(), r['email'].strip().lower()) for r in csv.DictReader(f)]
    if any(not name or '@' not in email for name, email in rows):
        raise ValueError('Invalid name or email')
    with sqlite3.connect('users.db') as db:
        db.execute('CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, name TEXT NOT NULL)')
        db.executemany('INSERT INTO users(email,name) VALUES (?,?) ON CONFLICT(email) DO UPDATE SET name=excluded.name', [(email,name) for name,email in rows])
        print(db.execute('SELECT * FROM users ORDER BY name').fetchall())

if __name__ == '__main__':
    import_users(Path(__file__).with_name('users.csv'))
