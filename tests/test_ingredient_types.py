from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestIngredientTypes:
    """Тесты для типов ингредиентов"""

    def test_sauce_type_has_correct_value(self):
        """Проверяет значение константы SAUCE"""
        assert INGREDIENT_TYPE_SAUCE == "SAUCE"

    def test_filling_type_has_correct_value(self):
        """Проверяет значение константы FILLING"""
        assert INGREDIENT_TYPE_FILLING == "FILLING"

    def test_sauce_and_filling_are_different(self):
        """Проверяет что SAUCE и FILLING разные значения"""
        assert INGREDIENT_TYPE_SAUCE != INGREDIENT_TYPE_FILLING
