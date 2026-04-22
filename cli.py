import typer
from rich import print
from rich.panel import Panel
from rich.prompt import Prompt

from bot.client import get_client
from bot.logging_config import setup_logger
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    ALLOWED_SYMBOLS
)
from bot.orders import place_market_order, place_limit_order

app = typer.Typer()


def show_success(result):
    print(Panel.fit("Order Success", style="green"))
    print(f"Order ID    : {result['orderId']}")
    print(f"Status      : {result['status']}")
    print(f"ExecutedQty : {result['executedQty']}")
    print(f"Avg Price   : {result['avgPrice']}")


def show_live_price(client, symbol):
    try:
        ticker = client.futures_symbol_ticker(symbol=symbol)
        current_price = ticker["price"]

        print(Panel.fit("Live Market Price", style="yellow"))
        print(f"{symbol} : {current_price}")

    except Exception:
        print("[red]Unable to fetch live price[/red]")


def execute_trade(symbol, side, order_type, quantity, limit_price=None):
    setup_logger()

    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)
    limit_price = validate_price(limit_price)

    client = get_client()

    show_live_price(client, symbol)

    print(Panel.fit("Order Request", style="cyan"))
    print(f"Symbol   : {symbol}")
    print(f"Side     : {side}")
    print(f"Type     : {order_type}")
    print(f"Quantity : {quantity}")

    if limit_price is not None:
        print(f"Price    : {limit_price}")

    if order_type == "MARKET":
        result = place_market_order(client, symbol, side, quantity)
    else:
        result = place_limit_order(client, symbol, side, quantity, limit_price)

    show_success(result)


@app.command()
def trade(
    symbol: str = typer.Option(..., "--symbol"),
    side: str = typer.Option(..., "--side"),
    order_type: str = typer.Option(..., "--order-type"),
    quantity: float = typer.Option(..., "--quantity"),
    price: float = typer.Option(None, "--price")
):
    try:
        execute_trade(symbol, side, order_type, quantity, price)

    except Exception as e:
        print(f"[bold red]Error:[/bold red] {e}")


@app.command()
def liveprice(
    symbol: str = typer.Option(..., "--symbol")
):
    try:
        symbol = validate_symbol(symbol)

        client = get_client()

        show_live_price(client, symbol)

    except Exception as e:
        print(f"[bold red]Error:[/bold red] {e}")


@app.command()
def balance():
    try:
        client = get_client()
        data = client.futures_account_balance()

        for item in data:
            if item["asset"] == "USDT":
                print(Panel.fit("Account Balance", style="blue"))
                print(f"Asset      : {item['asset']}")
                print(f"Balance    : {item['balance']}")
                print(f"Available  : {item['availableBalance']}")

    except Exception as e:
        print(f"[bold red]Error:[/bold red] {e}")


@app.command()
def symbols():
    print(Panel.fit("Available Symbols", style="magenta"))

    for sym in ALLOWED_SYMBOLS:
        print(sym)


@app.command()
def menu():
    while True:
        print("\n[bold cyan]=== Trading Bot Menu ===[/bold cyan]")
        print("1. Market Order")
        print("2. Limit Order")
        print("3. Check Balance")
        print("4. Show Symbols")
        print("5. Live Price")
        print("6. Exit")

        choice = Prompt.ask("Enter choice")

        try:
            if choice == "1":
                symbol = Prompt.ask("Enter Symbol").upper()
                side = Prompt.ask("BUY or SELL").upper()
                qty = float(Prompt.ask("Quantity"))

                execute_trade(symbol, side, "MARKET", qty)

            elif choice == "2":
                symbol = Prompt.ask("Enter Symbol").upper()
                side = Prompt.ask("BUY or SELL").upper()
                qty = float(Prompt.ask("Quantity"))
                limit_price = float(Prompt.ask("Price"))

                execute_trade(symbol, side, "LIMIT", qty, limit_price)

            elif choice == "3":
                balance()

            elif choice == "4":
                symbols()

            elif choice == "5":
                symbol = Prompt.ask("Enter Symbol").upper()
                client = get_client()
                show_live_price(client, symbol)

            elif choice == "6":
                print("[bold green]Goodbye![/bold green]")
                break

            else:
                print("[bold red]Invalid choice[/bold red]")

        except Exception as e:
            print(f"[bold red]Error:[/bold red] {e}")


if __name__ == "__main__":
    app()