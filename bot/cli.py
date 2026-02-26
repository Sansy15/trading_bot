import typer
from .client import BinanceFuturesClient
from .orders import place_order
from .validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price,
)

app = typer.Typer(help="Binance Futures Testnet Trading Bot")


@app.command()
def trade(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading symbol e.g. BTCUSDT"),
    side: str = typer.Option(..., "--side", help="BUY or SELL"),
    order_type: str = typer.Option(..., "--type", help="MARKET, LIMIT, or STOP"),
    quantity: float = typer.Option(..., "--quantity", "-q", help="Order quantity"),
    price: float = typer.Option(None, "--price", "-p", help="Limit price"),
    stop_price: float = typer.Option(None, "--stop-price", help="Stop trigger price (for STOP)"),
):
    """
    Place an order on Binance Futures Testnet
    """
    try:
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)
        stop_price = validate_stop_price(stop_price, order_type)

        client = BinanceFuturesClient().get_client()

        print("\nOrder Request Summary:")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")
        if stop_price:
            print(f"Stop Price: {stop_price}")

        order = place_order(client, symbol, side, order_type, quantity, price, stop_price)

        print("\nOrder Response:")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Quantity: {order.get('executedQty')}")
        print(f"Average Price: {order.get('avgPrice', 'N/A')}")
        print("\nOrder placed successfully!")

    except Exception as e:
        print(f"\nOrder failed: {e}")


if __name__ == "__main__":
    app()