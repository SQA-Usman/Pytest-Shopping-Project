from playwright.sync_api import Page ,expect

class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.products = page.locator('.card-body')

    def add_product_to_cart(self, product_name):
        total_products = self.products.count()

        for i in range(total_products):

            product = self.products.nth(i)
            name = product.locator('b').text_content()
            if name == product_name:
                product.locator('button').nth(1).click()
                break
        


        
    
