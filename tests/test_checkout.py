from playwright.sync_api import Page
from playwright.sync_api import expect
import random

def test_register(page: Page):
    page.goto('https://rahulshettyacademy.com/client/#/auth/login')
    page.get_by_text('Register here').click()
    expect(page.get_by_role("button", name="Register")).to_be_visible()
    page.locator('#firstName').fill('Test')
    page.locator('#lastName').fill('User')
    email = f"usertest{random.randint(0, 99999)}@gmail.com"
    page.locator('#userEmail').fill(email)
    phone_number = random.randint(1000000000, 9999999999)
    page.locator('#userMobile').fill(str(phone_number))
    page.locator('[formcontrolname="occupation"]').select_option('Engineer')
    page.locator('[type="radio"]').nth(0).click()
    password = 'Testuser321@'
    page.locator('#userPassword').fill(password)
    page.locator('#confirmPassword').fill(password)
    page.locator('input[type="checkbox"]').check()
    page.locator('[type="submit"]').click()
    expect(page.get_by_text('Account Created Successfully')).to_be_visible()

def test_login(page: Page):
    page.goto('https://rahulshettyacademy.com/client/#/auth/login')
    page.locator('#userEmail').fill('johndoe112@gmail.com')
    page.locator('#userPassword').fill('Johndoe@123')
    page.locator('#login').click()
    expect(page.get_by_text('ADIDAS ORIGINAL')).to_be_visible()
    product_name = 'iphone 13 pro'
    products = page.locator('.card-body')
    total_products = products.count()
    for i in range(total_products):
       product = products.nth(i)
       name = product.locator("b").text_content()
       if name == product_name:
           product.locator('button').nth(1).click()
           break
    expect(page.get_by_text('Product Added To Cart')).to_be_visible()

    # Naviagte to cart
    page.locator('button[routerlink="/dashboard/cart"]').click()
    # validate navigation to card page
    expect(page.get_by_text('My Cart')).to_be_visible()
    # Validate the product name
    expect(page.locator('.cartSection h3')).to_have_text(product_name)

    # Naviagte to checkout
    page.get_by_text('Checkout').click()

    # Valddate the checkout navigation
    expect(page.get_by_text('Personal Information ')).to_be_visible()

    credit_card_number = page.locator('.field').filter(has_text ='Credit Card Number ').locator('input')
    credit_card_number.clear()
    credit_card_number.fill('22231 9931 9292 2293')

    expiry_field = page.locator('.field').filter(has_text ='Expiry Date ').locator('select')

    expiry_month = expiry_field.nth(0)
    expiry_date = expiry_field.nth(1)
    expiry_month.select_option('12')
    expiry_date.select_option('10')

    cvv = page.locator('.field').filter(has_text ='CVV Code ').locator('input')
    cvv.fill('567')

    name_on_card = page.locator('.field').filter(has_text ='Name on Card ').locator('input')
    name_on_card.fill('Test User')

    expect(page.locator('.details__user label')).to_have_text('johndoe112@gmail.com')

    country = page.get_by_placeholder('Select Country')
    country.press_sequentially('Saudi')
    page.get_by_text(' Saudi Arabia', exact=True).click()
    expect(country).to_have_value('Saudi Arabia')

    # Click on place order button
    page.get_by_text('Place Order ').click()
    # Validate order successfull
    expect (page.get_by_text(' Thankyou for the order. ')).to_be_visible()

    order_id = page.locator('tr .ng-star-inserted label').inner_text().strip('| ')
    print(order_id)

    # Naviagte to orders
    page.locator('[routerlink="/dashboard/myorders"]').nth(0).click()

    # Validate navigation to orders page
    expect(page.get_by_text('Your Orders')).to_be_visible()

    orders = page.locator('tbody tr')
    total_orders = orders.count()
    for i in range(total_orders):
        id = orders.nth(i).locator('th').text_content()
        print(id)
        if id == order_id:
            orders.nth(i).locator('td button').get_by_text('View').click()
            break
    expect (page.get_by_text(' order summary ')).to_be_visible()
    order_detialpage_id = page.locator('.col-text.-main')
    expect (order_detialpage_id).to_contain_text(order_id)




