# import pytest
# import pytest_html
#
#
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     report = outcome.get_result()
#     extras = getattr(report, "extras", [])
#
#     if report.when == "call" and report.failed:
#         page = item.funcargs.get("page")
#         if page:
#             screenshot_bytes = page.screenshot()
#             # Encode screenshot as base64 to embed directly in the HTML
#             import base64
#             encoded = base64.b64encode(screenshot_bytes).decode("utf-8")
#             extras.append(pytest_html.extras.image(encoded, "Failure Screenshot"))
#
#     report.extras = extras
