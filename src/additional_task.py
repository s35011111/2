import json
from typing import Any

from classes import Product, Category


def reading_json(operations_file: str) -> Any:
    """путь до JSON-файла -> список словарей """
    try:
        with open(operations_file, "r", encoding="utf-8", errors="replace") as f:
            result_dict = json.load(f)
        return result_dict
    except FileNotFoundError as e:
        return []

def product_object_creation(dictionary_list):
    result = []
    for i in dictionary_list:
        obj=Product(i["name"],i["description"],i["price"],i["quantity"])
        result.append(obj)
    return result

def category_object_creation(dictionary_list):
    result = []
    for i in dictionary_list:

        obj=Category(i["name"],i["description"],product_object_creation(i["products"]))
        result.append(obj)
    return result
def object_creation(operations_file):
    dictionary_list=reading_json(operations_file)
    return category_object_creation(dictionary_list)
"""sl=(object_creation("C:/Users/Admin/PycharmProjects/PythonProject4/data/products.json"))
print(sl[1].category_count,sl[1].product_count,sl[1].product_count)
for i in sl:
    print(i.category_count,i.name,i.product_count,":")
    for j in i.products:
        print("  ",j.name)
for i in sl:
    print(i.category_count,i.name,i.product_count,":")
    for j in i.products:
        print("  ",j.name)"""
