import pytest
from playwright.sync_api import expect

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.ui


def test_full_checkout(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.open_cart()

    checkout = CheckoutPage(logged_in_page)
    expect(checkout.cart_items).to_have_count(1)
    checkout.checkout_button.click()
    checkout.fill_info("Aitibek", "Test", "720000")
    checkout.finish_button.click()

    expect(checkout.complete_header).to_have_text("Thank you for your order!")


def test_checkout_without_first_name_shows_error(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.open_cart()

    checkout = CheckoutPage(logged_in_page)
    checkout.checkout_button.click()
    checkout.fill_info("", "Test", "720000")

    expect(checkout.error_message).to_have_text("Error: First Name is required")
