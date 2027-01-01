import pytest
from playwright.sync_api import sync_playwright
from config import BASE_URL


@pytest.fixture(scope="function")
def page(request):
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(ignore_https_errors=True)
    page = context.new_page()

    page.goto(BASE_URL, wait_until="domcontentloaded", timeout=60000)
# either delete the line below, or match the timeout:
    page.wait_for_load_state("domcontentloaded", timeout=60000)
    yield page

    context.close()
    browser.close()
    p.stop()