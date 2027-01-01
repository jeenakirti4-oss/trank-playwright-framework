

import pytest
from pages.verticals import vertical
@pytest.mark.smoke
def test_trading(page):
    page.goto("https://www.tranktechnologies.com/")
    trading_obj = vertical(page)
    trading_obj.trading_options_clicking()
@pytest.mark.smoke
def test_retail(page):
    
    page.goto("https://www.tranktechnologies.com/")
    retail_obj = vertical(page)
    retail_obj.Retail_option_select()
@pytest.mark.smoke
def test_health(page):
    
    page.goto("https://www.tranktechnologies.com/")
    health_obj = vertical(page)
    health_obj.Health_option_select()
@pytest.mark.smoke
def test_fintech(page):
    
    page.goto("https://www.tranktechnologies.com/")
    fintech_obj = vertical(page)
    fintech_obj.Fintech_option_select()
@pytest.mark.smoke
def test_custom(page):
    
    page.goto("https://www.tranktechnologies.com/")
    custom_obj = vertical(page)
    custom_obj.Custom_option_select()
