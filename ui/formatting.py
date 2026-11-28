"""Text formatting shared by the notch views."""

import re
from decimal import ROUND_HALF_UP, Decimal

MAX_AMOUNT = 10**12

_MONEY = re.compile(r"^\$?\s*(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?$")
_PATH_BREAK = re.compile(r"[/\\]|[^/\\]{24}")


def money(amount: int) -> str:
    """18500 -> '$18,500'; -4500 -> '-$4,500'."""
    return f"-${-amount:,}" if amount < 0 else f"${amount:,}"


def money_short(amount: int) -> str:
    """18500 -> '$18.5k'; 20000 -> '$20k'; 950 -> '$950'; 1200000 -> '$1.2M'."""
    if abs(amount) < 1000:
        return money(amount)
    scaled, unit = abs(amount) / 1000, "k"
    if round(scaled, 1) >= 1000:
        scaled, unit = scaled / 1000, "M"
    number = f"{scaled:,.1f}".removesuffix(".0")
    return f"{'-' if amount < 0 else ''}${number}{unit}"


def parse_money(text: str) -> int:
    """'$18,500' or '18500' -> 18500. Raises ValueError for anything that is not an amount."""
    match = _MONEY.match(text.strip())
    if not match:
        raise ValueError(f"not an amount: {text!r}")
    digits = match.group(1).replace(",", "")
    if len(digits) > len(str(MAX_AMOUNT)):
        raise ValueError(f"amount is too large: {text!r}")
    amount = int(Decimal(digits + (match.group(2) or "")).quantize(Decimal(1), ROUND_HALF_UP))
    if amount > MAX_AMOUNT:
        raise ValueError(f"amount is too large: {text!r}")
    return amount


def clock(seconds: float) -> str:
    """84.2 -> '01:24 elapsed'."""
    total = max(0, int(seconds))
    return f"{total // 60:02d}:{total % 60:02d} elapsed"


def wrappable(path) -> str:
    """`path` with a zero-width space after each separator and after each 24 characters of a name.

    A label wraps between words and a path is one word: Qt breaks it after `/` only, not after `\\`
    and not inside a long name, and what does not fit in the line is cut off."""
    return _PATH_BREAK.sub("\\g<0>\u200b", str(path))
