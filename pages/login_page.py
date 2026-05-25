from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("#username")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-submit")
        self.error_message = page.locator("#error-flash")
        self.success_dashboard = page.locator("#dashboard-title")

    def navigate(self):
        self.page.goto("https://example.com")

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
