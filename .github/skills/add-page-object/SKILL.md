---
name: add-page-object
description: Use when adding a page object or component object for a new page or widget of the GreenKart site.
---
1. Inspect the real page and note roles, placeholders and test ids.
2. Create `pages/<name>.py` with one class. Use a component class for parts like header or popup.
3. Define locators in `__init__` and actions as methods with `@allure.step`.
4. Return data using dataclasses from `pages/models.py`.
5. Add a fixture in `tests/conftest.py`.

Follow `pages/cart_preview.py` as the sample.
