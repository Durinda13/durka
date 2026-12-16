# Задание 1. Получение списка продуктов
#
# Напиши код, который получает из словаря shop список всех продуктов и сохраняет его в переменную products.
#
# Проверь, что:
#
# Переменная products является списком.
#
# В списке находится ровно 10 элементов.
#
# Каждый элемент списка является словарём.
import fors

def extract_product_names():
    products = fors.shop["products"]
    for product in products:
        print(product["name"])

# Создай функцию extract_product_names() (можешь использовать своё предыдущее решение).
#
# Теперь нужно изменить её поведение.
#
# Условия:
#
# Получить список продуктов из fors.shop.
#
# Создать пустой список product_names.
#
# Перебрать все продукты циклом for.
#
# Добавлять название каждого продукта в product_names.
#
# Вернуть получившийся список через return.

def extract_product_names_2():
    products = fors.shop["products"]
    names = []
    for product in products:
        names.append(product["name"])
    return names


names = extract_product_names_2()
assert len(names) == 10
assert "Помидор сливовидный" in names
assert "Арбуз" not in names


# Создай функцию:
#
#
# python
# def find_product_by_name(product_name):
#     pass
# Функция должна:
#
# Получить список продуктов из fors.shop.
#
# Перебрать все продукты циклом for.
#
# Сравнить название каждого продукта с аргументом product_name.
#
# Если название совпало — вернуть весь словарь найденного продукта.
#
# Если продукт не найден — вернуть None.

def find_product_by_name(product_name):
    products_list = fors.shop["products"]
    for product in products_list:
        if product["name"] == product_name:
            return product
    return None


gold = find_product_by_name("Яблоко Голден")

assert gold["name"] == "Яблоко Голден"
assert gold["type"] == "Яблоко"
assert gold["price"] == 120

watermelon = find_product_by_name("Арбуз")

assert watermelon is None

# Создай функцию:
#
#
# python
# def get_expensive_products():
#     pass
# Условия:
#
# Получить список продуктов из fors.shop.
#
# Создать пустой список expensive_products.
#
# Перебрать продукты циклом for.
#
# Оставить только продукты с ценой больше 100.
#
# Добавить их в expensive_products.
#
# Вернуть получившийся список.

def get_expensive_products():
    products_list = fors.shop["products"]
    expensive_products = []
    for product in products_list:
        if product["price"] > 100:
            expensive_products.append(product)
    return expensive_products


expensive = get_expensive_products()

assert len(expensive) == 5
assert all(product["price"] > 100 for product in expensive)
names_4_job = [product["name"] for product in expensive]
assert "Помидор сливовидный" in names_4_job
assert "Лук репчатый" not in names_4_job
assert "Перец красный" in names_4_job