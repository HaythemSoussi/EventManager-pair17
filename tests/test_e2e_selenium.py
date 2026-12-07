import os
import shutil
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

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

    browser_bin = _find_binary("chromium", "chromium-browser", "google-chrome")
    if browser_bin:
        options.binary_location = browser_bin

    driver_bin = _find_binary("chromedriver", "chromium-driver")
    service = Service(executable_path=driver_bin) if driver_bin else Service()

    web_driver = webdriver.Chrome(service=service, options=options)
    yield web_driver
    web_driver.quit()


def test_catalog_page_loads(driver):
    driver.get(f"{FRONTEND_URL}/index.html")
    assert "Event" in driver.title or len(
        driver.find_elements(By.TAG_NAME, "h1")
    ) > 0


def test_create_event_workflow(driver):
    driver.get(f"{FRONTEND_URL}/create-event.html")

    driver.find_element(By.ID, "title").send_keys("DevOps Summit 2026")
    driver.find_element(By.ID, "description").send_keys(
        "End-to-end testing event"
    )
    driver.execute_script("""
        const date = document.getElementById('date');
        date.value = '2026-12-20';
        date.dispatchEvent(new Event('input', { bubbles: true }));
        date.dispatchEvent(new Event('change', { bubbles: true }));
    """)
    driver.find_element(By.ID, "location").send_keys("Constantine")
    driver.find_element(By.ID, "capacity").send_keys("150")
    driver.find_element(By.ID, "submit-btn").click()

    WebDriverWait(driver, 15).until(
        lambda d: "event-details" in d.current_url
        or "Unable to contact" in d.find_element(By.ID, "feedback").text
    )

    assert "event-details" in driver.current_url