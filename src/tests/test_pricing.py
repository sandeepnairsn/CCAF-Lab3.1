from northpeak.pricing import (
    apply_member_discount,
    shipping_cost,
    order_total,
    loyalty_points,
    gift_wrap_fee,
    GIFT_WRAP_FEE,
)


def test_member_discount():
    assert apply_member_discount(100.0, True) == 90.0
    assert apply_member_discount(100.0, False) == 100.0


def test_free_shipping_threshold():
    assert shipping_cost(74.99) == 7.95
    assert shipping_cost(75.0) == 0.0


def test_order_total_member_crosses_threshold():
    # 80 -> 72 after discount, which is below the free-shipping threshold.
    assert order_total(80.0, is_member=True) == round(72.0 + 7.95, 2)


def test_negative_subtotal_rejected():
    import pytest
    with pytest.raises(ValueError):
        order_total(-1.0)


def test_loyalty_points_rounds_down_to_whole_dollars():
    assert loyalty_points(9.99) == 9
    assert loyalty_points(10.0) == 10
    assert loyalty_points(10.5) == 10


def test_loyalty_points_negative_subtotal_rejected():
    import pytest
    with pytest.raises(ValueError):
        loyalty_points(-1.0)


def test_gift_wrap_fee_returns_flat_fee():
    assert gift_wrap_fee() == GIFT_WRAP_FEE