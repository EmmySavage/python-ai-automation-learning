customers=[]
customers = [
    {   "id":1,
        "name": "Emeka",
        "item": "Pot",
        "total_amount": 30000,
        "amount_paid": 20000
    },
    {    
        "id":2,
        "name": "Ayo",
        "item": "Keg",
        "total_amount": 15000,
        "amount_paid": 5000
    }
]

def add_customer(customers):

    customer_id= int(input("Enter customer  id:"))
    name=input("Enter your name:")
    item= input("Enter Product name:")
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
def calculate_total_debt(customers):
    total_debt=0
    for customer in customers:
        balance=customer["total_amount"]- customer["amount_paid"]
        total_debt  += balance
    return total_debt
    print(calculate_total_debt(customers))
def view_customers(customers):
    if not customers:
        print("Customer not available")
        return
    for customer in customers:
        balance= customer["total_amount"]- customer["amount_paid"]

        print("Name:",customer["name"])
        print("Item:", customer["item"])
        print("Total_amount:", customer["total_amount"])
        print("Balance",balance)
        print("...............")
def search_customer(customers):
    customer_id= int(input("Enter customer id:"))
    customer = {
            "id": customer_id}
    for customer in customers:
        balance= customer["total_amount"]- customer["amount_paid"]
        if customer["id"] == customer_id:
            print("Name:",customer["name"])
            print("Total_amount:", customer["total_amount"])
            print("Balance",balance)
            print("...............")
            return
            
    print("Customer not found.")
def delete_customer(customers):
    customer_id= int(input("Enter customer id:"))
    customer = {
            "id": customer_id}
    for customer in customers:

        if customer["id"] == customer_id:

            customers.remove(customer)

            print("Customer removed!")
            return

    print("Customer not found.")
def update_payment(customers):

    customer_id = int(input("Enter customer id:"))

    for customer in customers:

        if customer["id"] == customer_id:

            balance = customer["total_amount"] - customer["amount_paid"]

            print("Outstanding balance:", balance)

            payment = int(input("Enter additional payment:"))

            if payment <= 0:
                print("Enter a valid payment amount.")

            elif payment > balance:
                print("Payment exceeds outstanding balance.")

            else:
                customer["amount_paid"] += payment

                new_balance = customer["total_amount"] - customer["amount_paid"]

                print("Payment accepted!")
                print("Total amount paid:", customer["amount_paid"])
                print("Remaining balance:", new_balance)

            return

    print("Customer not found.")
def customer_menu():
  while True:

    print("\nCUSTOMER MANAGEMENT SYSTEM")
    print("1. Add Customer",add_customer)
    print("2. View Customers",view_customers)
    print("3. Update Customer record",update_payment)
    print("4. Delete customer record",delete_customer)
    print("5. Search for a customer",search_customer)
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
        search_customer(customers)
    elif choice == "6":
        print("Exit")
        break

    else:
        print("Invalid option")

