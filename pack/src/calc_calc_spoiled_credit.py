import math

def calc_spoiled_credit(c):
    # Get meal price from order snapshot; default to 1 cent if unknown
    order = c.path("order")
    if order is None:
        raise ValueError("order not found")
    meal_price = order.get("meal_price")
    if meal_price is None:
        return 1
    # meal_price is in cents as integer
    return int(meal_price)