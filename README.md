# 🧪 Проект автоматизации тестирования Stellar Burgers

Проект создан для автоматизации UI-тестирования веб-приложения **Stellar Burgers** с использованием **Selenium**, **Pytest** и **Allure Reports**.

---

## 📂 Структура проекта

Diplom_3/
│
├── data/ # тестовые данные, URL, генераторы пользователей
│ ├── data.py
│ └── generator.py
│
├── locators/ # локаторы элементов для Page Object
│ ├── main_page_locators.py
│ ├── order_page_locators.py
│ └── auth_page_locators.py
│
├── pages/ # реализация Page Object
│ ├── base_page.py
│ ├── main_page.py
│ ├── login_page.py
│ └── order_feed_page.py
│
├── tests/ # автотесты
│ ├── test_main_page.py
│ └── test_order_feed.py
│
├── conftest.py # фикстуры Pytest и инициализация драйвера
├── requirements.txt
└── README.md


---

## ⚙️ Установка окружения

1. Клонировать проект:
   ```bash
   git clone https://github.com/yourusername/Diplom_3.git
   cd Diplom_3


Создать и активировать виртуальное окружение:

python -m venv .venv
source .venv/bin/activate      # для Linux/Mac
.venv\Scripts\activate         # для Windows


Установить зависимости:

pip install -r requirements.txt

🚀 Запуск тестов
Все тесты:
pytest -v -s --alluredir=allure-results

Тесты с отчётом Allure:
allure serve allure-results

Тесты только по конкретному модулю:
pytest tests/test_order_feed.py::TestOrderFeed

🌐 Поддержка браузеров

Проект тестируется на:

Google Chrome

Mozilla Firefox

Браузеры автоматически управляются с помощью webdriver-manager.

📊 Отчёт Allure

После выполнения тестов открой отчёт:

allure serve allure-results


отчёте отображаются:

Сценарии тестов

Скриншоты шагов

Время выполнения

Ошибки и stack trace

📖 Используемый стек технологий
Компонент	Назначение
Python 3.10+	язык программирования
Pytest	тестовый фреймворк
Selenium	управление браузером
Allure	отчёты о тестировании
Page Object	структура тестов
Webdriver Manager	автоматическая установка драйверов