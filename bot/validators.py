def validate_side(side: str):
    if side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL.")
    return side.upper()


def validate_order_type(order_type: str):
    if order_type.upper() not in ["MARKET", "LIMIT", "STOP"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP.")
    return order_type.upper()


def validate_quantity(quantity: float):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return quantity


def validate_price(price, order_type):
    if order_type in ["LIMIT", "STOP"]:
        if price is None or price <= 0:
            raise ValueError("Price must be provided for LIMIT or STOP order.")
    return price


def validate_stop_price(stop_price, order_type):
    if order_type == "STOP":
        if stop_price is None or stop_price <= 0:
            raise ValueError("stop-price must be provided for STOP order.")
    return stop_price