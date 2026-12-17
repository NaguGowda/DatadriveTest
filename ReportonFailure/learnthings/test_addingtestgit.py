from playwright.sync_api import Page, expect


def test_fbpage(page: Page):
    page.goto("https://www.microsoft.com/")
    page.wait_for_timeout(5000)
    title = page.title()
    print(title)
    expect(page.title).to_have_title("Microsoft – AI, Cloud, Productivity, Computing, Gaming & Apps")
    page.wait_for_timeout(5000)