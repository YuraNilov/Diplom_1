import pytest
from unittest.mock import Mock
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


# Фикстуры для реальных объектов
@pytest.fixture
def bun():
    """Создает реальный объект булки для тестирования методов Bun"""
    return Bun("test bun", 150.0)


@pytest.fixture
def sauce_ingredient():
    """Создает реальный объект соуса для тестирования методов Ingredient"""
    return Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100.0)


@pytest.fixture
def filling_ingredient():
    """Создает реальный объект начинки для тестирования методов Ingredient"""
    return Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 150.0)


# Моки для изоляции тестов Burger (создаются в фикстурах)
@pytest.fixture
def mock_bun():
    """Создает мок-объект булки для тестирования Burger без зависимостей"""
    mock_bun = Mock()
    mock_bun.get_name.return_value = "test bun"
    mock_bun.get_price.return_value = 100.0
    return mock_bun


@pytest.fixture
def mock_ingredient_sauce():
    """Создает мок-объект соуса для тестирования Burger без зависимостей"""
    mock_ingredient = Mock()
    mock_ingredient.get_type.return_value = "SAUCE"
    mock_ingredient.get_name.return_value = "hot sauce"
    mock_ingredient.get_price.return_value = 50.0
    return mock_ingredient


@pytest.fixture
def mock_ingredient_filling():
    """Создает мок-объект начинки для тестирования Burger без зависимостей"""
    mock_ingredient = Mock()
    mock_ingredient.get_type.return_value = "FILLING"
    mock_ingredient.get_name.return_value = "cutlet"
    mock_ingredient.get_price.return_value = 80.0
    return mock_ingredient


# Фикстуры для тестируемых классов
@pytest.fixture
def burger():
    """Создает новый экземпляр Burger для каждого теста"""
    from praktikum.burger import Burger
    return Burger()


@pytest.fixture
def database():
    """Создает экземпляр Database с предзаполненными данными"""
    from praktikum.database import Database
    return Database()