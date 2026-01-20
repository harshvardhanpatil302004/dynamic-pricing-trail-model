import sqlite3
import pandas as pd
import pickle
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Load data from database
conn = sqlite3.connect("app.db")
df = pd.read_sql("SELECT * FROM pricing_events", conn)
conn.close()

# Check minimum data
if len(df) < 20:
    print("❌ Not enough data to train model")
    exit()

# Encode categorical feature
le = LabelEncoder()
df["time_of_day"] = le.fit_transform(df["time_of_day"])

X = df[[
    "stock_after",
    "orders_last_1h",
    "orders_last_24h",
    "time_of_day"
]]

y = df["price_multiplier"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

score = model.score(X_test, y_test)
print("✅ Model trained successfully")
print("📈 R² Score:", round(score, 3))

# Save model and encoder
with open("ml/pricing_model.pkl", "wb") as f:
    pickle.dump((model, le), f)
