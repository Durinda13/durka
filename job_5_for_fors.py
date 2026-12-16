import fors
# Задание №5. Найти продукты стоимостью от 50 до 150 рублей включительно.
#
# Напиши функцию:
#
#
# python
# def get_products_by_price():
#     pass
# Условия:
#
# Получить список продуктов.
#
# Создать пустой список для результатов.
#
# Перебрать все продукты.
#
# Оставить продукты, цена которых не меньше 50 и не больше 150.
#
# Вернуть список подходящих продуктов.

def get_products_by_price():
    products_list = fors.shop["products"]
    middle_price_list = []
    for product in products_list:
        if product["price"] < 50 or product["price"] > 150:
            continue
        middle_price_list.append(product)
    return middle_price_list


filtred = get_products_by_price()

assert len(filtred) == 7
assert all(50 <= product["price"] <= 150 for product in filtred)
names = [product_name["name"] for product_name in filtred]
assert "Помидор сливовидный" in names
assert "Перец красный" not in names
assert "Лук репчатый" not in names