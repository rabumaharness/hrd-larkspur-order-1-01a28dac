import datetime
from decimal import Decimal, InvalidOperation

def calc_missing_refund(c):
    try:
        order = c.path('order')
        meal_price = order.get('meal_price')
        if meal_price is None:
            return 1
        try:
            price_cents = int(Decimal(str(meal_price)) * 100)
        except (ValueError, TypeError, InvalidOperation):
            price_cents = 1
        if price_cents < 1:
            price_cents = 1
        return price_cents
    except (AttributeError, KeyError, TypeError):
        return 1
