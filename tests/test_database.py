import pytest
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestDatabase:
    """Тесты для класса Database"""

    def test_database_init_has_three_buns(self, database):
        """Проверяет, что база данных содержит 3 булки"""
        assert len(database.buns) == 3

    def test_database_init_has_six_ingredients(self, database):
        """Проверяет, что база данных содержит 6 ингредиентов"""
        assert len(database.ingredients) == 6

    def test_available_buns_returns_three_buns(self, database):
        """Проверяет, что available_buns возвращает 3 булки"""
        buns = database.available_buns()
        assert len(buns) == 3

    def test_available_ingredients_returns_six_ingredients(self, database):
        """Проверяет, что available_ingredients возвращает 6 ингредиентов"""
        ingredients = database.available_ingredients()
        assert len(ingredients) == 6

    def test_first_bun_is_bun_instance(self, database):
        """Проверяет, что первая булка является экземпляром Bun"""
        buns = database.available_buns()
        assert isinstance(buns[0], Bun)

    def test_first_ingredient_is_ingredient_instance(self, database):
        """Проверяет, что первый ингредиент является экземпляром Ingredient"""
        ingredients = database.available_ingredients()
        assert isinstance(ingredients[0], Ingredient)

    @pytest.mark.parametrize("bun_name", ["black bun", "white bun", "red bun"])
    def test_available_buns_contains_specific_buns(self, database, bun_name):
        """Параметризованный тест для проверки наличия конкретных булок"""
        buns = database.available_buns()
        bun_names = [bun.get_name() for bun in buns]
        assert bun_name in bun_names

    @pytest.mark.parametrize("ingredient_name", [
        "hot sauce", "sour cream", "chili sauce", "cutlet", "dinosaur", "sausage"
    ])
    def test_available_ingredients_contains_specific_ingredients(
        self, database, ingredient_name
    ):
        """Параметризованный тест для проверки наличия конкретных ингредиентов"""
        ingredients = database.available_ingredients()
        ingredient_names = [ingredient.get_name() for ingredient in ingredients]
        assert ingredient_name in ingredient_names

    @pytest.mark.parametrize("index,expected_name", [
        (0, "black bun"),
        (1, "white bun"), 
        (2, "red bun")
    ])
    def test_bun_order_in_database(self, database, index, expected_name):
        """Параметризованный тест для проверки порядка булок"""
        buns = database.available_buns()
        assert buns[index].get_name() == expected_name