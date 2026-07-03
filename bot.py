from playwright.sync_api import sync_playwright
import time

URL = "https://tuweb.com"

with sync_playwright() as p:
    browser = p.chromium.launch()

    page = browser.new_page()
    page.goto(URL)

    time.sleep(3)

    for _ in range(5):
        page.mouse.wheel(0, 800)
        time.sleep(1)

    browser.close()
