import pickle
import datetime

MODEL_PATH = "ml/pricing_model.pkl"

def get_time_of_day():
    hour = datetime.datetime.now().hour
    if hour < 12:
        return "Morning"
    elif hour < 18:
        return "Afternoon"
    else:
        return "Evening"

def predict_multiplier(stock, orders_1h, orders_24h):
    with open(MODEL_PATH, "rb") as f:
        model, encoder = pickle.load(f)

    time_encoded = encoder.transform([get_time_of_day()])[0]

    features = [[stock, orders_1h, orders_24h, time_encoded]]
    pred = model.predict(features)[0]

    # Safety rules
    pred = max(0.8, min(pred, 1.3))
    return round(pred, 2)
