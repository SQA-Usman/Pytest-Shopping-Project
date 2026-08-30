from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

        self.email = page.locator('#userEmail')
        self.password = page.locator('#userPassword')
        self.login_button = page.locator('#login')
        self.register_link = page.get_by_text('Register here')

    def open_web(self):
        self.page.goto("https://rahulshettyacademy.com/client/#/auth/login")

    def login(self, email, password):

       self.email.fill(email)
       self.password.fill(password)
       self.login_button.click()

    def go_to_register(self):
        self.register_link.click()