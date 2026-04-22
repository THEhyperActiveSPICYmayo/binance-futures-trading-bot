import logging


def place_market_order(client, symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logging.info(f"MARKET ORDER SUCCESS: {order}")
        return order

    except Exception as e:
        logging.error(f"MARKET ORDER FAILED: {str(e)}")
        raise


def place_limit_order(client, symbol, side, quantity, price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=price
        )

        logging.info(f"LIMIT ORDER SUCCESS: {order}")
        return order

    except Exception as e:
        logging.error(f"LIMIT ORDER FAILED: {str(e)}")
        raise