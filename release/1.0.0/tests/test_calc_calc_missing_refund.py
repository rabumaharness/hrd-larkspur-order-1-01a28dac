from decimal import Decimal, InvalidOperation as _InvalidOperation
from pack.src.calc_calc_missing_refund import calc_missing_refund
from harness.kernel.testing import calc_view

def test_meal_price_none_defaults():
    v = calc_view(snapshot={'order': {'meal_price': None}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1

def test_meal_price_zero_defaults():
    v = calc_view(snapshot={'order': {'meal_price': 0}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1

def test_meal_price_positive_int():
    v = calc_view(snapshot={'order': {'meal_price': 1500}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 150000

def test_meal_price_positive_float():
    v = calc_view(snapshot={'order': {'meal_price': 10.99}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1099

def test_meal_price_string_positive():
    v = calc_view(snapshot={'order': {'meal_price': '5.50'}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 550

def test_meal_price_unconvertible_string_defaults():
    v = calc_view(snapshot={'order': {'meal_price': 'free'}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1

def test_missing_order_defaults():
    v = calc_view(snapshot={}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1

def test_meal_price_negative_defaults():
    v = calc_view(snapshot={'order': {'meal_price': -10}}, facts={}, params={}, vars={}, now='2026-01-02T10:00:00+00:00')
    assert calc_missing_refund(v) == 1
