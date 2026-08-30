from playwright.sync_api import Page

class RegisterPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator('#firstName')
        self.last_name = page.locator('#lastName')
        self.email = page.locator('#userEmail')
        self.phone_number = page.locator('#userMobile')
        self.occupation = page.locator('[formcontrolname="occupation"]')
        self.gender = page.locator('[type="radio"]')
        self.password =  page.locator('#userPassword')
        self.confirm_password = page.locator('#confirmPassword')
        self.age_checkbox = page.locator('input[type="checkbox"]')
        self.register_button = page.locator('[type="submit"]')

    def register_user(
            self, 
            first_name:str,
            last_name:str, 
            email:str, 
            phone_number:str, 
            occupation:str, 
            password:str
            ):
        
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.email.fill(email)
        self.phone_number.fill(phone_number)
        self.occupation.select_option(occupation)
        self.gender.nth(0).click()
        self.password.fill(password)
        self.confirm_password.fill(password)
        self.age_checkbox.click()
        self.register_button.click()


