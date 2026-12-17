# # import pytest
# # import pytest_html
# #
# #
# # @pytest.hookimpl(hookwrapper=True)
# # def pytest_runtest_makereport(item, call):
# #     outcome = yield
# #     report = outcome.get_result()
# #     extras = getattr(report, "extras", [])
# #
# #     if report.when == "call" and report.failed:
# #         page = item.funcargs.get("page")
# #         if page:
# #             screenshot_bytes = page.screenshot()
# #             # Encode screenshot as base64 to embed directly in the HTML
# #             import base64
# #             encoded = base64.b64encode(screenshot_bytes).decode("utf-8")
# #             extras.append(pytest_html.extras.image(encoded, "Failure Screenshot"))
# #
# #     report.extras = extras
#
# import pytest
# import allure
#
# @pytest.hookimpl(tryfirst=True, hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     # Execute all other hooks to obtain the report object
#     outcome = yield
#     rep = outcome.get_result()
#
#     # Check if the test failed during the execution ('call') phase
#     if rep.when == "call" and rep.failed:
#         # Retrieve the 'driver' fixture from the test item if it was used
#         driver = item.funcargs.get("driver")
#         if driver is not None:
#             try:
#                 allure.attach(
#                     driver.get_screenshot_as_png(),
#                     name=f"failure_{item.name}",
#                     attachment_type=allure.attachment_type.PNG
#                 )
#             except Exception as e:
#                 print(f"Failed to take screenshot: {e}")
