import pytest
from pack.src.calc_calc_missing_refund import calc_missing_refund
from harness.kernel.testing import calc_view

def test_refund_with_meal_price():
    v = calc_view(
        snapshot={'order': {'meal_price': 10.50}},
        facts={'intent': 'missing_item', 'has_photo': False},
        params={'refund_approval_threshold': 30000},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert calc_missing_refund(v) == 1050

def test_refund_with_price():
    v = calc_view(
        snapshot={'order': {'price': 7.99}},
        facts={},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert calc_missing_refund(v) == 799

def test_refund_with_amount():
    v = calc_view(
        snapshot={'order': {'amount': 5.0}},
        facts={},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert calc_missing_refund(v) == 500

def test_refund_with_string_price():
    v = calc_view(
        snapshot={'order': {'meal_price': '12.34'}},
        facts={},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert calc_missing_refund(v) == 1234

def test_refund_default_unknown():
    v = calc_view(
        snapshot={'order': {'other': 'nothing'}},
        facts={},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert calc_missing_refund(v) == 1

def test_refund_order_none_raises():
    v = calc_view(
        snapshot={},
        facts={},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    with pytest.raises(ValueError):
        calc_missing_refund(v)

def test_refund_zero_price_default():
    v = calc_view(
        snapshot={'order': {'meal_price': 0}},
        facts={},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert calc_missing_refund(v) == 1

def test_refund_negative_price_default():
    v = calc_view(
        snapshot={'order': {'meal_price': -5}},
        facts={},
        params={},
        vars={},
        now='2026-01-02T10:00:00+00:00'
    )
    assert calc_missing_refund(v) == 1