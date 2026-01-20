import datetime
from database import get_connection

def get_time_of_day():
    hour = datetime.datetime.now().hour
    if hour < 12:
        return "Morning"
    elif hour < 18:
        return "Afternoon"
    else:
        return "Evening"

def count_orders(product_id, hours):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(f"""
    SELECT COUNT(*) FROM orders
    WHERE product_id = ?
    AND order_time >= datetime('now', '-{hours} hours')
    """, (product_id,))

    count = cur.fetchone()[0]
    conn.close()
    return count

def log_pricing_event(product_id, stock_before, stock_after, multiplier, final_price):
    orders_1h = count_orders(product_id, 1)
    orders_24h = count_orders(product_id, 24)

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO pricing_events (
        product_id, stock_before, stock_after,
        orders_last_1h, orders_last_24h,
        time_of_day, price_multiplier, final_price
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        product_id, stock_before, stock_after,
        orders_1h, orders_24h,
        get_time_of_day(), multiplier, final_price
    ))

    conn.commit()
    conn.close()
