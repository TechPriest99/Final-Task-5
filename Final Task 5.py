purchases = [
    {"item": "apple", "category": "fruit", "price": 1.2, "quantity": 10},
    {"item": "banana", "category": "fruit", "price": 0.5, "quantity": 5},
    {"item": "milk", "category": "dairy", "price": 1.5, "quantity": 2},
    {"item": "bread", "category": "bakery", "price": 2.0, "quantity": 3},
]
def min_price(purchases):
    return min(purchases, key=lambda p: p["price"])["price"]
def total_revenue(purchases):
    return f'Общая выручка: {sum(p["price"] * p["quantity"] for p in purchases)}'
def items_by_category(purchases):
    result = {}
    for p in purchases:
        result.setdefault(p["category"], []).append(p["item"])
    return f'Товары по категориям: {result}'
def expensive_purchases(purchases, threshold):
    return f'Покупки дороже {threshold}: {[p for p in purchases if p["price"] >= threshold]}'
def average_price_by_category(purchases):
    prices_by_category = {}
    for p in purchases:
        cat = p["category"]
        prices_by_category.setdefault(cat, []).append(p["price"])
    averages = {
        cat: round(sum(prices) / len(prices), 2)
        for cat, prices in prices_by_category.items()
    }
    return f'Средняя цена по категориям: {averages}'
def most_frequent_category(purchases):
    quantities_by_category = {}
    for p in purchases:
        cat = p["category"]
        quantities_by_category[cat] = quantities_by_category.get(cat, 0) + p["quantity"]
    category_by_max_quantity = max(quantities_by_category, key=quantities_by_category.get)
    return f'Категория с наибольшим количеством проданных товаров: {category_by_max_quantity}'
print(total_revenue(purchases))
print(items_by_category(purchases))
print(expensive_purchases(purchases, min_price(purchases)))
print(average_price_by_category(purchases))
print(most_frequent_category(purchases))