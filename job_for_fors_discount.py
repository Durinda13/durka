import fors


def discount_price():
    products_list = fors.shop["products"]
    products_list_discount = []
    for product in products_list:
        new_product = product.copy()

        if new_product["type"] == "Яблоко":
           new_product["price"] = new_product["price"] * 0.8

        products_list_discount.append(new_product)
    return products_list_discount

new_list =discount_price()
print(new_list)
print(fors.shop["products"])