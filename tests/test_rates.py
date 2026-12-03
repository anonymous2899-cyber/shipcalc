import pytest

from shipcalc.rates import shipping_cost


@pytest.mark.parametrize(
    "zone, weight, expected",
    [
        ("local", 1, 6.0),
        ("national", 2, 13.5),
        ("international", 0.5, 27.25),
    ],
)
def test_cost_by_zone(zone, weight, expected):
    assert shipping_cost(zone, weight) == expected


def test_free_local_shipping_over_threshold():
    assert shipping_cost("local", 3, order_total=100) == 0.0


def test_no_free_shipping_outside_local():
    assert shipping_cost("national", 1, order_total=500) == 11.5


@pytest.mark.parametrize("weight", [0, -2])
def test_weight_must_be_positive(weight):
    with pytest.raises(ValueError, match="positive"):
        shipping_cost("local", weight)


def test_unknown_zone():
    with pytest.raises(ValueError, match="unknown zone"):
        shipping_cost("moon", 1)
