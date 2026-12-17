customers = [
    {"name": "Emeka", "balance": 5000},
    {"name": "John", "balance": 0},
    {"name": "Ayo", "balance": 3000},
    {"name": "Tobi", "balance": 2000}
]
def remove_customer(customers,customer_name):
    updated_customers=[]
    for customer in customers:
        if customer ["name"] != customer_name:
            updated_customers.append(customer)
    return updated_customers

customers = remove_customer(customers, "John")
customers= remove_customer(customers,"Ayo")
print(customers)