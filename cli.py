"""Command-line entry point for the trading bot."""

from __future__ import annotations

import argparse
import sys
from typing import Any, Optional

from binance.exceptions import BinanceAPIException, BinanceRequestException
from requests.exceptions import Timeout

from trading_bot.bot.client import create_client
from trading_bot.bot.logging_config import logger
from trading_bot.bot.orders import place_limit_order, place_market_order
from trading_bot.bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(description="Place Binance Futures orders on testnet")
    parser.add_argument("--symbol", required=True, help="Trading symbol, for example BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", dest="order_type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--qty", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")
    parser.add_argument("--dry-run", action="store_true", help="Simulate an order without contacting Binance")
    return parser.parse_args()


def print_summary(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float]) -> None:
    """Display a formatted order summary."""
    print("\nOrder Summary")
    print("-" * 40)
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Order Type: {order_type}")
    print(f"Quantity: {quantity}")
    print(f"Price: {price if price is not None else 'N/A'}")
    print("-" * 40)


def print_result(response: dict[str, Any]) -> None:
    """Display the order execution result."""
    print("\nOrder Result")
    print("-" * 40)
    print(f"Order ID: {response.get('orderId', 'N/A')}")
    print(f"Status: {response.get('status', 'N/A')}")
    print(f"Executed Quantity: {response.get('executedQty', 'N/A')}")
    print(f"Average Price: {response.get('avgPrice', 'N/A')}")
    print(f"Success: {response.get('success', 'false')}")
    print("-" * 40)


def main() -> int:
    """Run the CLI workflow."""
    args = parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.qty)
        price = validate_price(args.price, order_type)

        print_summary(symbol, side, order_type, quantity, price)
        logger.info("Preparing %s order for %s | side=%s | qty=%s | price=%s", order_type, symbol, side, quantity, price)

        if args.dry_run:
            logger.info("Dry run enabled; no real order will be sent.")
            response = place_market_order(symbol, side, quantity, dry_run=True) if order_type == "MARKET" else place_limit_order(symbol, side, quantity, price, dry_run=True)
        else:
            client = create_client()
            response = place_market_order(symbol, side, quantity, client=client) if order_type == "MARKET" else place_limit_order(symbol, side, quantity, price, client=client)

        print_result(response)
        logger.info("Order completed successfully: %s", response)
        return 0

    except ValueError as exc:
        logger.exception("Validation error: %s", exc)
        print(f"Validation error: {exc}")
        return 2
    except (BinanceAPIException, BinanceRequestException) as exc:
        logger.exception("Binance API error: %s", exc)
        print(f"Binance API error: {exc}")
        return 3
    except Timeout as exc:
        logger.exception("Request timed out: %s", exc)
        print("Request timed out. Please try again.")
        return 4
    except ConnectionError as exc:
        logger.exception("Connection error: %s", exc)
        print("Network connection failed. Check your internet connection and Binance endpoint.")
        return 5
    except Exception as exc:  # pragma: no cover - defensive fallback
        logger.exception("Unexpected error: %s", exc)
        print(f"Unexpected error: {exc}")
        return 6


if __name__ == "__main__":
    sys.exit(main())
