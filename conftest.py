# --- БЛОК 1: ИМПОРТЫ ---
import os                                          # Встроенный модуль Python для работы с системой и переменными окружения
import pytest                                      # Фреймворк тестирования, нужен для создания фикстур (@pytest.fixture)
from dotenv import load_dotenv                     # Функция из библиотеки python-dotenv для чтения скрытого файла .env
from pages.login_page import LoginPage             # Импортируем ваш класс страницы входа
from pages.dashboard_page import DashboardPage     # Импортируем ваш класс страницы дашборда
import random
from pages.pj_page import ProjectPage
from playwright.sync_api import expect

# Находит файл .env в корне проекта и загружает из него логин/пароль в память программы
load_dotenv()

expect.set_options(timeout=20000)


# --- БЛОК 2: ФИКСТУРА ДЛЯ ЧТЕНИЯ ПАРОЛЕЙ ---
# scope="session" означает: прочитать пароли 1 раз за весь запуск тестов, а не перед каждым тестом
@pytest.fixture(scope="session")
def credentials():
    # Возвращает словарь с настоящими данными, вытащенными из файла .env по их именам
    return {
        "email": os.getenv("YOUGILE_EMAIL"),
        "password": os.getenv("YOUGILE_PASSWORD")
    }


# --- БЛОК 3: ОБЫЧНЫЕ (НЕАВТОРИЗОВАННЫЕ) СТРАНИЦЫ ---
# Нужны только для теста самого логина (test_login_success), где пользователь еще не вошел в аккаунт
@pytest.fixture
def login_page(page):                              # page — стандартная чистая вкладка браузера от Playwright
    return LoginPage(page)                         # Оборачивает вкладку в ваш класс LoginPage и отдает в тест

@pytest.fixture
def dashboard_page(page):                          # Та же неавторизованная вкладка
    return DashboardPage(page)                     # Оборачивает вкладку в ваш класс DashboardPage


# --- БЛОК 4: ОДНОКРАТНЫЙ ВХОД И СОХРАНЕНИЕ СЕССИИ В ФАЙЛ ---
# Выполняется 1 раз за весь запуск pytest (scope="session") перед первым авторизованным тестом
@pytest.fixture(scope="session")
def auth_state_file(browser, credentials):         # Берет сам браузер и словарь с паролями из Блока 2
    context = browser.new_context()                # Создает чистый изолированный профиль браузера (как режим Инкогнито)
    page = context.new_page()                      # Открывает в нем новую вкладку

    login_page = LoginPage(page)                   # Создает объект страницы входа
    login_page.navigate()                          # Переходит на сайт YouGile
    login_page.login(                              # Выполняет вход, подставляя email и пароль из .env
        credentials["email"], 
        credentials["password"]
    )

    dashboard = DashboardPage(page)                # Создает объект дашборда для этой вкладки
    dashboard.assert_dashboard_menu()              # Ждет появления меню, чтобы убедиться, что вход точно завершился

    state_path = "auth_state.json"                 # Задает имя файла, куда сохранятся куки и токены входа
    context.storage_state(path=state_path)         # Сохраняет «слепок» авторизации из браузера в файл auth_state.json
    context.close()                                # Закрывает этот временный браузер — больше он не нужен
    return state_path                              # Возвращает путь к файлу "auth_state.json" для следующих фикстур


# --- БЛОК 5: АВТОРИЗОВАННЫЕ СТРАНИЦЫ ДЛЯ ВСЕХ ОСТАЛЬНЫХ ТЕСТОВ ---
# Выполняется перед КАЖДЫМ тестом заново (по умолчанию scope="function"), чтобы тесты не мешали друг другу
@pytest.fixture
def auth_page(browser, auth_state_file):           # Берет браузер и готовый файл auth_state.json из Блока 4
    # Создает чистый профиль браузера, но сразу загружает в него сохраненный вход из файла
    context = browser.new_context(storage_state=auth_state_file)
    page = context.new_page()                      # Открывает вкладку (в ней пользователь уже залогинен!)
    yield page                                     # Передает эту вкладку в другие фикстуры/тест и ставит себя на паузу
    context.close()                                # После окончания теста закрывает вкладку и чистит память

@pytest.fixture
def auth_dashboard_page(auth_page):                # Берет ту самую авторизованную вкладку из фикстуры выше
    dashboard = DashboardPage(auth_page)           # Создает ваш объект DashboardPage внутри этой вкладки
    dashboard.open()                               # Сразу переходит по ссылке дашборда (пользователь уже внутри аккаунта)
    return dashboard                               # Отдает готовый дашборд в тест

@pytest.fixture
def created_project(auth_dashboard_page):
    # 1. Действия на первой странице (Дашборде):
    project_name = f"{random.randint(0, 10000)}-проект new"
    auth_dashboard_page.click_create_project()
    auth_dashboard_page.create_project(project_name)
    # 2. Передача управления второй странице (Проекту):
    return ProjectPage(auth_dashboard_page.page)

                
