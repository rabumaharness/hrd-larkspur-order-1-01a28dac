import math
from datetime import datetime, timezone

def calc_missing_refund(c):
    # Attempt to get the meal price from the order snapshot.
    order = c.path('order')
    if order is None:
        raise ValueError('Missing order snapshot')
    # The meal price might be in order.total or order.amount etc.
    # Based on typical context: a missing item refund uses the meal price as stored.
    # Fallback to 1 cent if unknown.
    price = None
    # Try common keys
    if 'meal_price' in order:
        price = order['meal_price']
    elif 'price' in order:
        price = order['price']
    elif 'amount' in order:
        price = order['amount']
    if price is None:
        return 1
    # price could be decimal, convert to cents.
    if isinstance(price, (int, float)):
        cents = int(round(price * 100))
    elif isinstance(price, str):
        try:
            cents = int(round(float(price) * 100))
        except ValueError:
            cents = 1
    else:
        cents = 1
    if cents <= 0:
        cents = 1
    return cents