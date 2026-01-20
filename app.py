import streamlit as st
from database import create_tables, get_connection
from pricing_engine import calculate_price
from dataset_builder import log_pricing_event

create_tables()
conn = get_connection()
cur = conn.cursor()

st.set_page_config(page_title="Dynamic Pricing System", layout="wide")
st.title("🛒 Dynamic Pricing System")

menu = st.sidebar.radio("Select Role", ["Admin", "Customer", "Analytics"])

# ---------------- ADMIN PANEL ----------------
if menu == "Admin":
    st.header("📦 Admin Inventory Panel")

    name = st.text_input("Product Name")
    base_price = st.number_input("Base Price", min_value=1.0)
    stock = st.number_input("Initial Stock", min_value=1, step=1)

    if st.button("Add Product"):
        cur.execute("""
        INSERT INTO inventory (product_name, base_price, current_price, stock)
        VALUES (?, ?, ?, ?)
        """, (name, base_price, base_price, stock))
        conn.commit()
        st.success("Product added successfully")

    st.subheader("Current Inventory")
    cur.execute("SELECT * FROM inventory")
    st.table(cur.fetchall())

# ---------------- CUSTOMER PANEL ----------------
elif menu == "Customer":
    st.header("🛍️ Customer Order Panel")

    cur.execute("SELECT product_id, product_name, current_price, stock FROM inventory")
    products = cur.fetchall()

    for p in products:
        pid, name, price, stock = p
        st.write(f"**{name}** | Price: ₹{price} | Stock: {stock}")

        qty = st.number_input(f"Quantity for {name}", min_value=0, max_value=stock, step=1, key=pid)

        if st.button(f"Order {name}", key=f"order_{pid}") and qty > 0:
            stock_before = stock
            stock_after = stock - qty

            # Save order
            cur.execute("INSERT INTO orders (product_id, quantity) VALUES (?, ?)", (pid, qty))

            # Pricing logic
            multiplier, final_price = calculate_price(price, stock_after, qty)

            # Update inventory
            cur.execute("""
            UPDATE inventory SET stock = ?, current_price = ?
            WHERE product_id = ?
            """, (stock_after, final_price, pid))

            conn.commit()

            # Log dataset row
            log_pricing_event(pid, stock_before, stock_after, multiplier, final_price)

            st.success(f"Order placed! New price: ₹{final_price}")

# ---------------- ANALYTICS ----------------
else:
    st.header("📊 Pricing Dataset (Live)")

    cur.execute("SELECT * FROM pricing_events")
    st.table(cur.fetchall())

conn.close()



# Update app.py
# Replace this line:
# multiplier, final_price = calculate_price(price, stock_after, qty)

# With this:
# from dataset_builder import count_orders

# orders_1h = count_orders(pid, 1)
# orders_24h = count_orders(pid, 24)

# multiplier, final_price = calculate_price(
#     price,
#     stock_after,
#     orders_1h,
#     orders_24h
# )