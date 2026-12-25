# GreenKart UI tests

    pip install -r requirements.txt
    playwright install chromium
    pytest
    npx allure@3.34.0 awesome allure-results --single-file -o allure-report

Open `allure-report/index.html`. In GitHub Actions, download the `allure-report` artifact.

## Suites and data

    pytest                  # dev data (ci data when CI variable is set)
    pytest --env=ci
    pytest -m smoke
    pytest tests/cart

Add the same keys to both files in `testdata/`.
