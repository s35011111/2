class Product:
    def __init__(self, name, description, price, quantity):
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    product_count = 0
    category_count = 0

    def __init__(self, name, description, products):
        self.name = name
        self.description = description

        self.products = products
        self.product_count = len(products)  #

        self.category_count_ = Category.category_count
        Category.category_count += 1

    def add_product(self, product):
        self.products.append(product)
