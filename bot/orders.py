from binance.exceptions import BinanceAPIException
from .logging_config import setup_logger

logger = setup_logger()

def place_order(client, symbol, side, order_type, quantity, price=None, stop_price=None):
    try:
        logger.info(
            f"Placing order: {symbol} {side} {order_type} "
            f"qty={quantity} price={price} stop_price={stop_price}"
        )

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity,
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC",
            )

        elif order_type == "STOP":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP_MARKET",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC",
            )

        logger.info(f"Order Response: {order}")
        return order

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise