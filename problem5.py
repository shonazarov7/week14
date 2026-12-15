def clean_names(names):
    cleaned = []
    for name in names:
        cleaned.append(name.strip().lower())
    return cleaned
def sale_prices(prices):
    cost = []
    for price in prices:
        cost.append(round(price*0.8))
    return cost
def under_budget(prices, limit):
    fixed = []
    for price in prices:
        if price <= limit:
            fixed.append(price)
    return fixed
raw_items = ["  Jacket ", "SCARF", " jeans ", "Boots", "  CAP"]
prices = [300000, 60000, 220000, 350000, 50000]
items=clean_names(raw_items)
new_prices=sale_prices(prices)
for item, old_price, new_price in zip(items, prices, new_prices):
    print(f"{item}: {old_price} -> {new_price} soum")
budget = int(input("Enter your budget: "))
fitting_prices = under_budget(new_prices, budget)
print(f"Items within budget: {len(fitting_prices)}")
if fitting_prices == 0:
    print("No items fit your budget.")
else:
     affordable_items = [item for item, price in zip(items, new_prices) if price <= budget]
for number, item in enumerate(affordable_items, start=1):
        print(f"{number}. {item}")