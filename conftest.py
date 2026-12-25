import os
from pathlib import Path
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions
from utils.config import BROWSER


@pytest.fixture
def driver():
    headless = os.getenv("HEADLESS", "false").lower() == "true"

    if BROWSER == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)

    elif BROWSER == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")
        driver = webdriver.Firefox(options=options)

    else:
        raise ValueError("Unsupported browser.")

    try:
        if not headless:
            driver.maximize_window()
        yield driver
    finally:
        driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            screenshot_dir = Path("reports/screenshots")
            screenshot_dir.mkdir(parents=True, exist_ok=True)
            file_path = screenshot_dir / f"{item.name}.png"
            driver.save_screenshot(str(file_path))

            pytest_html = item.config.pluginmanager.getplugin("html")
            if pytest_html:
                extra = getattr(report, "extras", [])
                extra.append(pytest_html.extras.image(str(file_path)))
                report.extras = extra