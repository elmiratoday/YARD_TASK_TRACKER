from playwright.sync_api import Page, expect

class ProjectPage:
    def __init__(self, page: Page):
        self.page = page
        self.pj_find = page.get_by_test_id("panel-company-projects").get_by_test_id("project-title")
        self.tsk_create_btn = page.get_by_test_id('board-column').get_by_test_id('link-button-new')
        self.tsk_input_name =  page.get_by_test_id('board-task-input-name')
        self.tsk_title =  page.get_by_test_id('board-task-title')
        self.tsk_card = page.get_by_test_id('board-task-card')
        self.tsk_menu_btn = page.get_by_test_id("board-task-menu")
        self.attch_btn = page.get_by_test_id("menu-item-upload-cover")


    def open_pj(self, pj_name):
        self.pj_find.filter(has_text=pj_name).click()
        # проверить что открывается проект

    def create_task(self, tsk_input_name):
        self.tsk_create_btn.click()
        self.tsk_input_name.fill(tsk_input_name)
        self.page.keyboard.press("Enter")

    def check_created_task(self, expected_tsk_name):
        expect(self.tsk_title).to_contain_text(expected_tsk_name)

    def attach_img(self, tsk_title):
        file_path = "test_data/logo.png"

        card = self.tsk_card.filter(has= self.tsk_title.get_by_text(tsk_title, exact=True))

        card.locator(self.tsk_menu_btn).click()


 # # # # # #ЗАГРУЗКА ФАЙЛА!!!!!!!!! # # # # # # # #
        # Включаем ловушку для перехвата системного окна выбора файла ПЕРЕД кликом
        with self.page.expect_file_chooser() as fc_info:
            # Кликаем по пункту "Загрузить обложку" в выпадающем меню (отступ 4 пробела обязателен!)
            self.attch_btn.click()

        # Достаём пойманное системное окно выбора файла из объекта fc_info
        file_chooser = fc_info.value

        # Передаём в окно путь к картинке (аналог выбора файла и нажатия кнопки "Открыть")
        file_chooser.set_files(file_path)

        # Ждём, пока внутри карточки появится загруженная картинка (тег img)
    
    def check_attach_img(self, tsk_title):
        # Ждём, пока внутри карточки появится загруженная картинка (тег img)
        card = self.tsk_card.filter(has= self.tsk_title.get_by_text(tsk_title, exact=True))
        expect(card.locator("img")).to_be_visible(timeout=10000)
    

