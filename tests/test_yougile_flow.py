# project/tests/test_login.py
import pytest
import allure
import random
from utils.db_helper import get_data_from_db  # <-- 1. Подключаем помощник в самом верху файла!


#from pages.login_page import LoginPage - обращение через конфтест есть
#from pages.dashboard_page import DashboardPage - обращение через конфтест есть
#from pages.pj_page import ProjectPage


# ТЕСТ №1: Проверка ввода НЕВЕРНЫХ данных (уже написан ранее)

@allure.feature('Авторизация')
@allure.title('ТС№1. Авторизаиця с недействительными учетными данными')
def test_login_failure(login_page):
    with allure.step('Открыть страницу авторизации'):
        login_page.navigate()
    with allure.step('Ввести в форму авторизации недействительные учетные данные'):
        login_page.login('invalid_user', 'invalid_password')
    with allure.step('E.R: Отображается ошибка c текстом: "Неверный e-mail или пароль"'):
        assert login_page.get_error_message() == ' Неверный e-mail или пароль'



# ТС№2. Проверка УСПЕШНОГО входа (добавляем ниже)

@allure.feature('Авторизация')
@allure.title('ТС№2. Авторизаиця с корректными учетными данными')
@pytest.mark.parametrize('username, password', [
    ('elmiratoday@yandex.ru', 'elmiratoday@yandex.ru2026'),
])
def test_login_success(login_page, dashboard_page, username, password):

    #login_page = LoginPage(page) - в фикстуре в конфтест файле создается
    #dashboard_page = DashboardPage(page) - в фикстуре в конфтест файле создается

    with allure.step('Открыть стартовую страницу'):
        login_page.navigate()

    with allure.step(f'Нажать на кнопку "Войти" и Ввести в форму авторизации учетные данные: {username}'):
        login_page.login(username, password)
    with allure.step('E.R: Открылась страница дашборда'):
        dashboard_page.assert_dashboard_menu()


# ТС№3. Создание Нового Проекта из меню "Моя Компания" через кнопку "+" (кнопка действия)
@allure.feature('Проекты')
@allure.title('ТС№3. Создание нового проекта через кнопку "+" (кнопка действия) ')
def test_create_project(auth_dashboard_page):
    project_name = f"{random.randint(0, 1000)}-проект"

    with allure.step('На дашборде нажать кнопку создания проекта'):
        auth_dashboard_page.click_create_project()

    with allure.step('В открывшемся попапе  ввести название и сохранить'):
        auth_dashboard_page.create_project(project_name)

    with allure.step('E.R: Открывается страница проекта'):
        auth_dashboard_page.check_project_opened(f'Проект “{project_name}”')



# ТС№4. Создание Новой Задачи из проекта
@allure.feature('Задача')
@allure.title('ТС№4. Создание новой задачи из проекта')
def test_create_task(created_project):
    unique_project_name = f"{random.randint(0, 1000)}-проект"
    tsk_name = "Тестовая задача " + unique_project_name


    with allure.step('В открывшемся проекте Создать новую задачу'):
        created_project.create_task(tsk_name)

    with allure.step('E.R. Задача создана'):
        created_project.check_created_task(tsk_name)

# ТС№5. Прикрепление картинки к задаче
@allure.feature('Задача')
@allure.title('ТС№5. Прикрепление картинки к задаче')
def test_attach_img_to_a_task(created_project):
    unique_project_name = f"{random.randint(0, 1000)}-проект"
    tsk_name = "Тестовая задача c картинкой" + unique_project_name

    with allure.step('В открывшемся проекте Создать новую задачу'):
        created_project.create_task(tsk_name)
        created_project.attach_img(tsk_name)

    with allure.step('Проверить сохранение картинки-обложки у задачи'):
        created_project.check_attach_img(tsk_name)


# ТС№6. Создание Новой Задачи с данными из DB
@allure.feature('Задача')
@allure.title('ТС№6. Создание Новой Задачи с данными из DB')
def test_create_task_from_db(created_project):
    # Берем название задачи из базы данных (например, запись с id=1)
    tsk_name = get_data_from_db(record_id=1)


    with allure.step('В открывшемся проекте Создать новую задачу'):
        created_project.create_task(tsk_name)

    with allure.step('Проверить, что задача создана'):
        created_project.check_created_task(tsk_name)