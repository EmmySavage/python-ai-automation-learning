customers = [
    {
        "name": "Emeka",
        "product": "Blender",
        "total amount":66000,
        "balance": 20000
    },
    {
        "name": "John",
        "product": "Kettle",
        "total amount":40000,
        "balance": 15000
    },
    {
        "name": "Ayo",
        "product": "Cooler",
        "total amount":80000,
        "balance": 30000
    }
]
print(customers[1]["product"])
for customer in customers:
    print(customer["name"])

for customer in customers:
    print("Customer:", customer["name"])
    print("Product:", customer["product"])
    print("Total amount:", customer["total amount"])
    print("----------------")