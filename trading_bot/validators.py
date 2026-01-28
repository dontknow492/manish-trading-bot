"""
Validators.py

Intuition:
Before we bother the Binance server, we check our own data.
It's faster to catch an error here (e.g., negative price) than to wait
for a web request to fail.
"""

def validate_order_input(symbol, side, order_type, quantity, price):
    """
    Validates the user inputs for an order.
    Returns a list of error messages (empty list means valid).
    """
    errors = []

    # 1. Symbol check (Basic check, real validation happens on API side)
    if not symbol or not isinstance(symbol, str):
        errors.append("Symbol is required (e.g., BTCUSDT).")

    # 2. Side check
    valid_sides = ['BUY', 'SELL']
    if side.upper() not in valid_sides:
        errors.append(f"Invalid side: {side}. Must be one of {valid_sides}.")

    # 3. Order Type check
    valid_types = ['MARKET', 'LIMIT']
    if order_type.upper() not in valid_types:
        errors.append(f"Invalid order type: {order_type}. Must be one of {valid_types}.")

    # 4. Quantity check
    try:
        qty = float(quantity)
        if qty <= 0:
            errors.append("Quantity must be greater than 0.")
    except ValueError:
        errors.append("Quantity must be a number.")

    # 5. Price check (Only required for LIMIT orders)
    if order_type.upper() == 'LIMIT':
        if not price:
            errors.append("Price is required for LIMIT orders.")
        else:
            try:
                p = float(price)
                if p <= 0:
                    errors.append("Price must be greater than 0.")
            except ValueError:
                errors.append("Price must be a number.")

    return errors