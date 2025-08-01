from abc import ABC, abstractmethod
from typing import Any, Union


class BaseProduct(ABC):
    @property
    @abstractmethod
    def price(self: Any) -> Union[float, Any]:
        pass

    @classmethod
    @abstractmethod
    def new_product(cls: Any, param: Any) -> Any:
        pass

    @abstractmethod
    def __str__(self: Any) -> str:
        pass

    @abstractmethod
    def __add__(self: Any, other: Any) -> Union[float, Any]:
        pass


########################################################################
class ProductMixin:
    def __init__(self: Any, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        print(f"{self.__repr__()}")

    def __repr__(self: Any) -> str:
        return f"{type(self).__name__}({getattr(self,'name','?')}, {getattr(self,'description','?')}, {getattr(self,'price','?')}, {getattr(self,'quantity','?')})"


########################################################################
class Product(ProductMixin, BaseProduct):
    def __init__(self: Any, name: str, description: str, price: float, quantity: int) -> None:
        if quantity == 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity
        super().__init__()

    @classmethod
    def new_product(cls: Any, param: Any) -> Any:
        cls.name = param["name"]
        cls.description = param["description"]
        cls.__price = param["price"]
        cls.quantity = param["quantity"]
        return cls

    @property
    def price(self: Any) -> Union[float, Any]:
        return self.__price

    @price.setter
    def price(self: Any, new_price: float) -> None:
        if new_price > 0:
            self.__price = new_price
        else:
            print("Цена не должна быть нулевая или отрицательная")

    def __str__(self: Any) -> str:
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    def __add__(self: Any, other: Any) -> Union[float, Any]:
        if type(self) == type(other):
            return self.__price * self.quantity + other.__price * other.quantity
        else:
            raise TypeError("TypeError")


########################################################################
class Smartphone(Product):
    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ):
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


########################################################################
class LawnGrass(Product):
    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ):
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color


########################################################################
class Category:

    product_count = 0
    category_count = 0

    def __init__(self: Any, name: str, description: str, products: list) -> None:

        self.name = name
        self.description = description

        self.__products = products

        self.product_count = len(products)

        self.category_count_ = Category.category_count
        Category.category_count += 1

        self.product_amount = self.total()

    def add_product(self: Any, product: Product) -> None:
        if isinstance(product, Product) or issubclass(product, Product):  #
            self.__products.append(product)
            self.product_count += 1

    def total(self: Any) -> int:
        res = 0
        for i in self.__products:
            res += i.quantity
        return res

    @property
    def products(self: Any) -> str:
        res = ""
        for i in self.__products:
            temp_str = f"{i.name}, {i.price} руб. Остаток: {i.quantity} шт.\n"
            res += temp_str
        return res

    def __str__(self: Any) -> str:
        return f"{self.name}, количество продуктов: {self.product_amount} шт."

    def middle_price(self: Any) -> Any:
        res = 0
        for i in self.__products:
            res += i.price * i.quantity
        try:
            return round(res / self.total(), 2)
        except ZeroDivisionError:
            return 0


########################################################################
