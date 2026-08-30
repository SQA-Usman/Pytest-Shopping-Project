from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_button = page.locator('button[routerlink="/dashboard/cart"]')
        self.checkout_button = page.get_by_text('Checkout')

    def navigation_to_cart(self):
        self.cart_button.click()

    def navigate_to_checkout(self):
        self.checkout_button.click()
