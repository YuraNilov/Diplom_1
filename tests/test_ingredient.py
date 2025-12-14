import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestIngredient:
    """Тесты для класса Ingredient"""

    def test_ingredient_init_sets_type_correctly(self):
        """Проверяет установку типа ингредиента"""
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        assert ingredient.type == INGREDIENT_TYPE_SAUCE

    def test_ingredient_init_sets_name_correctly(self):
        """Проверяет установку имени ингредиента"""
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 150)
        assert ingredient.name == "cutlet"

    def test_ingredient_init_sets_price_correctly(self):
        """Проверяет установку цены ингредиента"""
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "chili sauce", 300)
        assert ingredient.price == 300

    def test_get_price_returns_correct_value(self, sauce_ingredient):
        """Проверяет метод get_price для соуса"""
        assert sauce_ingredient.get_price() == 100.0

    def test_get_name_returns_correct_value(self, sauce_ingredient):
        """Проверяет метод get_name для соуса"""
        assert sauce_ingredient.get_name() == "hot sauce"

    def test_get_type_for_sauce_returns_sauce_type(self, sauce_ingredient):
        """Проверяет метод get_type для соуса"""
        assert sauce_ingredient.get_type() == INGREDIENT_TYPE_SAUCE

    def test_get_type_for_filling_returns_filling_type(self, filling_ingredient):
        """Проверяет метод get_type для начинки"""
        assert filling_ingredient.get_type() == INGREDIENT_TYPE_FILLING

    @pytest.mark.parametrize(
        "ingredient_type,name,price",
        [
            (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
            (INGREDIENT_TYPE_FILLING, "dinosaur", 200.5),
            (INGREDIENT_TYPE_SAUCE, "sour cream", 150),
        ],
    )
    def test_get_type_with_different_parameters(self, ingredient_type, name, price):
        """Параметризованный тест для get_type"""
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_type() == ingredient_type

    @pytest.mark.parametrize(
        "ingredient_type,name,price",
        [
            (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
            (INGREDIENT_TYPE_FILLING, "sausage", 350.0),
            (INGREDIENT_TYPE_FILLING, "cutlet", 100),
        ],
    )
    def test_get_name_with_different_parameters(self, ingredient_type, name, price):
        """Параметризованный тест для get_name"""
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize(
        "ingredient_type,name,price",
        [
            (INGREDIENT_TYPE_FILLING, "dinosaur", 200.5),
            (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
            (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        ],
    )
    def test_get_price_with_different_parameters(self, ingredient_type, name, price):
        """Параметризованный тест для get_price"""
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_price() == price