class BasePage:
    def __init__(self, page):
        self.page = page
        self.url = "https://parabank.parasoft.com"

    def navigate(self, path=""):
        self.page.goto(f"{self.url}/{path}")

    def is_visible(self, selector):
        return self.page.is_visible(selector)

    def click(self, selector):
        self.page.click(selector)

    def fill(self, selector, value):
        self.page.fill(selector, value)
