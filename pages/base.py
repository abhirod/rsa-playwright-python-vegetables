from abc import ABC, abstractmethod

import allure

from playwright.sync_api import Locator, Page, expect

from pages.models import CartItem


class BaseComponent:
    """Anything that works on a browser page."""

    def __init__(self, page: Page):
        self.page = page


class BaseCartList(BaseComponent, ABC):
    """A list of cart items. Child classes say where the rows are and how to read one."""

    @property
    @abstractmethod
    def rows(self) -> Locator: ...

    @abstractmethod
    def _parse_row(self, row: Locator) -> CartItem: ...

    def read_items(self, expected_count: int) -> list[CartItem]:
        with allure.step(f"Read {type(self).__name__} items"):
            expect(self.rows).to_have_count(expected_count)  # all() does not wait
            return [self._parse_row(row) for row in self.rows.all()]
