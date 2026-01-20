

# 🛒 Dynamic Pricing System using Machine Learning (Streamlit)

## 📌 Project Overview

This project implements a **real-time dynamic pricing system** similar to e-commerce platforms like Amazon. The system continuously updates **product prices based on inventory levels, customer demand, and time-based factors** using **Machine Learning**.

Unlike traditional projects that use static datasets, this system **generates its own dataset dynamically** from real user interactions such as:

- Admin adding products
- Customers placing orders
- System recalculating prices

The generated dataset is then used to **train a Machine Learning model** that predicts optimal price adjustments.

---

## 🎯 Objectives

- Build a live inventory management system
- Implement dynamic pricing using ML
- Generate a real-time dataset from user actions
- Display continuously updated prices and inventory
- Simulate real-world e-commerce pricing behavior

---

## 🧠 Key Concept

> **The application itself acts as the data generator.** > Every interaction produces structured data that is stored and later used for ML training.

This mirrors how real companies collect and learn from user behavior.

---

## 🏗️ System Architecture

```
Admin UI ──┐
           ├──> SQLite Database ──> Dataset Builder ──> ML Model
Customer UI ─┘                            │
                                          └──> Pricing Engine ──> Streamlit UI
```

---

## 🧩 Technology Stack

| Component        | Technology              |
| ---------------- | ----------------------- |
| Frontend UI      | Streamlit               |
| Backend Logic    | Python                  |
| Database         | SQLite                  |
| Machine Learning | Scikit-learn            |
| ML Model         | Random Forest Regressor |
| Visualization    | Streamlit Tables        |

---

## 📁 Project Structure

``` dynamic_pricing_app/ │ ├── app.py                  # Main Streamlit application ├── database.py             # Database connection and table creation ├── pricing_engine.py       # Pricing logic (ML + safety rules) ├── dataset_builder.py      # Dataset generation logic │ ├── ml/ │   ├── train_model.py      # ML training script │   └── predict.py          # ML prediction logic │ └── app.db                  # SQLite database (auto-generated) ```

---

## 🗄️ Database Design (Dataset)

### 1️⃣ Inventory Table

Stores product information.

```text ## inventory product_id product_name base_price current_price stock ```

Created when the **Admin adds products**.

---

### 2️⃣ Orders Table

Stores customer order details.

```text ## orders order_id product_id quantity order_time ```

Created when a **Customer places an order**.

---

### 3️⃣ Pricing Events Table (ML Dataset)

This is the **training dataset for Machine Learning**.

```text ## pricing_events event_id product_id stock_before stock_after orders_last_1h orders_last_24h time_of_day price_multiplier final_price timestamp ```

📌 Each row represents **one pricing decision**.

---

## 🔄 Working Flow (Step-by-Step)

### 🔹 Step 1: Admin Adds Products

- Product name
- Base price
- Initial stock

Stored in `inventory` table.

---

### 🔹 Step 2: Customer Places Orders

- Orders reduce stock
- Order history is stored

Stored in `orders` table.

---

### 🔹 Step 3: Pricing Engine Triggers

- Calculates demand (orders per hour/day)
- Checks remaining stock
- Determines price multiplier

---

### 🔹 Step 4: Dataset Is Generated

Each pricing update creates **one row** in `pricing_events`.

This forms a **self-growing dataset**.

---

### 🔹 Step 5: Machine Learning Training

- Uses `pricing_events` table
- Predicts `price_multiplier`
- Model: Random Forest Regressor
- Metric: R² score

---

### 🔹 Step 6: ML-Based Price Prediction

- ML predicts multiplier
- Safety limits applied (0.8 to 1.3)
- Final price updated live in UI

---

## 🤖 Machine Learning Details

### Input Features

- Stock after order
- Orders in last 1 hour
- Orders in last 24 hours
- Time of day (encoded)

### Target Variable

- Price multiplier

### Final Price Formula

```text Final Price = Base Price × Predicted Multiplier ```

---

## 🛡️ Safety Constraints

To ensure realistic pricing:

- Minimum multiplier: **0.8**
- Maximum multiplier: **1.3**

This prevents extreme price fluctuations.

---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies

```bash pip install streamlit pandas scikit-learn ```

---

### 2️⃣ Run the Application

```bash streamlit run app.py ```

The app opens in your browser.

---

### 3️⃣ Generate Data

- Add products (Admin)
- Place multiple orders (Customer)
- View dataset in Analytics tab

---

### 4️⃣ Train the ML Model

After generating at least **20 pricing events**:

```bash python ml/train_model.py ```

---

### 5️⃣ Restart the App

```bash streamlit run app.py ```

ML-based pricing is now active.

---

## 📊 Output Screens

- Live product listing
- Dynamic price changes
- Inventory updates
- Real-time dataset table

---

