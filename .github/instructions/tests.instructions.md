---
applyTo: "tests/**/*.py,pages/**/*.py"
---
- Locator order: role, label, placeholder, test id. Then `filter()`. CSS only if nothing else exists.
- No XPath, no `nth()` to pick a product, no `fdprocessedid`.
- Use `expect()` for UI checks. No `sleep` or `wait_for_timeout`.
- Locators and actions live in `pages/`. Assertions about results live in `tests/`.
- Add `@allure.step` to page object actions.
- Use `parametrize` for data variations.
