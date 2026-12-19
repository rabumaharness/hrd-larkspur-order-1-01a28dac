def calc_spoiled_credit(c):
    order = c.path('order')
    if order is None:
        return 1
    meal_price = order.get('meal_price')
    if meal_price is None:
        return 1
    try:
        price_cents = int(round(meal_price * 100))
    except (TypeError, ValueError):
        return 1
    if price_cents <= 0:
        return 1
    return price_cents