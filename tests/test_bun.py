import pytest
from praktikum.bun import Bun


class TestBun:
    """Тесты для класса Bun"""

    def test_bun_init_sets_name_correctly(self):
        """Проверяет установку имени булки при инициализации"""
        bun = Bun("black bun", 100)
        assert bun.name == "black bun"

    def test_bun_init_sets_price_correctly(self):
        """Проверяет установку цены булки при инициализации"""
        bun = Bun("white bun", 200.5)
        assert bun.price == 200.5

    def test_get_name_returns_correct_value(self, bun):
        """Проверяет метод get_name"""
        assert bun.get_name() == "test bun"

    def test_get_price_returns_correct_value(self, bun):
        """Проверяет метод get_price"""
        assert bun.get_price() == 150.0

    @pytest.mark.parametrize(
        "name,price", [("black bun", 100), ("white bun", 200.5), ("red bun", 300.0)]
    )
    def test_get_name_with_different_parameters(self, name, price):
        """Параметризованный тест для get_name с разными данными"""
        bun = Bun(name, price)
        assert bun.get_name() == name

    @pytest.mark.parametrize(
        "name,price", [("black bun", 100), ("white bun", 200.5), ("red bun", 300.0)]
    )
    def test_get_price_with_different_parameters(self, name, price):
        """Параметризованный тест для get_price с разными данными"""
        bun = Bun(name, price)
        assert bun.get_price() == price