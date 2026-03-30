import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from pages.login_page import LoginPage
from pages.account_services_page import AccountServicesPage
from pages.register_page import RegisterPage

# Scenarios
scenarios('../features/login.feature')

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@pytest.fixture
def account_services_page(page):
    return AccountServicesPage(page)

@pytest.fixture
def register_page(page):
    return RegisterPage(page)

# Steps
@given('the user is on the login page')
def open_login_page(page, login_page, register_page):
    # Register a unique user first to ensure login works
    import random
    import string
    username = "testuser_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    password = "password123"
    
    register_page.navigate()
    register_page.register("Test", "User", username, password)
    
    # Store credentials in the fixture or global for next steps
    pytest.test_username = username
    pytest.test_password = password
    
    # Go back to login page
    login_page.navigate()

@when('the user enters valid username and password')
def enter_credentials(login_page):
    login_page.fill(login_page.username_input, pytest.test_username)
    login_page.fill(login_page.password_input, pytest.test_password)

@when('the user clicks the login button')
def click_login(login_page):
    login_page.click(login_page.login_button)

@then('the user should be redirected to the accounts overview page')
def verify_redirect(page):
    # Check if URL contains overview or if the page shows the overview title
    assert "overview.htm" in page.url or "Account Services" in page.content()

@then('the logout link should be visible')
def verify_logout_link(account_services_page):
    assert account_services_page.is_logged_in()
