# project/pages/dashboard_page.py
from playwright.sync_api import Page, expect

class DashboardPage:
    def __init__(self, page: Page):
        self.page = page
        self.menu = page.get_by_test_id('toggle-menu-button')
        self.create_btn = page.get_by_test_id("add-project-button")
        self.create_pj_btn = page.get_by_test_id("menu-item-add-default-project")
        self.pj_name_field = page.get_by_placeholder("Введите название проекта…") 
        self.submit_pj_creation = page.get_by_text("Добавить проект с задачами")
        self.opened_pj_name = page.get_by_test_id("project-name-upper-panel")



    def open(self):
        self.page.goto("https://ru.yougile.com/team/")

    def assert_dashboard_menu(self):
        expect(self.menu).to_be_visible()

    def click_create_project(self):
        self.create_btn.click()
        self.create_pj_btn.click()
        
    def create_project(self,pj_name):
        self.pj_name_field.fill(pj_name)
        self.submit_pj_creation.click()

    def check_project_opened(self, pj_name):
        self.page.wait_for_load_state()
        expect(self.opened_pj_name).to_contain_text(pj_name)


