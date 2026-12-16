import re

import pytest
from patchright.sync_api import expect
from playwright.sync_api import Page

L_items = ["laptop", "Smartphone", "monitor", "phone"]
for item in L_items:
    print(item)
@pytest.mark.parametrize("items", L_items)
def test_check_items(items,page:Page):
    # page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.goto("https://demowebshop.tricentis.com/")

    page.locator("#small-searchterms").fill(items)
    page.locator(".button-1.search-box-button").click()
    page.wait_for_timeout(2000)

    #assesrtion
    checksss = page.locator("h2 a").first.inner_text()

    # 1. Extract the string from the Locator first
    # h2_text = page.locator("h2").first.inner_text()

    # 2. Assert using standard Python (case-insensitive)
    assert "laptop" in items.lower(), f"Expected 'laptop' in '{items}'"



