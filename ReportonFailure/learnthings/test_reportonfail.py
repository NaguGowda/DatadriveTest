import pytest
from patchright.sync_api import expect
from playwright.sync_api import Page

@pytest.mark.smoke
def test_naukriallurerepo(page:Page):
    page.goto("https://www.naukri.com/")
    page.wait_for_timeout(5000)


@pytest.mark.smoke
def test_googleallurerepo(page: Page):
    page.goto("https://www.google.com/")
    page.wait_for_timeout(5000)
    title = page.title()
    expect(title).to_have_title("Google")

@pytest.mark.smoke
def test_fbpage(page: Page):
    page.goto("https://www.facebook.com/")
    page.wait_for_timeout(5000)

@pytest.mark.smoke
def test_instagrampage(page: Page):
    page.goto("https://www.instagram.com/")
    tet = page.locator("//span[contains(text(),'Create new account')]")
    expect(tet).to_be_visible(True)
    page.wait_for_timeout(5000)

