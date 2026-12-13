from playwright.sync_api import Page


class InventoryPage:
    """Каталог товаров (страница после входа)."""

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.items = page.locator(".inventory_item")
        self.prices = page.locator(".inventory_item_price")
        self.sort_select = page.locator("[data-test='product-sort-container']")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def add_to_cart(self, product_id: str):
        # product_id, например: "sauce-labs-backpack"
        self.page.locator(f"#add-to-cart-{product_id}").click()

    def remove_from_cart(self, product_id: str):
        self.page.locator(f"#remove-{product_id}").click()

    def sort_by(self, option: str):
        # варианты: "az", "za", "lohi", "hilo"
        self.sort_select.select_option(option)

    def get_prices(self) -> list[float]:
        return [float(text.replace("$", "")) for text in self.prices.all_inner_texts()]

    def open_cart(self):
        self.cart_link.click()
