from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.order_page import OrderPage
from pages.order_histroy import OrderHistroyPage
from playwright.sync_api import expect


def test_register(page, user_data):

    login_page = LoginPage(page)

    login_page.open_web()
    login_page.go_to_register()

    register_page = RegisterPage(page)

    register_page.register_user(
        user_data["first_name"],
        user_data["last_name"],
        user_data["email"],
        user_data["phone"],
        user_data["occupation"],
        user_data["password"]
    )

    expect(page.get_by_text("Account Created Successfully")).to_be_visible()

def test_login(page, registered_user):
    login_page = LoginPage(page)

    login_page.open_web()
    login_page.login(
        registered_user["email"], 
        registered_user["password"]
     )
  
    expect(page.get_by_text('ADIDAS ORIGINAL')).to_be_visible()

def test_checkout(page, login):
    product_page = HomePage(page)
    product_name = 'ZARA COAT 3'

    product_page.add_product_to_cart(product_name)
    expect(page.get_by_text(' Product Added To Cart ')).to_be_visible()

    cart_page = CartPage(page)

    cart_page.navigation_to_cart()
    expect(page.get_by_text('My Cart')).to_be_visible()

    expect(page.locator('.cartSection h3')).to_have_text(product_name)

    cart_page.navigate_to_checkout()

    expect(page.get_by_text('Personal Information ')).to_be_visible()

    checkout_page = CheckoutPage(page)

    checkout_page.fill_user_info(
        "223344556677",
        "11",
        "12",
        "Test User",
        "Saudi"
    )

    checkout_page.navigate_to_place_order()
    expect (page.get_by_text(' Thankyou for the order. ')).to_be_visible()

    order_page = OrderPage(page)
    order_id = order_page.capture_order_id()
    print(order_id)

    order_page.navigate_to_orders()
    expect(page.get_by_text('Your Orders')).to_be_visible()

    order_histroy = OrderHistroyPage(page)
    order_histroy.validate_orderid(order_id)
    expect (page.get_by_text(' order summary ')).to_be_visible()
    order_detialpage_id = page.locator('.col-text.-main')
    expect (order_detialpage_id).to_contain_text(order_id)
    





