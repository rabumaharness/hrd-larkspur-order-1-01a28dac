from pack.src.calc_calc_spoiled_credit import calc_spoiled_credit
from harness.kernel.testing import calc_view

def test_spoiled_credit_with_price():
    v = calc_view(
        snapshot={"order": {"meal_price": 2500}},
        facts={"intent": "spoiled_item", "has_photo": True},
        params={"refund_approval_threshold": 30000},
        vars={},
        now="2026-01-02T10:00:00+00:00"
    )
    assert calc_spoiled_credit(v) == 2500

def test_spoiled_credit_default_one_cent():
    v = calc_view(
        snapshot={"order": {}},
        facts={"intent": "spoiled_item", "has_photo": True},
        params={"refund_approval_threshold": 30000},
        vars={},
        now="2026-01-02T10:00:00+00:00"
    )
    assert calc_spoiled_credit(v) == 1

def test_spoiled_credit_zero_price():
    v = calc_view(
        snapshot={"order": {"meal_price": 0}},
        facts={"intent": "spoiled_item", "has_photo": True},
        params={"refund_approval_threshold": 30000},
        vars={},
        now="2026-01-02T10:00:00+00:00"
    )
    assert calc_spoiled_credit(v) == 0

def test_spoiled_credit_large_price():
    v = calc_view(
        snapshot={"order": {"meal_price": 1_000_000_000}},
        facts={"intent": "spoiled_item", "has_photo": True},
        params={"refund_approval_threshold": 30000},
        vars={},
        now="2026-01-02T10:00:00+00:00"
    )
    assert calc_spoiled_credit(v) == 1_000_000_000

def test_spoiled_credit_negative_price():
    v = calc_view(
        snapshot={"order": {"meal_price": -100}},
        facts={"intent": "spoiled_item", "has_photo": True},
        params={"refund_approval_threshold": 30000},
        vars={},
        now="2026-01-02T10:00:00+00:00"
    )
    assert calc_spoiled_credit(v) == -100

def test_spoiled_credit_missing_order_raises():
    import pytest
    v = calc_view(
        snapshot={},
        facts={"intent": "spoiled_item", "has_photo": True},
        params={"refund_approval_threshold": 30000},
        vars={},
        now="2026-01-02T10:00:00+00:00"
    )
    with pytest.raises(ValueError):
        calc_spoiled_credit(v)

def test_spoiled_credit_none_meal_price():
    v = calc_view(
        snapshot={"order": {"meal_price": None}},
        facts={"intent": "spoiled_item", "has_photo": True},
        params={"refund_approval_threshold": 30000},
        vars={},
        now="2026-01-02T10:00:00+00:00"
    )
    assert calc_spoiled_credit(v) == 1