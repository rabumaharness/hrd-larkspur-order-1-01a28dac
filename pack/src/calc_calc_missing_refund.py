"""
Module for calculating refund amount for a missing item.
"""

def calc_missing_refund(c):
    """
    Calculate refund amount for missing item.
    Returns the meal price in cents from the order snapshot.
    Defaults to 1 cent if the meal price is unknown.
    Raises ValueError when data is missing.
    """
    try:
        # Access the order snapshot
        order = c.path('order')
        if order is None:
            raise ValueError('Order data is missing')
        # Get meal price; path may vary; assume fields like "meal_price" or "price"
        # Try common paths
        meal_price = None
        if 'meal_price' in order:
            meal_price = order['meal_price']
        elif 'items' in order and isinstance(order['items'], list) and len(order['items']) > 0:
            # Might have meal item
            for item in order['items']:
                if isinstance(item, dict) and 'price' in item:
                    meal_price = item['price']
                    break
        if meal_price is None:
            # Default to 1 cent
            return 1
        # Convert to cents (if it's in dollars, multiply; assume it's already cents or a number)
        if isinstance(meal_price, (int, float)):
            # If it's small (like in dollars), multiply; else treat as cents
            if meal_price < 100:  # heuristic: assume dollars
                return int(round(meal_price * 100))
            else:
                return int(round(meal_price))
        else:
            return 1
    except Exception as e:
        raise ValueError(f'Missing data: {e}')