flavours = ["vanilla", "chocolate", "strawberry", "mango"]
scoops = [18, 25, 12, 15]
total_money = 0
for item, cost in zip(flavours, scoops):
    print(f"{item}: {cost} scoops = {cost*8000} soum")
    total_money=cost*8000 + total_money
print(f"Total money: {total_money} soum")
sales=dict(zip(flavours, scoops))
print(sales)
print(f"Chocolate scoops: {sales['chocolate']}")