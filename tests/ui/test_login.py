import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


def test_login_with_valid_user(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(page)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(inventory.title).to_have_text("Products")
    expect(inventory.items).to_have_count(6)


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
        ("standard_user", "wrong_password", "Username and password do not match any user in this service"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
    ids=["locked_user", "wrong_password", "empty_username", "empty_password"],
)
def test_login_negative(page: Page, username, password, expected_error):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, password)

    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text(expected_error)
    expect(page).to_have_url("https://www.saucedemo.com/")
