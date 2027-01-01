

import pytest
from pages.technologies import technologies

@pytest.mark.smoke
def test_commerce(page):
    page.goto("https://www.tranktechnologies.com/")
    commerce_obj = technologies(page)
    commerce_obj.commerce_options_select()

@pytest.mark.smoke
def test_mobile(page):
     page.goto("https://www.tranktechnologies.com/")
     mobile_obj = technologies(page)
     mobile_obj.mobile_options_select()

@pytest.mark.smoke
def test_ai(page):
     page.goto("https://www.tranktechnologies.com/")
     ai_obj = technologies(page)
     ai_obj.open_ai_and_go_back()
     




