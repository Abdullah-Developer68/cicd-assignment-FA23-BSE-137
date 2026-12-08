"""Selenium tests for the CI/CD Assignment 3 web page.

The page URL comes from BASE_URL, for example http://staging-site
when the tests run in the Docker test agent on the cicd-net network.
"""
import os
import pathlib

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8080")
REPORTS_DIR = pathlib.Path(os.environ.get("REPORTS_DIR", "reports"))
SCREENSHOT_DIR = REPORTS_DIR / "screenshots"

STUDENT_NAME = "Abdullah"
ROLL_NUMBER = "FA23-BSE-137"


@pytest.fixture
def driver():
    options = Options()
    for arg in ("--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
                "--window-size=1280,900"):
        options.add_argument(arg)
    options.binary_location = os.environ.get("CHROME_BIN", "/usr/bin/chromium")
    service = Service(os.environ.get("CHROMEDRIVER", "/usr/bin/chromedriver"))
    browser = webdriver.Chrome(service=service, options=options)
    browser.get(BASE_URL)
    yield browser
    browser.quit()


def test_page_title(driver):
    assert driver.title == f"{STUDENT_NAME} | {ROLL_NUMBER} | CI/CD Assignment 3"


def test_heading(driver):
    heading = driver.find_element(By.ID, "page-heading")
    assert heading.text == "Jenkins CI/CD Pipeline Demo"


def test_name_and_roll_number_are_shown(driver):
    assert driver.find_element(By.ID, "student-name").text == STUDENT_NAME
    assert driver.find_element(By.ID, "roll-number").text == ROLL_NUMBER


def test_button_click_shows_message(driver):
    message = driver.find_element(By.ID, "greet-msg")
    assert not message.is_displayed()

    driver.find_element(By.ID, "greet-btn").click()

    WebDriverWait(driver, 5).until(EC.visibility_of(message))
    assert "deployed by the Jenkins pipeline" in message.text


def test_text_box_submit_displays_input(driver):
    text = "Hello from Selenium"
    driver.find_element(By.ID, "user-input").send_keys(text)
    driver.find_element(By.ID, "submit-btn").click()

    output = driver.find_element(By.ID, "output")
    WebDriverWait(driver, 5).until(EC.visibility_of(output))
    assert output.text == f"You entered: {text}"

    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    screenshot = SCREENSHOT_DIR / "text_box_submitted.png"
    driver.save_screenshot(str(screenshot))
    assert screenshot.exists()
