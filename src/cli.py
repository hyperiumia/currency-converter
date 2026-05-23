"""Command-line interface for Currency Converter Pro."""

import argparse
import sys

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

from src.config import (
    APP_NAME, APP_VERSION, APP_AUTHOR,
    POPULAR_CURRENCIES, CURRENCY_NAMES,
)
from src.api import ExchangeRateAPI

console = Console()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="currency-converter",
        description=f"{APP_NAME} v{APP_VERSION} - Real-time currency conversion",
        epilog="Examples:\n"
               "  python main.py convert 100 USD EUR\n"
               "  python main.py convert 5000 CLP USD\n"
               "  python main.py rates USD\n"
               "  python main.py rates EUR --top 10\n"
               "  python main.py list\n",
    )

    subparsers = parser.add_subparsers(dest="command", help="Command")

    convert_parser = subparsers.add_parser("convert", help="Convert between currencies")
    convert_parser.add_argument("amount", type=float, help="Amount to convert")
    convert_parser.add_argument("from_currency", help="Source currency (e.g., USD)")
    convert_parser.add_argument("to_currency", help="Target currency (e.g., EUR)")

    rates_parser = subparsers.add_parser("rates", help="Show exchange rates for a currency")
    rates_parser.add_argument("currency", help="Base currency (e.g., USD)")
    rates_parser.add_argument("--top", type=int, default=0, help="Show only top N currencies")

    list_parser = subparsers.add_parser("list", help="List available currencies")
    list_parser.add_argument("--search", help="Search by code or name")

    for sub in [convert_parser, rates_parser, list_parser]:
        sub.add_argument("--refresh", action="store_true", help="Force refresh rates from API")

    return parser


def print_banner():
    banner = Text()
    banner.append(f"  {APP_NAME}", style="bold cyan")
    banner.append(f" v{APP_VERSION}", style="dim")
    banner.append(f"\n  {APP_AUTHOR}", style="dim cyan")
    console.print(Panel(banner, border_style="cyan", padding=(0, 2)))


def show_conversion(amount, from_curr, to_curr, converted, rate, api):
    console.print()

    result_text = Text()
    result_text.append(f"  {amount:,.2f} ", style="bold white")
    result_text.append(f"{from_curr.upper()}", style="bold yellow")
    result_text.append(f"  =  ", style="dim")
    result_text.append(f"{converted:,.4f} ", style="bold green")
    result_text.append(f"{to_curr.upper()}", style="bold yellow")

    console.print(Panel(result_text, title="Conversion", border_style="green", padding=(1, 2)))

    info = Table(show_header=False, box=None, padding=(0, 2))
    info.add_column("Key", style="dim")
    info.add_column("Value", style="bold")
    info.add_row("Rate", f"1 {from_curr.upper()} = {rate} {to_curr.upper()}")

    from_name = CURRENCY_NAMES.get(from_curr.upper(), "")
    to_name = CURRENCY_NAMES.get(to_curr.upper(), "")
    if from_name:
        info.add_row("From", from_name)
    if to_name:
        info.add_row("To", to_name)

    console.print(info)
    console.print()


def show_rates(base_currency, top, api):
    rates = api.get_rates(base_currency.upper())

    popular = POPULAR_CURRENCIES if top == 0 else POPULAR_CURRENCIES[:top]
    currencies_to_show = [c for c in popular if c != base_currency.upper()]

    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Code", style="bold cyan", width=6)
    table.add_column("Currency", min_width=20)
    table.add_column("Rate", justify="right", min_width=12)

    for code in currencies_to_show:
        if code in rates:
            name = CURRENCY_NAMES.get(code, "")
            table.add_row(code, name, f"{rates[code]:,.4f}")

    title = f"Exchange Rates: 1 {base_currency.upper()} ="
    console.print()
    console.print(Panel(table, title=title, border_style="cyan"))
    console.print()


def show_currencies(search, api):
    rates = api.get_rates("USD")
    all_codes = sorted(rates.keys())

    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Code", style="bold cyan", width=6)
    table.add_column("Currency", min_width=25)
    table.add_column("vs 1 USD", justify="right", min_width=12)

    count = 0
    for code in all_codes:
        name = CURRENCY_NAMES.get(code, "")
        label = f"{name}" if name else code

        if search:
            search_lower = search.lower()
            if search_lower not in code.lower() and search_lower not in name.lower():
                continue

        table.add_row(code, label, f"{rates[code]:,.4f}")
        count += 1

    console.print()
    console.print(Panel(table, title=f"Available Currencies ({count} shown)", border_style="cyan"))
    console.print()


def run(args):
    print_banner()

    if not args.command:
        console.print("[red bold]Error:[/red bold] Choose a command: convert, rates, list")
        console.print("Run with --help for usage information")
        return

    try:
        api = ExchangeRateAPI()

        if args.command == "convert":
            converted, rate = api.convert(args.amount, args.from_currency, args.to_currency)
            show_conversion(args.amount, args.from_currency, args.to_currency, converted, rate, api)

        elif args.command == "rates":
            show_rates(args.currency, args.top, api)

        elif args.command == "list":
            show_currencies(args.search, api)

    except ConnectionError as e:
        console.print(f"[red bold]Error:[/red bold] {e}")
        sys.exit(1)
    except ValueError as e:
        console.print(f"[red bold]Error:[/red bold] {e}")
        sys.exit(1)
