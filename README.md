@"
# SauceDemo Test Automation Framework
![SauceDemo Selenium CI](https://github.com/AshishSankhat/saucedemo-selenium-pytest-pom/actions/workflows/tests.yml/badge.svg)

End-to-end UI test automation suite for [SauceDemo](https://www.saucedemo.com/) built with **Python**, **Selenium WebDriver**, and **Pytest** using the **Page Object Model (POM)**.

## Features
- **Page Object Model (POM):** Separated locators and actions (`pages/`) from test logic (`tests/`).
- **Data-Driven Testing:** Parametrized login tests powered by JSON and CSV (`test_data/`).
- **Reusable Fixtures:** Centralized WebDriver setup/teardown and chained page fixtures (`conftest.py`).
- **HTML Reporting:** Self-contained test execution reports via `pytest-html`.

## Project Structure
- `pages/` – Page Object classes (`LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`)
- `tests/` – Pytest test modules (32 automated scenarios)
- `test_data/` – `login_data.json` and `login_data.csv`
- `utils/` – `config.py` and `test_data.py`
- `conftest.py` – WebDriver fixture & setup/teardown
- `pytest.ini` – Pytest configuration and custom markers
- `requirements.txt` – Project dependencies

## How to Run
```bash
git clone [https://github.com/AshishSankhat/saucedemo-selenium-pytest-pom.git](https://github.com/AshishSankhat/saucedemo-selenium-pytest-pom.git)
cd saucedemo-selenium-pytest-pom
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pytest --html=reports/report.html --self-contained-html