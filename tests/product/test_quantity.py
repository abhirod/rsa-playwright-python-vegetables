import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.regression


def test_quantity_increase_and_decrease(products, data):
    name = data["product"]["name"]
    expect(products.quantity(name)).to_have_value("1")
    products.increase(name)
    products.increase(name)
    expect(products.quantity(name)).to_have_value("3")
    products.decrease(name)
    expect(products.quantity(name)).to_have_value("2")


def test_quantity_does_not_go_below_one(products, data):
    name = data["product"]["name"]
    products.decrease(name)
    expect(products.quantity(name)).to_have_value("1")
