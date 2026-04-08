# Автотесты для интернет-магазина "Мебель Март"

Автоматизированный тест-фреймворк для GUI интернет-магазина `mebelmart-saratov.ru`. Проект реализует многослойную архитектуру, паттерн Page Object и поддерживает параллельный запуск тестов в нескольких браузерах с формированием детального Allure-отчета.

## Содержание

- [Технологии](#технологии)
- [Архитектура проекта](#архитектура-проекта)
- [Реализованные тесты](#реализованные-тесты)
- [Требования к окружению](#требования-к-окружению)
- [Установка и настройка](#установка-и-настройка)
- [Запуск тестов](#запуск-тестов)
- [Формирование Allure отчета](#формирование-allure-отчета)
- [Параллельный запуск](#параллельный-запуск)

## Технологии

| Компонент | Технология |
|-----------|------------|
| Язык | Python 3.9+ |
| Фреймворк тестирования | Pytest 8.1.1 |
| Браузерный драйвер | Playwright 0.4.3 |
| Отчетность | Allure Pytest 2.13.5 |
| Параллельный запуск | Pytest Xdist 3.5.0 |
| Паттерны | Layered Architecture, Page Object |
| Локаторы | CSS, XPath |

## Архитектура проекта

Проект построен на **Layered Architecture Pattern** (многослойная архитектура):

```text
tests/                  # Слой тестов
├── test_filter.py      # Тесты фильтрации
├── test_cart.py        # Тесты корзины
├── test_favorite.py    # Тесты избранного
├── test_search.py      # Тесты поиска
├── test_product.py     # Тесты карточки товара

pages/                  # Слой Page Objects
├── base_page.py        # Базовый класс (общие методы)
├── catalog_page.py     # Страница каталога
├── product_page.py     # Карточка товара
├── cart_page.py        # Страница корзины
├── favorites_page.py   # Страница избранного
├── search_results_page.py # Результаты поиска
├── header_component.py # Компонент шапки сайта

config/                 # Слой конфигурации
├── settings.py         # URL, таймауты, пути

utils/                  # Вспомогательный слой
└── allure_attach.py    # Утилиты для Allure
```

### Ключевые особенности реализации

- **Явные ожидания** — все методы используют `wait_for_selector` с настраиваемым таймаутом
- **CSS и XPath локаторы** — комбинированное использование для надежности
- **Скриншоты при падении** — автоматическое прикрепление к Allure отчету
- **Логирование шагов** — каждый шаг теста обернут в `allure.step`
- **Поддержка 2 браузеров** — Chromium (Chrome) и Firefox

## Реализованные тесты

| # | Тест | Файл | Проверяемый сценарий |
|---|------|------|----------------------|
| 2.1 | Фильтрация по цене | `test_filter.py` | Применение фильтра "Цена от 10000 до 20000", проверка наличия товара "Диван замша" в результатах |
| 2.2 | Детали товара | `test_product.py` | Открытие карточки "Диван Мешковина", проверка характеристики "Ширина: 2200 мм" |
| 2.3 | Добавление в избранное | `test_favorite.py` | Добавление первого товара в избранное и проверка его отображения в разделе |
| 2.4 | Поиск по названию | `test_search.py` | Поиск по запросу "Бостон", проверка первого результата |
| 2.5 | Корзина и цена | `test_cart.py` | Добавление товара в корзину, проверка соответствия цены |

## Требования к окружению

- **Python** 3.9 или выше
- **Playwright** браузеры (Chromium, Firefox)
- **Git** для клонирования репозитория
- **Allure** командная строка для генерации отчетов
- **Java Runtime** (для работы Allure)

## Установка и настройка

### 1. Клонирование репозитория

```bash
git clone https://github.com/https://github.com/allkon14/mebel-mart.git
cd mebel-mart
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

Содержимое `requirements.txt`:
```
pytest==8.1.1
pytest-playwright==0.4.3
allure-pytest==2.13.5
pytest-xdist==3.5.0
```

### 3. Установка браузеров Playwright

```bash
playwright install chromium firefox
```

### 4. Проверка конфигурации

Отредактируйте `config/settings.py` при необходимости:
- `BASE_URL` — адрес тестируемого сайта
- `DEFAULT_TIMEOUT` — таймауты ожидания (мс)
- `HEADLESS` — режим отображения браузера

## Запуск тестов

### Запуск всех тестов (Chromium, 1 поток)

```bash
pytest tests/ --browser=chromium
```

### Запуск с выбором браузера

```bash
# Google Chrome (через Chromium)
pytest tests/ --browser=chromium

# Firefox
pytest tests/ --browser=firefox
```

### Запуск конкретного теста

```bash
pytest tests/test_cart.py --browser=chromium
```

### Запуск с Allure отчетом

```bash
pytest tests/ --browser=chromium --alluredir=allure-results
```

### Параллельный запуск (4 потока)

```bash
pytest tests/ -n 4 --browser=chromium --alluredir=allure-results
```

### Автоматическое определение количества потоков

```bash
pytest tests/ -n auto --browser=chromium
```

## Формирование Allure отчета

### 1. Генерация и открытие отчета

```bash
# Сгенерировать отчет из результатов
allure generate allure-results --clean -o allure-report

# Открыть отчет в браузере
allure open allure-report
```

### 2. Что содержит отчет Allure

- **Шаги теста** — каждый шаг с `allure.step` отображается с вложениями
- **Скриншоты** — основные этапы теста (force=True) и скриншот при падении
- **Логи** — информация о найденных товарах, ценах, URL
- **Вложения** — отладочная информация, HTML страницы при падении
- **Теги** — `@allure.feature` и `@allure.story` для группировки

## Параллельный запуск

Проект использует `pytest-xdist` для параллельного выполнения тестов.

### Конфигурация в `pytest.ini`

```ini
[pytest]
addopts = -v --alluredir=allure-results --browser=chromium -n auto
testpaths = tests
```


### Установка allure

```bash
# macOS
brew install allure

# Linux (требуется sudo)
sudo apt-add-repository ppa:qameta/allure
sudo apt-get update
sudo apt-get install allure

# Windows (через Scoop)
scoop install allure
```

![img.png](allure-report.png)