import pytest
import allure

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()

    # Check if the test failed during the actual test execution ('call' phase)
    if rep.when == "call" and rep.failed:
        # Retrieve the 'page' fixture if the test used it
        page = item.funcargs.get("page")
        if page:
            screenshot_bytes = page.screenshot(full_page=True)
            allure.attach(
                screenshot_bytes,
                name=f"failure_screenshot_{item.name}",
                attachment_type=allure.attachment_type.PNG
            )
