
import os
import shutil
import pytest

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


FRONTEND_URL = os.getenv("FRONTEND_URL", "http://127.0.0.1:8081")


def _find_binary(*names):
    for name in names:
        found = shutil.which(name)
        if found:
            return found
    return None


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    browser_bin = _find_binary(
        "chromium", "chromium-browser", "google-chrome"
    )

    if browser_bin:
        options.binary_location = browser_bin

    driver_bin = _find_binary("chromedriver", "chromium-driver")
    service = Service(executable_path=driver_bin) if driver_bin else Service()

    web_driver = webdriver.Chrome(service=service, options=options)
    web_driver.set_page_load_timeout(30)

    yield web_driver

    web_driver.quit()


def wait_for_element(driver, element_id):
    return WebDriverWait(
        driver,
        20,
        ignored_exceptions=(StaleElementReferenceException,)
    ).until(
        EC.visibility_of_element_located((By.ID, element_id))
    )


def fill_field(driver, element_id, value):
    def fill(d):
        element = d.find_element(By.ID, element_id)
        element.clear()
        element.send_keys(value)
        return True

    WebDriverWait(
        driver,
        20,
        ignored_exceptions=(StaleElementReferenceException,)
    ).until(fill)


def test_catalog_page_loads(driver):
    driver.get(f"{FRONTEND_URL}/index.html")

    WebDriverWait(driver, 20).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )

    assert "Event" in driver.title or len(
        driver.find_elements(By.TAG_NAME, "h1")
    ) > 0


def test_create_event_workflow(driver):
    driver.get(f"{FRONTEND_URL}/create-event.html")

    wait = WebDriverWait(
        driver,
        20,
        ignored_exceptions=(StaleElementReferenceException,)
    )

    # Wait for the form to be available
    wait_for_element(driver, "title")

    # Fill the form
    fill_field(driver, "title", "DevOps Summit 2026")
    fill_field(driver, "description", "End-to-end testing event")

    # Set the date and dispatch events
    wait.until(
        lambda d: d.execute_script("""
            const date = document.getElementById('date');
            if (!date) return false;

            date.value = '2026-12-20';
            date.dispatchEvent(new Event('input', { bubbles: true }));
            date.dispatchEvent(new Event('change', { bubbles: true }));

            return date.value === '2026-12-20';
        """)
    )

    fill_field(driver, "location", "Constantine")
    fill_field(driver, "capacity", "150")

    # Click submit using a fresh element reference
    wait.until(
        EC.element_to_be_clickable((By.ID, "submit-btn"))
    ).click()

    # Wait for navigation without accessing an element that may disappear
    wait.until(EC.url_contains("event-details"))

    assert "event-details" in driver.current_url
