from playwright.sync_api import Page


def test_fbpage(page: Page):
    page.goto("https://www.microsoft.com/")
    page.wait_for_timeout(5000)