

import pytest
from pages.countries import countrypage

def test_countrypage(page):
    page.goto("https://www.tranktechnologies.com/", wait_until="domcontentloaded", timeout=60000)
    country_obj = countrypage(page)
    country_obj.countries_click()
    country_obj.select_country("india")  # or "usa", "uae"