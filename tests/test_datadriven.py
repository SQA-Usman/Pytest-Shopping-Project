import json
import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage

def get_user():
    with open("test_data/users.json", "r") as file:
     return json.load(file)

@pytest.mark.parametrize("user", get_user())
def test_login(page, user):
   login_page = LoginPage(page)

   login_page.open_web()

   login_page.login(
      user["email"],
      user["password"]
   )
   if user["expected"] == "success":
      expect(page.get_by_text("ADIDAS ORIGINAL")).to_be_visible()
   else:
      expect(page.get_by_text(" Incorrect email or password. ")).to_be_visible()


   


