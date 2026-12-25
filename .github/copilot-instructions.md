# GreenKart UI tests

Stack: Python, pytest-playwright, Page Object Model, Allure.
Site under test: https://rahulshettyacademy.com/seleniumPractise/#/

## Layout
- `pages/` page and component objects, `models.py` for data
- `tests/product`, `tests/cart` suites; markers `smoke` and `regression`
- `testdata/dev.json`, `ci.json` test data, chosen by `--env`. Keep data out of test code.

## Commands
- Install: `pip install -r requirements.txt` and `playwright install chromium`
- Run: `pytest` (add `--headed --slowmo 500` to watch)
- Report: `npx allure@3.34.0 awesome allure-results --single-file -o allure-report`

## Rules
- Never weaken or delete an assertion to make a test pass. If the app is wrong, report a bug.
- Do not guess locators. Check the real page first.
- Each test creates its own data and can run alone.
