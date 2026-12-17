name = input("Enter your name: ")

print("Welcome", name)
age = int(input("Enter your age: "))
if age >= 18:
    print("You Are Eligible for this")
else:
    print("You Are not Eligible for this BUTTTT ")

print("CUSTOMER MANAGEMENT SYSTEM")
    
print("1. Add Customer")
print("2. View Customers")
print("3. Update Payment")
print("4. Delete Customer")
print("5. Exit")

choice = input("Select an option: ")

if choice == "1":
    print("Adding customer")

elif choice == "2":
    print("Viewing customers")

elif choice == "3":
    print("Updating payment")

elif choice == "4":
    print("Deleting customer")

elif choice == "5":
    print("Goodbye!")

else:
    print("Invalid option")
customers=[]
def add_customer(customers):

    customer_id= input("Enter customer  id:")
    name=input("Enter your name:"),
    item= input("Enter Product name:"),
    total_amount=int(input("Enter your total amount:"))
    amount_paid=int(input("Enter your amount paid:"))

    customer = {
        "id": customer_id,
        "name": name,
        "item": item,
        "total_amount": total_amount,
        "amount_paid": amount_paid
    }

    customers.append(customer)
    print("Customer added successfully!")

def view_customers(customers):
    if not customers:
        print("No customers found")
        return
    for customer in customers:
        balance = customer["total_amount"] - customer["amount_paid"]
        print("ID:", customer["id"])
        print("Name:", customer["name"])
        print("Item:", customer["item"])
        print("Balance:", balance)
        print("----------------")
def delete_customer(customers):
    customer_id= input("Enter customer  id:")
    customer = {
            "id": customer_id}
    for customer in customers:

        if customer["id"] == customer_id:

            customers.remove(customer)

            print("Customer removed!")
            return

    print("Customer not found.")
def update_payment(customers):
    customer_id= input("Enter customer  id:")
    payment=int(input("Enter the amount"))
    customer = {
        "id": customer_id,
        "payment":payment}
    for customer in customers:
        if customer["id"] == customer_id:
            customer["amount_paid"] += payment

            print("Payment updated!")
            return

    print("Customer not found.")

while True:

    print("\nCUSTOMER MANAGEMENT SYSTEM")
    print("1. Add Customer",add_customer)
    print("2. View Customers",view_customers)
    print("3. Update Customer record",update_payment)
    print("4. Delete customer record",delete_customer)
    print("5. Search for a customer")
    print("6. Exit")

    choice = input("Select an option: ")

    if choice == "1":
        add_customer(customers)

    elif choice == "2":
        view_customers(customers)

    elif choice == "3":
        update_payment(customers)
    elif choice == "4":
        delete_customer(customers)
    elif choice == "5":
        print("Searching for customer")
    elif choice == "6":
        print("Exit")
        break

    else:
        print("Invalid option")
