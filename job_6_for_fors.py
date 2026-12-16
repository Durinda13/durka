import fors
# Создай функцию:
# def get_selected_products():
#     pass
# Она должна:
# Получить список продуктов из fors.shop.
# Создать пустой список selected_products.
# Перебрать все продукты.
#
# Оставить только продукты с типами:
# "Помидор"
# "Огурец"
# "Банан"
#
# Вернуть список найденных продуктов.
#
# Проверки
#
# selected = get_selected_products()
#
# assert len(selected) == 3
#
# types = [product["type"] for product in selected]
#
# assert "Помидор" in types
# assert "Огурец" in types
# assert "Банан" in types
# assert "Картофель" not in types

def get_selected_products():
    products_list = fors.shop["products"]
    selected_products = []
    for product in products_list:
        if product["type"] in ("Помидор", "Огурец", "Банан"):
            selected_products.append(product)
    return selected_products

selected = get_selected_products()

assert len(selected) == 3

types = [product["type"] for product in selected]

assert "Помидор" in types
assert "Огурец" in types
assert "Банан" in types
assert "Картофель" not in types
