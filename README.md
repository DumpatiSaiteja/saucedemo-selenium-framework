# SauceDemo Web Test Automation Framework

![Test report](report.png)

UI test automation for the public demo shop https://www.saucedemo.com using
**Python, Selenium WebDriver, Pytest and the Page Object Model (POM)**.

## What is covered
- Login: valid, locked-out user, wrong password, empty fields, logout
- Products: item count, sorting by price and name
- Cart: add, multiple items, view, remove
- Checkout: full purchase flow and mandatory-field validation

18 automated test scenarios in total (see `docs/test_cases.md` for the matching manual test cases).

## Project structure
```
pages/      page objects (BasePage, LoginPage, InventoryPage, CartPage, CheckoutPage)
tests/      pytest test files grouped by feature
utils/      test data
docs/       manual test cases and bug report template
reports/    HTML report and failure screenshots (generated)
conftest.py driver and login fixtures, screenshot-on-failure hook
```

## Setup
Requires Python 3.9+ and Google Chrome.
```
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```
pytest                    # all tests, headless, HTML report in reports/report.html
pytest -m smoke           # only smoke tests
pytest --headed           # watch the browser
pytest tests/test_login.py
```

## Design notes
- Explicit waits only (no `time.sleep`)
- Locators live in page objects, tests contain no Selenium calls
- Failed tests save a screenshot and embed it in the HTML report
- Parametrized tests cover multiple negative cases without duplicated code
