from pack.src.calc_calc_missing_refund import calc_missing_refund
from harness.kernel.testing import calc_view

def test_missing_meal_price_defaults():
    v = calc_view(snapshot={'order': {}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1

def test_meal_price_positive_int():
    v = calc_view(snapshot={'order': {'meal_price': 20}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 2000

def test_meal_price_zero_gives_one():
    v = calc_view(snapshot={'order': {'meal_price': 0}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1

def test_meal_price_negative_gives_one():
    v = calc_view(snapshot={'order': {'meal_price': -5}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1

def test_meal_price_float():
    v = calc_view(snapshot={'order': {'meal_price': 9.99}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 999

def test_meal_price_string_number():
    v = calc_view(snapshot={'order': {'meal_price': '15.50'}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1550

def test_meal_price_unconvertible_string_defaults():
    v = calc_view(snapshot={'order': {'meal_price': 'free'}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1

def test_missing_order_defaults():
    v = calc_view(snapshot={}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1
