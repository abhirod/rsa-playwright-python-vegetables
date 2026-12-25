import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.regression


def test_button_shows_added_and_then_resets(products, data):
    name = data["product"]["name"]
    products.add_to_cart(name)
    expect(products.action_button(name)).to_have_text("✔ ADDED")
    expect(products.action_button(name)).to_have_text("ADD TO CART", timeout=10_000)


def test_adding_same_product_twice_increases_quantity(products, preview, data):
    name, price = data["product"]["name"], data["product"]["price"]
    products.add_to_cart(name)
    expect(products.action_button(name)).to_have_text("ADD TO CART", timeout=10_000)
    products.add_to_cart(name)

    expect(preview.items_total).to_have_text("1")
    preview.open()
    [item] = preview.read_items(1)
    assert (item.qty, item.total) == (2, 2 * price)


def test_remove_item_from_bag(products, preview, data):
    name = data["product"]["name"]
    products.add_to_cart(name)
    preview.open()
    preview.items.filter(has_text=name).get_by_role("link", name="×").click()

    expect(preview.items).to_have_count(0)
    expect(preview.price_total).to_have_text("0")
