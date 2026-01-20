import sqlite3

DB_NAME = "app.db"

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    # Inventory table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS inventory (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT,
        base_price REAL,
        current_price REAL,
        stock INTEGER
    )
    """)

    # Orders table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER,
        quantity INTEGER,
        order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Pricing events (THIS IS YOUR DATASET)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS pricing_events (
        event_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER,
        stock_before INTEGER,
        stock_after INTEGER,
        orders_last_1h INTEGER,
        orders_last_24h INTEGER,
        time_of_day TEXT,
        price_multiplier REAL,
        final_price REAL,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()
