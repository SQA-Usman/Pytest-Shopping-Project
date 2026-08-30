from playwright.sync_api import Page

class OrderPage:
    def __init__(self, page: Page):
        self.page = page
        self.order_id = page.locator('tr .ng-star-inserted label')
        self.orders_button = page.locator('[routerlink="/dashboard/myorders"]').nth(0)

    def capture_order_id(self):
      return self.order_id.inner_text().strip('| ')

    def navigate_to_orders(self):
        self.orders_button.click()
