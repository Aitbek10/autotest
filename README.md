# Автотесты: UI (Playwright) + API (requests)

Учебный проект автоматизации тестирования на Python.

*Training test automation project: UI tests for the Sauce Demo shop and API tests for JSONPlaceholder, written with Python, pytest and Playwright.*

## Что тестируется

**UI — демо-магазин [saucedemo.com](https://www.saucedemo.com)**
- вход с верными данными;
- вход с неверными данными: заблокированный пользователь, неверный пароль, пустой логин, пустой пароль (параметризованный тест);
- добавление и удаление товара из корзины;
- сортировка товаров по цене;
- оформление заказа целиком и ошибка, если не заполнено имя.

**API — тестовый REST API [jsonplaceholder.typicode.com](https://jsonplaceholder.typicode.com)**
- GET: один пост, список постов, несуществующий пост (404);
- фильтр комментариев по `postId` (параметризация);
- POST, PUT, DELETE;
- проверка обязательных полей пользователя, `Content-Type` и времени ответа.

Всего 16 тестов (21 запуск с учётом параметров): позитивные и негативные.

## Стек

- Python 3.12
- pytest (фикстуры, параметризация, маркеры)
- Playwright (UI-тесты, паттерн Page Object)
- requests (API-тесты)
- pytest-html (HTML-отчёт)
- GitHub Actions (тесты запускаются автоматически при каждом push)

## Структура

```
autotest/
├── pages/                 # Page Object: страницы сайта и их элементы
│   ├── login_page.py
│   ├── inventory_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                # UI-тесты
│   └── api/               # API-тесты
├── conftest.py            # общие фикстуры (вход на сайт, HTTP-сессия)
├── pytest.ini             # настройки pytest и маркеры ui / api
├── requirements.txt
└── .github/workflows/tests.yml   # запуск тестов в GitHub Actions
```

## Как запустить

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

pytest                 # все тесты
pytest -m api          # только API
pytest -m ui           # только UI
pytest -m ui --headed  # UI с открытым окном браузера
```

HTML-отчёт:

```bash
pytest --html=report/report.html --self-contained-html
```

Отчёт появится в папке `report/`. В GitHub Actions он сохраняется как артефакт `test-report` у каждого запуска.

## Автор

Эгембердиев Айтибек, Junior QA Automation
