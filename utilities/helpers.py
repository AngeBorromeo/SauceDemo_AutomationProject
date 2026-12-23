import re
from decimal import Decimal, ROUND_HALF_UP

from config import config


def product_slug(name: str) -> str:
    return name.lower().replace(" ", "-")


def parse_money(text: str) -> Decimal:
    match = re.search(r"\$(\d+(?:\.\d+)?)", text)
    if not match:
        raise ValueError(f"No money value found in text: {text!r}")
    return Decimal(match.group(1))


def calculate_tax(subtotal: Decimal) -> Decimal:
    return (Decimal(subtotal) * Decimal(config.TAX_RATE)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


def money(value) -> Decimal:
    return Decimal(str(value)).quantize(Decimal("0.01"))
