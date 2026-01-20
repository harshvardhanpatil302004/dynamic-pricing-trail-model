def calculate_price(base_price, stock, recent_orders):
    """
    Simple dynamic pricing logic
    """
    multiplier = 1.0

    if recent_orders > 5:
        multiplier += 0.1
    if stock < 10:
        multiplier += 0.1
    if stock > 50:
        multiplier -= 0.1

    # Safety limits
    multiplier = max(0.8, min(multiplier, 1.3))

    final_price = round(base_price * multiplier, 2)
    return multiplier, final_price


#  Update pricing_engine.py
# Update pricing_engine.py
# from ml.predict import predict_multiplier

# def calculate_price(base_price, stock, orders_1h, orders_24h):
#     multiplier = predict_multiplier(stock, orders_1h, orders_24h)
#     final_price = round(base_price * multiplier, 2)
#     return multiplier, final_price
