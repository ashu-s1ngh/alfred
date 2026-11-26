"""core/quoter.py: quote ranges and the negotiation model."""

import dataclasses
import itertools

import pytest

from core import quoter
from core.quoter import (
    BASE,
    DEFAULT_FLOOR,
    DEFAULT_TARGET,
    LEVERS,
    RET,
    RETAINERS,
    SERVICES,
    TIMELINES,
    WEEK,
    Lever,
    Negotiation,
    negotiate,
    quote,
)

API, WEB, R3D = "FastAPI backend", "Web application", "3D rendering"

# (services, timeline, retainer) -> (lo, hi, build, support), taken from the first prototype.
KNOWN_QUOTES = [
    ([API, WEB], "4–6 weeks", "3 months", (19500, 25350, 16250, 1200)),
    ([API], "2–4 weeks", "None", (8000, 10400, 8000, 0)),
    ([API], "4–6 weeks", "3 months", (12000, 15600, 10000, 1200)),
    ([WEB], "8+ weeks", "6 months", (11600, 15080, 8000, 2400)),
    ([R3D], "4–6 weeks", "None", (6250, 8125, 6250, 0)),
    ([API, R3D], "8+ weeks", "3 months", (24960, 32448, 20800, 1200)),
    ([WEB, R3D], "4–6 weeks", "6 months", (18125, 23562, 12500, 2400)),
    ([API, WEB, R3D], "2–4 weeks", "None", (18000, 23400, 18000, 0)),
    ([API, WEB, R3D], "4–6 weeks", "3 months", (27000, 35100, 22500, 1200)),
    ([API, WEB, R3D], "8+ weeks", "6 months", (41760, 54288, 28800, 2400)),
]


def prototype_quote(services, timeline, retainer):
    """The first prototype's formula, kept here as the reference for today's numbers."""
    build = sum(BASE[s] for s in services) * WEEK[timeline]
    mult, support = RET[retainer]
    return int(build * mult), int(build * mult * 1.3), int(build), support


# --- price tables -------------------------------------------------------------------------

def test_price_tables_keep_todays_numbers():
    assert BASE == {API: 8000, WEB: 5000, R3D: 5000}
    assert WEEK == {"2–4 weeks": 1.0, "4–6 weeks": 1.25, "8+ weeks": 1.6}
    assert RET == {"None": (1.0, 0), "3 months": (1.2, 1200), "6 months": (1.45, 2400)}


def test_name_tuples_follow_dict_order():
    assert SERVICES == (API, WEB, R3D) == tuple(BASE)
    assert TIMELINES == ("2–4 weeks", "4–6 weeks", "8+ weeks") == tuple(WEEK)
    assert RETAINERS == ("None", "3 months", "6 months") == tuple(RET)
    for names in (SERVICES, TIMELINES, RETAINERS):
        assert isinstance(names, tuple)


# --- quote --------------------------------------------------------------------------------

@pytest.mark.parametrize("services, timeline, retainer, expected", KNOWN_QUOTES)
def test_known_totals(services, timeline, retainer, expected):
    assert quote(services, timeline, retainer) == expected


def test_every_combination_matches_the_prototype_formula():
    subsets = [list(c) for n in range(1, len(SERVICES) + 1)
               for c in itertools.combinations(SERVICES, n)]
    for services, timeline, retainer in itertools.product(subsets, TIMELINES, RETAINERS):
        assert quote(services, timeline, retainer) == prototype_quote(services, timeline, retainer)


def test_quote_returns_whole_dollars():
    result = quote([WEB, R3D], "4–6 weeks", "6 months")
    assert len(result) == 4
    assert all(type(amount) is int for amount in result)


def test_high_end_is_not_below_low_end():
    for timeline, retainer in itertools.product(TIMELINES, RETAINERS):
        lo, hi, build, support = quote(list(SERVICES), timeline, retainer)
        assert 0 < build <= lo <= hi
        assert support >= 0


def test_order_of_services_does_not_matter():
    assert quote([WEB, API], "4–6 weeks", "3 months") == (19500, 25350, 16250, 1200)


def test_services_may_be_any_iterable():
    expected = (19500, 25350, 16250, 1200)
    assert quote((API, WEB), "4–6 weeks", "3 months") == expected
    assert quote(iter([API, WEB]), "4–6 weeks", "3 months") == expected


def test_a_repeated_service_is_charged_once():
    once = quote([API, WEB], "4–6 weeks", "3 months")
    assert quote([API, WEB, API], "4–6 weeks", "3 months") == once
    assert quote(iter([WEB, API, WEB, API, API]), "4–6 weeks", "3 months") == once
    assert quote([API, API], "2–4 weeks", "None") == quote([API], "2–4 weeks", "None") == (
        8000, 10400, 8000, 0)


def test_a_repeated_unknown_service_is_still_rejected():
    with pytest.raises(ValueError, match="Mobile app"):
        quote([API, "Mobile app", "Mobile app"], "2–4 weeks", "None")


@pytest.mark.parametrize("timeline, retainer", list(itertools.product(
    ("2–4 weeks", "4–6 weeks", "8+ weeks"), ("None", "3 months", "6 months"))))
def test_empty_selection_is_all_zero(timeline, retainer):
    assert quote([], timeline, retainer) == (0, 0, 0, 0)


def test_unknown_service_raises_value_error_naming_it():
    with pytest.raises(ValueError, match="Blockchain"):
        quote([API, "Blockchain"], "4–6 weeks", "3 months")


def test_unknown_timeline_raises_value_error_naming_it():
    with pytest.raises(ValueError, match="2 days"):
        quote([API], "2 days", "3 months")


def test_unknown_retainer_raises_value_error_naming_it():
    with pytest.raises(ValueError, match="99 years"):
        quote([API], "4–6 weeks", "99 years")


def test_hyphen_instead_of_en_dash_is_not_a_known_timeline():
    with pytest.raises(ValueError):
        quote([API], "4-6 weeks", "None")


def test_bad_inputs_are_not_reported_as_key_errors():
    for args in ((["nope"], "4–6 weeks", "None"), ([API], "nope", "None"), ([API], "4–6 weeks", "nope")):
        with pytest.raises(Exception) as caught:
            quote(*args)
        assert isinstance(caught.value, ValueError)
        assert not isinstance(caught.value, LookupError)


# --- levers -------------------------------------------------------------------------------

def test_default_target_and_floor():
    assert (DEFAULT_TARGET, DEFAULT_FLOOR) == (18500, 14000)


def test_levers_keys_order_and_amounts():
    assert isinstance(LEVERS, tuple)
    assert [lever.key for lever in LEVERS] == ["scope", "logo", "retainer"]
    by_key = {lever.key: lever for lever in LEVERS}
    assert (by_key["scope"].delta, by_key["scope"].arr) == (-2500, 0)
    assert (by_key["logo"].delta, by_key["logo"].arr) == (-1000, 0)
    assert (by_key["retainer"].delta, by_key["retainer"].arr) == (0, 600)
    for lever in LEVERS:
        assert isinstance(lever, Lever)
        assert lever.label.strip()


def test_lever_defaults_and_immutability():
    lever = Lever("x", "Label", -5)
    assert (lever.arr, lever.note) == (0, "")
    with pytest.raises(dataclasses.FrozenInstanceError):
        lever.delta = 0


# --- negotiate ----------------------------------------------------------------------------

def test_negotiate_with_nothing_applied():
    assert negotiate() == Negotiation(target=18500, floor=14000, current=18500, concession=0,
                                      headroom=4500, arr_bonus=0, below_floor=False)


@pytest.mark.parametrize("applied, current, concession, headroom, arr_bonus", [
    (["scope"], 16000, 2500, 2000, 0),
    (["logo"], 17500, 1000, 3500, 0),
    (["retainer"], 18500, 0, 4500, 600),
    (["scope", "logo"], 15000, 3500, 1000, 0),
    (["scope", "retainer"], 16000, 2500, 2000, 600),
    (["scope", "logo", "retainer"], 15000, 3500, 1000, 600),
])
def test_negotiate_arithmetic(applied, current, concession, headroom, arr_bonus):
    result = negotiate(applied)
    assert (result.current, result.concession, result.headroom, result.arr_bonus) == (
        current, concession, headroom, arr_bonus)
    assert (result.target, result.floor) == (18500, 14000)
    assert result.below_floor is False


def test_negotiate_identities_hold_for_every_lever_combination():
    keys = [lever.key for lever in LEVERS]
    deltas = {lever.key: lever.delta for lever in LEVERS}
    arrs = {lever.key: lever.arr for lever in LEVERS}
    for n in range(len(keys) + 1):
        for applied in itertools.combinations(keys, n):
            result = negotiate(applied, target=20000, floor=17000)
            assert result.current == 20000 + sum(deltas[k] for k in applied)
            assert result.concession == 20000 - result.current
            assert result.headroom == result.current - 17000
            assert result.arr_bonus == sum(arrs[k] for k in applied)
            assert result.below_floor is (result.current < 17000)


def test_negotiate_accepts_any_iterable_in_any_order():
    expected = negotiate(["scope", "logo"])
    assert negotiate(("logo", "scope")) == expected
    assert negotiate({"scope", "logo"}) == expected
    assert negotiate(key for key in ("scope", "logo")) == expected


def test_below_floor_when_levers_cut_through_the_floor():
    result = negotiate(["scope", "logo"], target=17000, floor=14000)
    assert (result.current, result.headroom, result.below_floor) == (13500, -500, True)


def test_exactly_at_the_floor_is_not_below_it():
    result = negotiate(["scope", "logo"], target=17500, floor=14000)
    assert (result.current, result.headroom, result.below_floor) == (14000, 0, False)


def test_custom_target_and_floor_are_reported_back():
    result = negotiate(target=30000, floor=30000)
    assert (result.target, result.floor, result.current, result.headroom) == (30000, 30000, 30000, 0)


@pytest.mark.parametrize("applied", [["bogus"], ["scope", "bogus"], ["Scope"], [""]])
def test_unknown_lever_key_raises_value_error(applied):
    with pytest.raises(ValueError):
        negotiate(applied)


def test_unknown_lever_error_names_the_key():
    with pytest.raises(ValueError, match="bogus"):
        negotiate(["logo", "bogus"])


def test_floor_above_target_raises_value_error():
    with pytest.raises(ValueError):
        negotiate(target=10000, floor=10001)


@pytest.mark.parametrize("target, floor", [(-1, 0), (18500, -1), (-5, -10)])
def test_negative_amounts_raise_value_error(target, floor):
    with pytest.raises(ValueError):
        negotiate(target=target, floor=floor)


def test_negotiation_is_immutable():
    result = negotiate()
    with pytest.raises(dataclasses.FrozenInstanceError):
        result.current = 1


def test_negotiate_does_not_change_the_levers():
    before = LEVERS
    negotiate(["scope", "logo", "retainer"])
    assert quoter.LEVERS is before and quoter.LEVERS == before
