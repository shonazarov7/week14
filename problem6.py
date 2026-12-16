def get_name(laptop):
    name=laptop["name"].lower()
    return name
def get_ram(laptop):
    ram=laptop["ram"]
    return ram
def get_price(laptop):
    price=laptop["price"]
    return price
laptops = [
    {"name": "thinkPad", "ram": 16, "price": 950},
    {"name": "MacBook", "ram": 8, "price": 1100},
    {"name": "acer Swift", "ram": 16, "price": 720},
    {"name": "Dell XPS", "ram": 32, "price": 1450},
    {"name": "asus Vivo", "ram": 8, "price": 650},
]
by_name=sorted(laptops, key=get_name)
print("By name:")
for i, laptop in enumerate(by_name, start=1):
    print(f"{i}. {get_name(laptop)}")
by_price=sorted(laptops, key=get_price)
print("By price")
for i, laptop in enumerate(by_price, start=1):
    print(f"{i}. {get_name(laptop)} - {get_price(laptop)} $")
by_ram=sorted(laptops, key=get_ram,reverse=True)
print("By ram:")
for i, laptop in enumerate(by_ram, start=1):
    print(f"{i}. {get_name(laptop)} - {get_ram(laptop)}")
print(f"First in original list: {laptops[0]["name"]}")