customers = [
    {
        "id": 1,
        "name": "Emeka",
        "item": "Pot",
        "total_amount": 30000,
        "amount_paid": 20000
    },
    {
        "id": 2,
        "name": "Tobi",
        "item": "Cooler",
        "total_amount": 25000,
        "amount_paid": 25000
    },
    {
        "id": 3,
        "name": "Bobo",
        "item": "Blender",
        "total_amount":66000,
        "amount_paid": 20000
    },
    {
        "id": 4,
        "name": "John",
        "item": "Kettle",
        "total_amount":40000,
        "amount_paid": 15000
    }
]
def add_customer(customers, name, item, total_amount, amount_paid):

    customer = {
        "id": len(customers) + 1,
        "name": name,
        "item": item,
        "total_amount": total_amount,
        "amount_paid": amount_paid
    }

    customers.append(customer)

print("Customer added successfully!")

def view_customers(customers):

    for customer in customers:
        balance = customer["total_amount"] - customer["amount_paid"]

        print("Name:", customer["name"])
        print("Item:", customer["item"])
        print("Balance:", balance)
        print("----------------")
def update_payment(customers, customer_id, payment):

    for customer in customers:

        if customer["id"] == customer_id:

            customer["amount_paid"] += payment

            print("Payment updated!")
            return

    print("Customer not found.")
def delete_customer(customers, customer_id):

    for customer in customers:

        if customer["id"] == customer_id:

            customers.remove(customer)

            print("Customer removed!")
            return

    print("Customer not found.")
view_customers(customers)

add_customer(customers, "Poki", "Pot", 12000, 6000)

update_payment(customers, 2, 5000)

delete_customer(customers, 9)

view_customers(customers)