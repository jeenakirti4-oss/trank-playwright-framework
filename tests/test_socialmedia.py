

import pytest
from pages.social import socialpage

def test_social(page):
    sp_obj = socialpage(page)
    sp_obj.social_open()
    sp_obj.socialmedia_pages()