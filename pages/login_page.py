from pages.base_page import BasePage
from locators.login_page_locators import EMAIL_INPUT, PASSWORD_INPUT, LOGIN_BUTTON

class LoginPage(BasePage):
    def fill_email(self, email):
        self.find(EMAIL_INPUT).send_keys(email)

    def fill_password(self, password):
        self.find(PASSWORD_INPUT).send_keys(password)

    def submit_login(self):
        self.click(LOGIN_BUTTON)

    def login(self, email, password):
        self.fill_email(email)
        self.fill_password(password)
        self.submit_login()