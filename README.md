# Sprint 7 API tests

Автотесты для API сервиса Яндекс Самокат

## Что проверяется

- Создание курьера
- Авторизация курьера
- Удаление курьера
- Создание заказа
- Получение списка заказов

## Установка Linux

```bash
python -m venv .venv
source venv/bin/activate
pip install -r requirements.txt
```

## Запуск тестов

Запустить все тесты:

```bash
pytest
```

Запустить smoke-тесты:

```bash
pytest -m smoke
```

Запустить regression-тесты:

```bash
pytest -m regression
```

## Allure-отчет

Запустить тесты с генерацией результатов Allure:

```bash
pytest --alluredir=allure_results
```
