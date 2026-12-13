import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.ui


def test_add_product_to_cart(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("sauce-labs-backpack")

    expect(inventory.cart_badge).to_have_text("1")


def test_remove_product_from_cart(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.remove_from_cart("sauce-labs-backpack")

    expect(inventory.cart_badge).to_be_hidden()


def test_sort_products_by_price_low_to_high(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    inventory.sort_by("lohi")

    prices = inventory.get_prices()
    assert prices == sorted(prices), f"Цены не отсортированы: {prices}"
