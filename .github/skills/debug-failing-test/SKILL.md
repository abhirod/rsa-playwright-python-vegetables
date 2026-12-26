---
name: debug-failing-test
description: Use when a Playwright test fails or is flaky, locally or in GitHub Actions.
---
1. Run only that test: `pytest <file>::<test> --headed`.
2. Open the trace: `playwright show-trace test-results/<folder>/trace.zip`.
3. Decide the cause: locator, timing, test data, or application bug.
4. Fix locator or timing problems with better locators and `expect()`, not sleeps.
5. For an application bug, keep the assertion and report steps, expected and actual.
6. Check previous commits to see how fixes were made for similar issues.
7. Run the test 3 times to confirm the fix.
