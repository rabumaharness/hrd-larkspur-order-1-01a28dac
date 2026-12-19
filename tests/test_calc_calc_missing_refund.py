import pytest
from pack.src.calc_calc_missing_refund import calc_missing_refund
from harness.kernel.testing import calc_view

class TestCalcMissingRefund:
    def test_normal_with_meal_price(self):
        v = calc_view(
            snapshot={
                'order': {
                    'meal_price': 15.99
                }
            },
            facts={'intent': 'missing_item'},
            params={},
            vars={}
        )
        result = calc_missing_refund(v)
        assert result == 1599  # 15.99 * 100 = 1599 cents

    def test_normal_with_items_list(self):
        v = calc_view(
            snapshot={
                'order': {
                    'items': [
                        {'name': 'Burger', 'price': 12.50},
                        {'name': 'Fries', 'price': 3.99}
                    ]
                }
            },
            facts={'intent': 'missing_item'},
            params={},
            vars={}
        )
        result = calc_missing_refund(v)
        assert result == 1250  # First item price: 12.50 * 100

    def test_default_one_cent(self):
        v = calc_view(
            snapshot={
                'order': {}
            },
            facts={'intent': 'missing_item'},
            params={},
            vars={}
        )
        result = calc_missing_refund(v)
        assert result == 1

    def test_missing_order(self):
        v = calc_view(
            snapshot={},
            facts={'intent': 'missing_item'},
            params={},
            vars={}
        )
        with pytest.raises(ValueError, match='Order data is missing'):
            calc_missing_refund(v)

    def test_meal_price_zero(self):
        v = calc_view(
            snapshot={
                'order': {
                    'meal_price': 0
                }
            },
            facts={'intent': 'missing_item'},
            params={},
            vars={}
        )
        result = calc_missing_refund(v)
        assert result == 0

    def test_meal_price_in_cents(self):
        v = calc_view(
            snapshot={
                'order': {
                    'meal_price': 2000  # Already in cents
                }
            },
            facts={'intent': 'missing_item'},
            params={},
            vars={}
        )
        result = calc_missing_refund(v)
        assert result == 2000

    def test_meal_price_float_rounding(self):
        v = calc_view(
            snapshot={
                'order': {
                    'meal_price': 9.999
                }
            },
            facts={'intent': 'missing_item'},
            params={},
            vars={}
        )
        result = calc_missing_refund(v)
        assert result == 1000  # 9.999 * 100 rounded to 1000

    def test_default_when_no_price_field(self):
        v = calc_view(
            snapshot={
                'order': {
                    'items': [
                        {'name': 'Salad'}  # No price
                    ]
                }
            },
            facts={'intent': 'missing_item'},
            params={},
            vars={}
        )
        result = calc_missing_refund(v)
        assert result == 1