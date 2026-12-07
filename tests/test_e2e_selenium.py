import shutil
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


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
    driver.get("http://172.25.164.253:8080/index.html")
    assert "Event" in driver.title or len(driver.find_elements(By.TAG_NAME, "h1")) > 0


def test_create_event_workflow(driver):
    driver.get("http://172.25.164.253:8080/create-event.html")
    driver.find_element(By.ID, "title").send_keys("DevOps Summit 2026")
    driver.find_element(By.ID, "location").send_keys("Constantine")
    driver.find_element(By.ID, "capacity").send_keys("150")
    driver.find_element(By.ID, "submit-btn").click()

    WebDriverWait(driver, 10).until(
        lambda d: "event-details" in d.current_url
        or len(d.find_elements(By.ID, "success-msg")) > 0
    )
    assert "event-details" in driver.current_url or driver.find_element(
        By.ID, "success-msg"
    ).is_displayed()
