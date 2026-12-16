import logging
# from calendar import error
from email import message

import pytest
import validity
from playwright.sync_api import Page, expect

login_test_Data=[ ("laura.taylor1234@example.com", "test123", "valid"),
                  ("invaliduser@example.com", "test321", "invalid"),
                  ("validuser@example.com", "testxyz", "invalid"),
                  ("", "", "invalid")
                  ]

@pytest.mark.parametrize ("email, password, validity",login_test_Data)
def test_login_data_driven (email, password, validity, page: Page):
    page.goto("https://demowebshop. tricentis.com/login")
    # fill teh login form
    page.Locator("#Email").fill(email) # email id
    page.Locator("#Password").fill(password) #password
    page.Locator("input[value='Log in']").click()
    #validation
    if validity=="valid":
        logout_link=page. locator ("a[href='/logout']")
        expect(logout_link).to_be_visible(timeout=5000)
    else:
        error_message=page.Locator (".validation-summary-errors")
        expect(error_message).to_be_visible (timeout=5000) # checking error message
        expect(page).to_have_url("https://demowebshop.tricentis.com/login") # checking same login page