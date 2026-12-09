import pytest

from pricing import invoice_total


def test_ten_percent_discount():
    assert invoice_total([(120.0, 1), (40.0, 2)], 10) == 180.0


def test_no_discount_preserves_quantities():
    assert invoice_total([(120.0, 1), (40.0, 2)], 0) == 200.0


def test_empty_invoice_stays_zero():
    assert invoice_total([], 10) == 0.0


def test_full_discount():
    assert invoice_total([(50.0, 4)], 100) == 0.0


def test_fractional_percentage():
    assert invoice_total([(125.0, 2)], 12.5) == 218.75


def test_default_discount_is_zero():
    assert invoice_total([(12.5, 3)]) == 37.5


def test_negative_discount_is_rejected():
    with pytest.raises(ValueError):
        invoice_total([(20.0, 1)], -1)


def test_excess_discount_is_rejected():
    with pytest.raises(ValueError):
        invoice_total([(20.0, 1)], 101)
