## Задание 1: Юнит-тестирование веб-приложения Stellar Burgers

### Описание проекта

Автотесты для проверки программы, которая помогает заказать бургер в Stellar Burgers.

### Реализованные сценарии

Созданы юнит-тесты, покрывающие классы `Bun`, `Burger`, `Ingredient`, `Database`.

Процент покрытия 100%. HTML-отчёт о покрытии тестами доступен в папке `htmlcov/index.html`.

### Структура проекта

- `praktikum/` - пакет, содержащий основные классы
- `tests/` - пакет, содержащий юнит-тесты, разделенные по классам
- `praktikum.py` - демонстрация сборки бургера
- `conftest.py` - фикстуры pytest
- `requirements.txt` - зависимости
- `README.md` - документация проекта

### Установка

```bash
# Клонирование репозитория
$ git clone git@github.com:YuraNilov/Diplom_1.git
```

```bash
# Установка зависимостей
$ pip install -r requirements.txt
```

**Запуск автотестов и создание HTML-отчёта о покрытии**

```bash
# Запустить тесты и создать отчёт
$ pytest --cov=praktikum --cov-report=html -v
```

```bash
# Открыть отчёт
start htmlcov/index.html
```
