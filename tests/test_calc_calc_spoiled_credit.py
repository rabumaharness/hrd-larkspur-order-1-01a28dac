from pack.src.calc_calc_spoiled_credit import calc_spoiled_credit
from harness.kernel.testing import calc_view


def test_returns_meal_price_in_cents():
    v = calc_view(snapshot={'order': {'meal_price': 12.50}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_spoiled_credit(v) == 1250


def test_no_order_returns_one_cent():
    v = calc_view(snapshot={}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_spoiled_credit(v) == 1


def test_order_no_meal_price_returns_one_cent():
    v = calc_view(snapshot={'order': {}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_spoiled_credit(v) == 1


def test_zero_price_returns_one_cent():
    v = calc_view(snapshot={'order': {'meal_price': 0.0}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_spoiled_credit(v) == 1


def test_negative_price_returns_one_cent():
    v = calc_view(snapshot={'order': {'meal_price': -5.0}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_spoiled_credit(v) == 1


def test_price_rounding_half_up():
    v = calc_view(snapshot={'order': {'meal_price': 10.005}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_spoiled_credit(v) == 1001


def test_price_rounding_half_down():
    v = calc_view(snapshot={'order': {'meal_price': 10.0049}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_spoiled_credit(v) == 1000


def test_large_price():
    v = calc_view(snapshot={'order': {'meal_price': 999999.99}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_spoiled_credit(v) == 99999999
