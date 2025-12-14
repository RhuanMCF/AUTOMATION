# tests.py

from playwright.sync_api import sync_playwright
from config import TEST_URL, TEST_TIMEOUT

def run_browser_test():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(TEST_URL, timeout=TEST_TIMEOUT * 1000)
            page.wait_for_timeout(1000)
            browser.close()
        return True
    except Exception as e:
        print("❌ Teste falhou:", e)
        return False
