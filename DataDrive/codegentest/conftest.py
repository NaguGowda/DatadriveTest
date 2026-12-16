import base64
import os
from datetime import datetime
import pytest
import pytest_html


# 1. Automatically configure HTML report generation (no CLI flags needed)
def pytest_configure(config):
    # Create a 'reports' folder if it doesn't exist
    reports_dir = "reports"
    os.makedirs(reports_dir, exist_ok=True)

    # Set default report path if --html wasn't manually passed in the terminal
    if not config.option.htmlpath:
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        config.option.htmlpath = os.path.join(reports_dir, f"report_{timestamp}.html")
        config.option.self_contained_html = True


# 2. Customize the HTML report title
def pytest_html_report_title(report):
    report.title = "Playwright Test Execution Report"


# 3. Capture screenshot and page URL automatically when a test fails
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])

    # Only capture on test failure during execution ('call') or setup
    if report.when in ("call", "setup") and report.failed:
        # Retrieve the Playwright 'page' fixture if the test uses it
        page = item.funcargs.get("page")

        if page:
            try:
                # Attach the failing URL
                extras.append(pytest_html.extras.url(page.url, name="Failing URL"))

                # Capture full-page screenshot and encode to base64
                screenshot_bytes = page.screenshot(full_page=True)
                encoded_image = base64.b64encode(screenshot_bytes).decode("utf-8")
                extras.append(pytest_html.extras.image(encoded_image, name="Failure Screenshot"))
            except Exception as e:
                extras.append(pytest_html.extras.text(f"Failed to capture screenshot: {e}"))

    report.extras = extras
