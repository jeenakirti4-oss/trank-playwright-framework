

import pytest
from pages.blog import blog


@pytest.mark.smoke
def test_blog(page):
    page.goto("https://www.tranktechnologies.com/")
    blog_obj = blog(page)
    blog_obj.open_blog()
    blog_obj.blog_select_option()

