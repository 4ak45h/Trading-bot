"""Order placement functions for Binance Futures testnet."""

from __future__ import annotations

from typing import Any, Optional

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from requests.exceptions import Timeout

from .logging_config import logger


def place_market_order(
    symbol: str,
    side: str,
    quantity: float,
    client: Optional[Client] = None,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Place a market order on Binance Futures testnet."""
    logger.info("Placing market order | symbol=%s | side=%s | quantity=%s", symbol, side, quantity)
    if dry_run:
        return {
            "orderId": -1,
            "status": "DRY_RUN",
            "executedQty": "0",
            "avgPrice": "0",
            "success": True,
        }

    if client is None:
        raise ValueError("A Binance client instance is required for live orders.")

    try:
        response = client.futures_create_order(symbol=symbol, side=side, type="MARKET", quantity=quantity)
        logger.info("Market order response: %s", response)
        return {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty", "0"),
            "avgPrice": response.get("avgPrice", "0"),
            "success": True,
        }
    except (BinanceAPIException, BinanceRequestException, Timeout, ConnectionError) as exc:
        logger.exception("Failed to place market order: %s", exc)
        raise


def place_limit_order(
    symbol: str,
    side: str,
    quantity: float,
    price: float,
    client: Optional[Client] = None,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Place a limit order on Binance Futures testnet."""
    logger.info("Placing limit order | symbol=%s | side=%s | quantity=%s | price=%s", symbol, side, quantity, price)
    if dry_run:
        return {
            "orderId": -1,
            "status": "DRY_RUN",
            "executedQty": "0",
            "avgPrice": "0",
            "success": True,
        }

    if client is None:
        raise ValueError("A Binance client instance is required for live orders.")

    try:
        response = client.futures_create_order(symbol=symbol, side=side, type="LIMIT", quantity=quantity, price=price, timeInForce="GTC")
        logger.info("Limit order response: %s", response)
        return {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty", "0"),
            "avgPrice": response.get("avgPrice", "0"),
            "success": True,
        }
    except (BinanceAPIException, BinanceRequestException, Timeout, ConnectionError) as exc:
        logger.exception("Failed to place limit order: %s", exc)
        raise
