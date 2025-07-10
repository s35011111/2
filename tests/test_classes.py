from src.classes import Category, Product

product4 = Product('55" QLED 4K', "Фоновая подсветка", 123000.0, 7)


def test_Product():
    obj = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    assert obj.name == "Samsung Galaxy S23 Ultra"
    assert obj.description == "256GB, Серый цвет, 200MP камера"
    assert obj.price == 180000.0
    assert obj.quantity == 5
    empty_obj = Product("", "", 0.0, 0)
    assert empty_obj.name == ""
    assert empty_obj.description == ""
    assert empty_obj.price == 0.0
    assert empty_obj.quantity == 0


def test_Category():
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
    assert category_.category_count == 1
    empty_category = Category("", "", [])
    assert empty_category.name == ""
    assert empty_category.description == ""

    assert empty_category.product_count == 0
    assert empty_category.category_count == 2


def test_new_product():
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
