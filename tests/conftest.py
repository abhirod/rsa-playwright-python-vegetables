import json
import os
from pathlib import Path

import allure
import pytest
from playwright.sync_api import Page

# from playwright.sync_api import expect

from pages.cart_preview import CartPreview
from pages.checkout_page import CheckoutPage
from pages.product_page import ProductPage

DATA_DIR = Path(__file__).parent.parent / "testdata"
# test argument name -> key in the data file
DATA_PARAMS = {"search_case": "search", "price_case": "prices", "order_case": "orders"}

# expect.set_options(timeout=10_000)  # default is 5 seconds


def pytest_addoption(parser):
    default = os.getenv("TEST_ENV") or ("ci" if os.getenv("CI") else "dev")
    parser.addoption("--env", default=default, choices=["dev", "ci"])


def load_data(config) -> dict:
    path = DATA_DIR / f"{config.getoption('--env')}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def pytest_generate_tests(metafunc):
    for argument, key in DATA_PARAMS.items():
        if argument in metafunc.fixturenames:
            cases = load_data(metafunc.config)[key]
            metafunc.parametrize(argument, cases, ids=[c["id"] for c in cases])


@pytest.fixture(scope="session")
def data(pytestconfig) -> dict:
    return load_data(pytestconfig)


@pytest.fixture
def products(page: Page, data) -> ProductPage:
    product_page = ProductPage(page, data["base_url"])
    product_page.open()
    return product_page


@pytest.fixture
def preview(page: Page) -> CartPreview:
    return CartPreview(page)


@pytest.fixture
def checkout(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


# Fixed screen size and ignore certificate errors
# @pytest.fixture(scope="session")
# def browser_context_args(browser_context_args):
#     return {
#         **browser_context_args,
#         "viewport": {"width": 1920, "height": 1080},
#         "ignore_https_errors": True,
#     }


# Block analytics calls to make tests faster
# @pytest.fixture(autouse=True)
# def block_trackers(page: Page):
#     page.route("**/*googletagmanager.com/**", lambda route: route.abort())


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the Allure report when a test fails."""
    outcome = yield
    report = outcome.get_result()
    page = getattr(item, "funcargs", {}).get("page")
    if report.when == "call" and report.failed and page and not page.is_closed():
        allure.attach(
            page.screenshot(full_page=True),
            name="failure-screenshot",
            attachment_type=allure.attachment_type.PNG,
        )
