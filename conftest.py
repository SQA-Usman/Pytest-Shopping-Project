import pytest
import random
from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from playwright.sync_api import expect
import json
from pathlib import Path

@pytest.fixture
def user_data():

    return {
        "first_name": "Test",
        "last_name": "User",
        "email": f"usertest{random.randint(0, 99999)}@gmail.com",
        "phone": str(random.randint(1000000000, 9999999999)),
        "occupation": "Engineer",
        "password": f"Password@{random.randint(0, 999)}"
    }


@pytest.fixture
def registered_user(page, user_data):

    login_page = LoginPage(page)

    login_page.open_web()
    login_page.go_to_register()

    register_page = RegisterPage(page)

    register_page.register_user(
        user_data["first_name"],
        user_data["last_name"],
        user_data["email"],
        user_data["phone"],
        user_data["occupation"],
        user_data["password"]
    )

    expect(
        page.get_by_text("Account Created Successfully")
    ).to_be_visible()

    save_user(user_data)

    return user_data


@pytest.fixture
def login(page, registered_user):
    login_page = LoginPage(page)

    login_page.open_web()
    login_page.login(
            registered_user["email"], 
            registered_user["password"]
         )
    expect(page.get_by_text('ADIDAS ORIGINAL')).to_be_visible()

def save_user(user_data):
        file_path = Path('test_data/users.json')
        if file_path.exists():
            with open(file_path, "r") as file:
                users = json.load(file)
        else:
            users = []

        users.append({
            "email" : user_data["email"],
            "password": user_data["password"]
        })

        with open(file_path, 'w') as file:
            json.dump(users, file, indent=4)


