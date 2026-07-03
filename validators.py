"""Input validation helpers for trading commands."""

from __future__ import annotations

import re
from typing import Optional

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}
SYMBOL_PATTERN = re.compile(r"^[A-Z0-9]{2,20}$")


def validate_symbol(symbol: str) -> str:
    """Validate the trading symbol."""
    if not isinstance(symbol, str) or not symbol.strip():
        raise ValueError("Symbol cannot be empty.")

    normalized = symbol.strip().upper()
    if not SYMBOL_PATTERN.fullmatch(normalized):
        raise ValueError("Symbol must be alphanumeric and contain no spaces (for example BTCUSDT).")
    return normalized


def validate_side(side: str) -> str:
    """Validate the order side."""
    if not isinstance(side, str) or not side.strip():
        raise ValueError("Side cannot be empty.")

    normalized = side.strip().upper()
    if normalized not in VALID_SIDES:
        raise ValueError("Side must be either BUY or SELL.")
    return normalized


def validate_order_type(order_type: str) -> str:
    """Validate the order type."""
    if not isinstance(order_type, str) or not order_type.strip():
        raise ValueError("Order type cannot be empty.")

    normalized = order_type.strip().upper()
    if normalized not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be either MARKET or LIMIT.")
    return normalized


def validate_quantity(quantity: float | str) -> float:
    """Validate the order quantity."""
    try:
        value = float(quantity)
    except (TypeError, ValueError) as exc:
        raise ValueError("Quantity must be a valid number.") from exc

    if value <= 0:
        raise ValueError("Quantity must be greater than zero.")
    return value


def validate_price(price: Optional[float | str], order_type: str) -> Optional[float]:
    """Validate the order price for LIMIT orders."""
    if order_type != "LIMIT":
        return None

    if price is None:
        raise ValueError("Price is required for LIMIT orders.")

    try:
        value = float(price)
    except (TypeError, ValueError) as exc:
        raise ValueError("Price must be a valid number.") from exc

    if value <= 0:
        raise ValueError("Price must be greater than zero.")
    return value
