"""Pricing engine: quote ranges and the negotiation model. No PyQt."""

from collections.abc import Iterable
from dataclasses import dataclass

BASE = {"FastAPI backend": 8000, "Web application": 5000, "3D rendering": 5000}
WEEK = {"2–4 weeks": 1.0, "4–6 weeks": 1.25, "8+ weeks": 1.6}
RET = {"None": (1.0, 0), "3 months": (1.2, 1200), "6 months": (1.45, 2400)}

SERVICES = tuple(BASE)
TIMELINES = tuple(WEEK)
RETAINERS = tuple(RET)

DEFAULT_TARGET = 18500
DEFAULT_FLOOR = 14000


def quote(services: Iterable[str], timeline: str, retainer: str) -> tuple[int, int, int, int]:
    """Return (low, high, build cost, monthly support) for the selection.

    A service named more than once is charged once.
    """
    services = [services] if isinstance(services, str) else list(dict.fromkeys(services))
    for service in services:
        if service not in BASE:
            raise ValueError(f"unknown service: {service!r}")
    if timeline not in WEEK:
        raise ValueError(f"unknown timeline: {timeline!r}")
    if retainer not in RET:
        raise ValueError(f"unknown retainer: {retainer!r}")
    if not services:
        return 0, 0, 0, 0
    build = sum(BASE[s] for s in services) * WEEK[timeline]
    mult, support = RET[retainer]
    lo, hi = int(build * mult), int(build * mult * 1.3)
    return lo, hi, int(build), support


@dataclass(frozen=True)
class Lever:
    key: str
    label: str
    delta: int
    arr: int = 0
    note: str = ""


LEVERS: tuple[Lever, ...] = (
    Lever("scope", "Trade scope: Drop 3D modeler", -2500,
          note="Removes WebGL preview pipeline · Saves engineering hours"),
    Lever("logo", "Case study & logo waiver discount", -1000,
          note="Client allows featured video case study and testimonial"),
    Lever("retainer", "Upfront quarterly retainer lock", 0, arr=600,
          note="Pay 3 mo upfront at $1,200/mo instead of month-to-month"),
)
_LEVERS = {lever.key: lever for lever in LEVERS}


@dataclass(frozen=True)
class Negotiation:
    target: int
    floor: int
    current: int
    concession: int
    headroom: int
    arr_bonus: int
    below_floor: bool


def negotiate(applied: Iterable[str] = (), target: int = DEFAULT_TARGET,
              floor: int = DEFAULT_FLOOR) -> Negotiation:
    """Price after the applied trade levers, measured against the target and the floor."""
    if target < 0 or floor < 0:
        raise ValueError("target and floor must not be negative")
    if floor > target:
        raise ValueError(f"floor {floor} is above target {target}")
    keys = [applied] if isinstance(applied, str) else list(dict.fromkeys(applied))
    for key in keys:
        if key not in _LEVERS:
            raise ValueError(f"unknown lever: {key!r}")
    levers = [_LEVERS[key] for key in keys]
    current = target + sum(lever.delta for lever in levers)
    return Negotiation(
        target=target,
        floor=floor,
        current=current,
        concession=target - current,
        headroom=current - floor,
        arr_bonus=sum(lever.arr for lever in levers),
        below_floor=current < floor,
    )
