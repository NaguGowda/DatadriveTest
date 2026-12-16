# playwright codegen https: // opensource - demo.orangehrmlive.com / web / index.php / auth / login
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect
import csv
# method 1
# @pytest.mark.parametrize("username, password",
#                          [("Admin","admin123"),
#                           ("user1","password")])

# method 2
import csv
import pytest
from playwright.sync_api import Page, expect


# def get_csv() -> list:
#     base_dir = Path(__file__).resolve().parent.parent
#     csv_path = base_dir / "testdata" / "data.csv"
#
#     with open(csv_path, "r", encoding="utf-8") as csvfile:
#         # skipinitialspace=True trims the space after commas (e.g., " admin123" -> "admin123")
#         reader = csv.reader(csvfile, skipinitialspace=True)
#         # Filter out completely empty lines and unpack (username, password)
#         return [(row[0], row[1]) for row in reader if len(row) >= 2]


# methd 3
import json
def get_json() -> list:
    base_dir = Path(__file__).resolve().parent.parent
    json_path = base_dir / "testdata" / "data.json"

    with open(json_path, "r", encoding="utf-8") as file:
        data = json.load(file)
        return [(item["username"], item["password"]) for item in data]

@pytest.mark.parametrize("username, password",get_json())
def test_example(page: Page, username: str, password: str):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()
    page.wait_for_timeout(5000)

