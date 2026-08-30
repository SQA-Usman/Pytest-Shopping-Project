from playwright.sync_api import Page

class OrderHistroyPage:
    def __init__(self, page:Page):
        self.page = Page
        self.orders = page.locator('tbody tr')

    def validate_orderid(self, order_id):
        total_orders = self.orders.count()
        for i in range(total_orders):
            id = self.orders.nth(i).locator('th').text_content()
            if id == order_id:
                self.orders.nth(i).locator('td button').get_by_text('View').click()
                break

