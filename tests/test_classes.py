from typing import Any

import pytest

from src.classes import Category, LawnGrass, Product, Smartphone

product4 = Product('55" QLED 4K', "Фоновая подсветка", 123000.0, 7)
product3 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
product5 = Product("", "", 0.0, 1)
category1 = Category(
    "Телевизоры",
    "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником",
    [product4],
)
smartphone1 = Smartphone(
    "Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5, 95.5, "S23 Ultra", 256, "Серый"
)
grass1 = LawnGrass("Газонная трава", "Элитная трава для газона", 500.0, 20, "Россия", "7 дней", "Зеленый")
empty_obj = Product("", "", 0.0, 1)


def test_Product() -> None:
    obj = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)

    assert obj.name == "Samsung Galaxy S23 Ultra"
    assert obj.description == "256GB, Серый цвет, 200MP камера"
    assert obj.price == 180000.0
    assert obj.quantity == 5
    with pytest.raises(ValueError) as error:
        empty_obj_ = Product("", "", 0.0, 0)
    assert "Товар с нулевым количеством не может быть добавлен" in str(error.value)


def test_product_pricesetter() -> None:
    empty_obj.price = 10.0
    assert str(empty_obj) == ", 10.0 руб. Остаток: 1 шт."
    empty_obj.price = -10.0
    assert str(empty_obj) == ", 10.0 руб. Остаток: 1 шт."


def test_Category() -> None:
    category_ = Category(
        "Телевизоры",
        "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником",
        [product4],
    )
    assert category_.name == "Телевизоры"
    assert (
        category_.description
        == "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником"
    )
    assert category_.products == '55" QLED 4K, 123000.0 руб. Остаток: 7 шт.\n'
    assert category_.product_count == 1
    assert category_.category_count == 2
    empty_category = Category("", "", [])
    assert empty_category.name == ""
    assert empty_category.description == ""
    assert empty_category.product_count == 0
    assert empty_category.category_count == 3


def test_add_product() -> None:
    category1.add_product(empty_obj)

    assert category1.product_count == 2


def test_new_product() -> None:
    product_dict = Product.new_product(
        {
            "name": "Samsung Galaxy S23 Ultra",
            "description": "256GB, Серый цвет, 200MP камера",
            "price": 180000.0,
            "quantity": 5,
        }
    )
    assert product_dict.name == "Samsung Galaxy S23 Ultra"
    assert product_dict.description == "256GB, Серый цвет, 200MP камера"

    assert product_dict.quantity == 5


def test_product_str() -> None:
    assert str(product3) == "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."
    assert str(product4) == '55" QLED 4K, 123000.0 руб. Остаток: 7 шт.'
    assert str(product5) == ", 0.0 руб. Остаток: 1 шт."


def test_category_str() -> None:
    assert str(category1) == "Телевизоры, количество продуктов: 7 шт."


def test_product_add() -> None:

    assert product3 + product4 == 1761000.0
    assert product3 + product5 == 900000.0
    assert product5 + product4 == 861000.0
    with pytest.raises(TypeError) as error:
        smartphone1 + grass1
    assert "TypeError" in str(error.value)


def test_Smartphone() -> None:
    assert smartphone1.name == "Samsung Galaxy S23 Ultra"
    assert smartphone1.description == "256GB, Серый цвет, 200MP камера"
    assert smartphone1.price == 180000.0
    assert smartphone1.quantity == 5
    assert smartphone1.efficiency == 95.5
    assert smartphone1.model == "S23 Ultra"
    assert smartphone1.memory == 256
    assert smartphone1.color == "Серый"


def test_LawnGrass() -> None:
    assert grass1.name == "Газонная трава"
    assert grass1.description == "Элитная трава для газона"
    assert grass1.price == 500.0
    assert grass1.quantity == 20
    assert grass1.country == "Россия"
    assert grass1.germination_period == "7 дней"
    assert grass1.color == "Зеленый"


def test_ProductMixin(capsys: Any) -> None:
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    captured = capsys.readouterr()
    assert captured.out == "Product(Iphone 15, 512GB, Gray space, 210000.0, 8)\n"


def test_middle_price() -> None:
    assert category1.middle_price() == 107626.25
