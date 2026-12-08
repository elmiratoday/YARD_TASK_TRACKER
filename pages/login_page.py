# ЮДЖайл проект!!!!!!!!!!!!

from playwright.sync_api import Page, expect
import allure


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email = page.locator("input[type='email']")
        self.password_input = page.locator("input[type='password']")
        self.login_button = page.locator("div[role='button']")
        self.error_message = page.locator('.login-error')
        self.sign_in_button = page.locator(".sign-in-button")

    def navigate(self):
        """Открывает страницу логина.""" 
        self.page.goto('https://ru.yougile.com/', wait_until='domcontentloaded', timeout=60000)

    def login(self, username: str, password: str):
        """Выполняет вход с заданными учетными данными."""
        self.sign_in_button.click()
        self.email.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_error_message(self):
        """Возвращает текст сообщения об ошибке."""
        return self.error_message.inner_text()
