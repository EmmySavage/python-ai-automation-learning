from customers import customers
from inventory import products

def customer_report():
    total_customers=len(customers)
    print("Total Registered Customers:",total_customers)
def debt_report():
    total_debt=0
    for customer in customers:
        balance=customer["total_amount"]- customer["amount_paid"]
        total_debt += balance
    print("Total Outstanding debt:",total_debt)
def stock_report():
    total_stock=0
    for product in products:
        total_stock+=product["quantity"]
    print("Total Stock:",total_stock)
def report_menu():
  while True:

    print("\nREPORT MANAGEMENT ")
    print("1. Customer Report",customer_report)
    print("2. Stock Report",stock_report)
    print("3. Debt Report",debt_report)
    print("4. Exit")

    choice = input("Select an option: ")

    if choice == "1":
        customer_report()

    elif choice == "2":
        stock_report()

    elif choice == "3":
        debt_report()
    elif choice == "4":
        print("Exit")
        break

    else:
        print("Invalid option")
