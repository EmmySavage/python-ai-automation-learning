customers = [
    {"name": "Emeka", "balance": 10000},
    {"name": "John", "balance": 5000},
    {"name": "Ayo", "balance": 8000}
]
for customer in customers:
    if customer ["name"] =="Emeka":
        customer["balance"]= customer["balance"]-4000
print(customers)

customers = [
    {"name": "Emeka","Amount_paid":3000, "balance": 10000},
    {"name": "John","Amount_paid":4000, "balance": 5000},
    {"name": "Ayo","Amount_paid":50000, "balance": 30000},
    {"name": "Bayo","Amount_paid":4000, "balance": 9000},
    {"name": "Dayo", "Amount_paid":8000, "balance": 18000}
]
for customer in customers:
    if customer ["name"] == "Ayo":
        customer["Amount_paid"]=customer["Amount_paid"] + 10000
        customer["balance"]=customer["balance"]-10000
for customer in customers:
    if customer["name"] == "Ayo":
        print("Customer:", customer["name"])
        print("Amount paid:", customer["Amount_paid"])
        print("Outstanding balance:", customer["balance"])