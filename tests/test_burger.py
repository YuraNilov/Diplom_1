import pytest
from unittest.mock import Mock


class TestBurger:
    """Тесты для класса Burger с использованием моков"""

    def test_burger_init_has_no_bun(self, burger):
        """Проверяет, что бургер инициализируется без булки"""
        assert burger.bun is None

    def test_burger_init_has_empty_ingredients(self, burger):
        """Проверяет, что бургер инициализируется с пустыми ингредиентами"""
        assert burger.ingredients == []

    def test_set_buns_sets_bun_correctly(self, burger, mock_bun):
        """Проверяет установку булки"""
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient_increases_ingredients_count(
        self, burger, mock_ingredient_sauce
    ):
        """Проверяет увеличение количества ингредиентов"""
        initial_count = len(burger.ingredients)
        burger.add_ingredient(mock_ingredient_sauce)
        assert len(burger.ingredients) == initial_count + 1

    def test_add_ingredient_adds_correct_ingredient(
        self, burger, mock_ingredient_sauce
    ):
        """Проверяет добавление правильного ингредиента"""
        burger.add_ingredient(mock_ingredient_sauce)
        assert burger.ingredients[0] == mock_ingredient_sauce

    def test_remove_ingredient_decreases_ingredients_count(
        self, burger, mock_ingredient_sauce, mock_ingredient_filling
    ):
        """Проверяет уменьшение количества ингредиентов"""
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        initial_count = len(burger.ingredients)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == initial_count - 1

    def test_remove_ingredient_removes_correct_ingredient(
        self, burger, mock_ingredient_sauce, mock_ingredient_filling
    ):
        """Проверяет удаление правильного ингредиента"""
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        burger.remove_ingredient(0)
        assert burger.ingredients[0] == mock_ingredient_filling

    def test_move_ingredient_changes_first_ingredient(
        self, burger, mock_ingredient_sauce, mock_ingredient_filling
    ):
        """Проверяет изменение первого ингредиента после перемещения"""
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        burger.move_ingredient(0, 1)
        assert burger.ingredients[0] == mock_ingredient_filling

    def test_move_ingredient_changes_second_ingredient(
        self, burger, mock_ingredient_sauce, mock_ingredient_filling
    ):
        """Проверяет изменение второго ингредиента после перемещения"""
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        burger.move_ingredient(0, 1)
        assert burger.ingredients[1] == mock_ingredient_sauce

    def test_get_price_includes_bun_twice(self, burger, mock_bun):
        """Проверяет, что цена булки учитывается дважды"""
        burger.set_buns(mock_bun)
        assert burger.get_price() == 200.0

    def test_get_price_includes_single_ingredient(
        self, burger, mock_bun, mock_ingredient_sauce
    ):
        """Проверяет учёт одного ингредиента в цене"""
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        assert burger.get_price() == 250.0

    def test_get_price_includes_multiple_ingredients(
        self, burger, mock_bun, mock_ingredient_sauce, mock_ingredient_filling
    ):
        """Проверяет учёт нескольких ингредиентов в цене"""
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        assert burger.get_price() == 330.0

    def test_get_receipt_includes_bun_name(
        self, burger, mock_bun, mock_ingredient_sauce
    ):
        """Проверяет наличие имени булки в чеке"""
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        receipt = burger.get_receipt()
        assert "(==== test bun ====)" in receipt

    def test_get_receipt_includes_ingredient_info(
        self, burger, mock_bun, mock_ingredient_sauce
    ):
        """Проверяет наличие информации об ингредиенте в чеке"""
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        receipt = burger.get_receipt()
        assert "= sauce hot sauce =" in receipt

    def test_get_receipt_includes_total_price(
        self, burger, mock_bun, mock_ingredient_sauce
    ):
        """Проверяет наличие общей цены в чеке"""
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        receipt = burger.get_receipt()
        assert "Price: 250" in receipt

    @pytest.mark.parametrize(
        "bun_price,ingredient_prices,expected_total",
        [
            (100, [50, 80], 330),
            (150, [100, 200], 600),
            (200, [], 400),
        ],
    )
    def test_get_price_with_different_prices(
        self, burger, bun_price, ingredient_prices, expected_total
    ):
        """Параметризованный тест для разных цен"""
        mock_bun = Mock()
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)
        for price in ingredient_prices:
            mock_ingredient = Mock()
            mock_ingredient.get_price.return_value = price
            burger.add_ingredient(mock_ingredient)
        assert burger.get_price() == expected_total

    @pytest.mark.parametrize(
        "index_to_remove,expected_remaining",
        [
            (0, 1),
            (1, 1),
        ],
    )
    def test_remove_ingredient_with_different_indexes(
        self,
        burger,
        mock_ingredient_sauce,
        mock_ingredient_filling,
        index_to_remove,
        expected_remaining,
    ):
        """Параметризованный тест для удаления по разным индексам"""
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        burger.remove_ingredient(index_to_remove)
        assert len(burger.ingredients) == expected_remaining