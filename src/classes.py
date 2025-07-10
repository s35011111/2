class Product:
    def __init__(self, name, description, price, quantity):
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @classmethod
    def new_product(cls, param):
        cls.name = param["name"]
        cls.description = param["description"]
        cls.__price = param["price"]
        cls.quantity = param["quantity"]
        return cls

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Цена не должна быть нулевая или отрицательная")


########################################################################
class Category:

    product_count = 0
    category_count = 0

    def __init__(self, name, description, products):
        self.name = name
        self.description = description

        self.__products = products
        self.product_count = len(products)  #

        self.category_count_ = Category.category_count
        Category.category_count += 1

    def add_product(self, product):
        self.__products.append(product)
        self.product_count += 1

    @property
    def products(self):
        res = ""
        for i in self.__products:
            temp_str = f"{i.name}, {i.price} руб. Остаток: {i.quantity} шт.\n"
            res += temp_str
        return res
