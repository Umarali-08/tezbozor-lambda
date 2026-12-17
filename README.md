# TezBozor: Product Analytics Module

A Python product analytics module built for TezBozor online grocery shop. It analyzes product data to generate reports such as price sorting, top-rated items, low-stock alerts, discounted prices, and total warehouse stock value.

## Author
- **Full Name:** Bekmatov Umarali
- **Group:** 101

## Topics Used
- `lambda` functions
- `sorted()`
- `filter()`
- `map()`
- `min()` / `max()`
- `sum()`

## How to Run
Make sure all files are in the same folder, then run:

```bash
python main.py
```

## Example Output
```text
=== TezBozor Product Analytics Report ===

1. Sorted by price:
['Bread', 'Milk', 'Sugar', 'Apple', 'Juice', 'Banana', 'Rice', 'Tea', 'Cheese', 'Honey']

2. Top 3 rated:
['Bread', 'Honey', 'Cheese']

3. In stock:
['Apple', 'Bread', 'Rice', 'Milk', 'Cheese', 'Tea', 'Honey', 'Juice']

4. Category 'dairy':
['Milk', 'Cheese']

5. All product names:
['Apple', 'Banana', 'Bread', 'Rice', 'Milk', 'Cheese', 'Tea', 'Honey', 'Sugar', 'Juice']

6. 10% discounted prices:
[('Apple', 16200), ('Banana', 23400), ('Bread', 3600), ('Rice', 28800), ('Milk', 12600), ('Cheese', 85500), ('Tea', 40500), ('Honey', 108000), ('Sugar', 14400), ('Juice', 19800)]

7. Most expensive & cheapest:
Most expensive: Honey (120000 UZS)
Cheapest: Bread (4000 UZS)

8. Total warehouse stock value:
5586000 UZS

9. Price labels:
Apple: cheap
Banana: cheap
Bread: cheap
Rice: expensive
Milk: cheap
Cheese: expensive
Tea: expensive
Honey: expensive
Sugar: cheap
Juice: cheap

10. Low stock (less than 10):
['Cheese', 'Honey', 'Juice']

Sorted by category then price:
bakery - Bread: 4000 UZS
dairy - Milk: 14000 UZS
dairy - Cheese: 95000 UZS
drinks - Juice: 22000 UZS
drinks - Tea: 45000 UZS
fruit - Apple: 18000 UZS
fruit - Banana: 26000 UZS
grains - Sugar: 16000 UZS
grains - Rice: 32000 UZS
sweets - Honey: 120000 UZS