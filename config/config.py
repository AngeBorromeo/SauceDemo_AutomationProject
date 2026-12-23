import os

BASE_URL = os.getenv("SAUCE_URL", "https://www.saucedemo.com/")
INVENTORY_URL = BASE_URL + "inventory.html"
CART_URL = BASE_URL + "cart.html"

USERNAME = "standard_user"
PASSWORD = "secret_sauce"

BROWSER = "chrome"
HEADLESS = False

EXPLICIT_WAIT = 10
SLOW_WAIT = 30
MAX_LOGIN_SECONDS = 3

TAX_RATE = "0.08"

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
BOLT_SHIRT = "Sauce Labs Bolt T-Shirt"
FLEECE_JACKET = "Sauce Labs Fleece Jacket"
ONESIE = "Sauce Labs Onesie"
RED_SHIRT = "Test.allTheThings() T-Shirt (Red)"

PRODUCTS = {
    BACKPACK: "29.99",
    BIKE_LIGHT: "9.99",
    BOLT_SHIRT: "15.99",
    FLEECE_JACKET: "49.99",
    ONESIE: "7.99",
    RED_SHIRT: "15.99",
}

CUSTOMER = {"first_name": "Angelica", "last_name": "Borromeo", "postal_code": "6000"}

MSG_INVALID_LOGIN = "Username and password do not match any user in this service"
MSG_USERNAME_REQUIRED = "Username is required"
MSG_PASSWORD_REQUIRED = "Password is required"
MSG_LOCKED_OUT = "Sorry, this user has been locked out."
MSG_NOT_LOGGED_IN = "You can only access"
MSG_FIRST_NAME_REQUIRED = "First Name is required"
MSG_LAST_NAME_REQUIRED = "Last Name is required"
MSG_POSTAL_REQUIRED = "Postal Code is required"
MSG_ORDER_COMPLETE = "Thank you for your order!"
