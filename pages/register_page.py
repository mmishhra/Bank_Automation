from .base_page import BasePage

class RegisterPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.first_name_input = "input[id='customer.firstName']"
        self.last_name_input = "input[id='customer.lastName']"
        self.address_input = "input[id='customer.address.street']"
        self.city_input = "input[id='customer.address.city']"
        self.state_input = "input[id='customer.address.state']"
        self.zip_code_input = "input[id='customer.address.zipCode']"
        self.ssn_input = "input[id='customer.ssn']"
        self.username_input = "input[id='customer.username']"
        self.password_input = "input[id='customer.password']"
        self.confirm_input = "input[id='repeatedPassword']"
        self.register_button = "input[value='Register']"

    def navigate(self):
        super().navigate("register.htm")

    def register(self, first_name, last_name, username, password):
        self.fill(self.first_name_input, first_name)
        self.fill(self.last_name_input, last_name)
        self.fill(self.address_input, "123 Test St")
        self.fill(self.city_input, "Test City")
        self.fill(self.state_input, "Test State")
        self.fill(self.zip_code_input, "12345")
        self.fill(self.ssn_input, "123-456-7890")
        self.fill(self.username_input, username)
        self.fill(self.password_input, password)
        self.fill(self.confirm_input, password)
        self.click(self.register_button)
