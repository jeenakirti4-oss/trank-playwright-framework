

import pytest
from pages.contact import contactpage

def test_contact_form(page):
    page.goto("https://www.tranktechnologies.com/", wait_until="domcontentloaded", timeout=60000)
    contact_obj = contactpage(page)
    contact_obj.open()
    contact_obj.submit_inquiry(
        name="kirtee",
        email="jeenakirti4@gmail.com",
        company="google",
        service="Graphic Design",
        phone="9548530387",
        message="hi kirtee this side",
    )
