from .base_page import BasePage

class AccountServicesPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.logout_link = "a[href='logout.htm']"
        self.welcome_message = "h1.title"

    def is_logged_in(self):
        return self.is_visible(self.logout_link)
