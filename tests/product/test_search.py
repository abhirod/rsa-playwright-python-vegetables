import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.regression


def test_search(products, search_case):
    products.search_box.fill(search_case["term"])
    expect(products.names).to_have_text(search_case["expected"])
