

import pytest
from pages.portfolio import portfoliopage

def test_portfolio(page):
    page.goto("https://www.tranktechnologies.com/", wait_until="domcontentloaded", timeout=60000)
    portfolio_obj = portfoliopage(page)
    portfolio_obj.portfolio_open()
    