import sqlite3
from pathlib import Path
from datetime import date
from decimal import Decimal

DB = Path(__file__).with_name('expenses.db')

def init_db():
    with sqlite3.connect(DB) as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, day TEXT NOT NULL, category TEXT NOT NULL, paise INTEGER NOT NULL CHECK(paise > 0), note TEXT)')
        conn.execute('CREATE INDEX IF NOT EXISTS idx_day ON expenses(day)')

def add_expense(day, category, amount, note):
    day = date.fromisoformat(day).isoformat()
    value = Decimal(amount)
    if not value.is_finite() or value <= 0 or value * 100 != int(value * 100):
        raise ValueError('Enter a positive amount with at most two decimal places')
    if not category.strip():
        raise ValueError('Category is required')
    with sqlite3.connect(DB) as conn:
        conn.execute('INSERT INTO expenses(day,category,paise,note) VALUES (?,?,?,?)', (day, category.strip().lower(), int(value * 100), note))

def report(month):
    start = date.fromisoformat(month + '-01')
    end = date(start.year + (start.month == 12), start.month % 12 + 1, 1)
    with sqlite3.connect(DB) as conn:
        return conn.execute('SELECT category, SUM(paise) FROM expenses WHERE day >= ? AND day < ? GROUP BY category ORDER BY SUM(paise) DESC', (start.isoformat(), end.isoformat())).fetchall()
