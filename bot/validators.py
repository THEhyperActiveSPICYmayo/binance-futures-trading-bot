# bot/validators.py

ALLOWED_SYMBOLS = [
    "BTCUSDT",
    "ETHUSDT",
    "BNBUSDT",
    "SOLUSDT",
    "XRPUSDT"
]


def validate_symbol(symbol):
    symbol = symbol.upper().strip()

    if symbol not in ALLOWED_SYMBOLS:
        raise ValueError(
            f"Invalid symbol. Allowed symbols: {', '.join(ALLOWED_SYMBOLS)}"
        )

    return symbol


def validate_side(side):
    side = side.upper().strip()

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    return side


def validate_order_type(order_type):
    order_type = order_type.upper().strip()

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    return order_type


def validate_quantity(quantity):
    quantity = float(quantity)

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    return quantity


def validate_price(price):
    if price is None:
        return None

    price = float(price)

    if price <= 0:
        raise ValueError("Price must be greater than 0")

    return price