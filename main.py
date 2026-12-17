from data import products
from analytics import (
    sort_by_price,
    top_rated,
    in_stock,
    by_category,
    names,
    discounted,
    most_expensive,
    cheapest,
    stock_value,
    price_label,
    low_stock,
    sort_by_category_then_price,
)

print("=== TezBozor Product Analytics Report ===")

print("\n1. Sorted by price:")
print(names(sort_by_price(products)))

print("\n2. Top 3 rated:")
print(names(top_rated(products, 3)))

print("\n3. In stock:")
print(names(in_stock(products)))

print("\n4. Category 'dairy':")
print(names(by_category(products, "dairy")))

print("\n5. All product names:")
print(names(products))

print("\n6. 10% discounted prices:")
print(discounted(products, 10))

print("\n7. Most expensive & cheapest:")
exp = most_expensive(products)
chp = cheapest(products)
print(f"Most expensive: {exp['name']} ({exp['price']} UZS)")
print(f"Cheapest: {chp['name']} ({chp['price']} UZS)")

print("\n8. Total warehouse stock value:")
print(f"{stock_value(products)} UZS")

print("\n9. Price labels:")
for p in products:
    print(f"{p['name']}: {price_label(p['price'])}")

print("\n10. Low stock (less than 10):")
print(names(low_stock(products, 10)))

print("\nSorted by category then price:")
for p in sort_by_category_then_price(products):
    print(f"{p['category']} - {p['name']}: {p['price']} UZS")