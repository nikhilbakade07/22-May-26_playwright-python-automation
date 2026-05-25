from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_invalid_password_login(page: Page):
    login_page = LoginPage(page)

    # Act
    login_page.navigate()
    login_page.login("valid_user", "wrong_password")

    # Assert
    assert "login" in page.url
