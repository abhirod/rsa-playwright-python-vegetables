import allure
from playwright.sync_api import Locator, Page, expect

from pages.base import BaseComponent
from pages.models import CartItem


class ProductPage(BaseComponent):
    def __init__(self, page: Page, url: str):
        super().__init__(page)
        self.url = url
        self.search_box = page.get_by_placeholder(
            "Search for Vegetables and Fruits")
        self.cards = page.locator(".product:visible").filter(
            has=page.get_by_role("heading")
        )
        self.names = self.cards.get_by_role("heading")

    @allure.step("Open product page")
    def open(self) -> None:
        self.page.goto(self.url)

    def card(self, name: str) -> Locator:
        return self.cards.filter(
            has=self.page.get_by_role("heading", name=name, exact=True)
        )

    def quantity(self, name: str) -> Locator:
        return self.card(name).get_by_role("spinbutton")

    def increase(self, name: str) -> None:
        quantity = self.quantity(name)
        current = int(quantity.input_value())
        self.card(name).get_by_role("link", name="+").click()
        expect(quantity).to_have_value(str(current + 1))

    def decrease(self, name: str) -> None:
        quantity = self.quantity(name)
        current = int(quantity.input_value())
        self.card(name).get_by_role("link", name="–").click()
        expect(quantity).to_have_value(str(current - 1))

    def action_button(self, name: str) -> Locator:
        # no name filter: the text changes after a click
        return self.card(name).get_by_role("button")

    @allure.step("Add {qty} x {name} to cart")
    def add_to_cart(self, name: str, qty: int = 1) -> CartItem:
        for _ in range(qty - 1):
            self.increase(name)

        # rupee sign comes from CSS (::before), so the text is only digits
        price = int(self.card(name).locator(".product-price").inner_text())
        action = self.action_button(name)
        action.click()
        expect(action).to_have_text("✔ ADDED")
        expect(action).to_have_text("ADD TO CART", timeout=10_000)
        return CartItem(name, qty, price, qty * price)
