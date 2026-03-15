
import sqlite3

def init_db():
    conn = sqlite3.connect("receipts.db")
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS receipts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            store_name TEXT,
            date TEXT,
            subtotal REAL,
            tax REAL,
            total REAL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            receipt_id INTEGER,
            item_name TEXT,
            price REAL DEFAULT 0,
            quantity INTEGER DEFAULT 1,
            amount REAL DEFAULT 0,
            FOREIGN KEY (receipt_id) REFERENCES receipts (id)
        )
    ''')
    conn.commit()

def save_to_db(store, date, sub, tax, total, items_list):
    conn = sqlite3.connect('receipts.db', timeout=20)

    with conn: 
        cur = conn.cursor()
        cur.execute('''
            INSERT INTO receipts (store_name, date, subtotal, tax, total)
            VALUES (?, ?, ?, ?, ?)
        ''', (store, date, sub, tax, total))
        
        receipt_id = cur.lastrowid
        
        for item in items_list:

            if not isinstance(item, dict):
                item = item.model_dump()

            price = item.get("price")
            qty = item.get("qty")
            amount = item.get("amount")

            clean_price = float(price) if price else 0.0
            clean_qty = int(qty) if qty else 1
            clean_amt = float(amount) if amount else 0.0

            cur.execute('''
                INSERT INTO items (receipt_id, item_name, price, quantity, amount)
                VALUES (?, ?, ?, ?, ?)
            ''', (receipt_id, item.get("name"), clean_price, clean_qty, clean_amt))

        conn.commit()
    conn.close()
            
