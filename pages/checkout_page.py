from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page:Page):
        self.page = page
        self.credit_card_number = page.locator('.field').filter(has_text ='Credit Card Number ').locator('input')
        self.expiry_field = page.locator('.field').filter(has_text ='Expiry Date ').locator('select')
        self.expiry_month = self.expiry_field.nth(0)
        self.expiry_date = self.expiry_field.nth(1)
        self.name_on_card = page.locator('.field').filter(has_text ='Name on Card ').locator('input')
        self.select_country = page.get_by_placeholder('Select Country')
        self.country_name = page.get_by_text(' Saudi Arabia', exact=True)
        self.place_order_button =  page.get_by_text('Place Order ')

    def fill_user_info(self, number, expiry_month, expiry_date, name, country):
        self.credit_card_number.clear()
        self.credit_card_number.fill(number)
        self.expiry_month.select_option(expiry_month)
        self.expiry_date.select_option(expiry_date)
        self.name_on_card.fill(name)
        self.select_country.press_sequentially(country)
        self.country_name.click()

    def navigate_to_place_order(self):
        self.place_order_button.click()


        