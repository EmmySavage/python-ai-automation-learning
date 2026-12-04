shop_name = "Emmy Stores" #Global variable
def display_shop():
    message = "Welcome to our shop" #Local variable
    print(shop_name)
    print(message)

display_shop()

def calculate_balance(total_amount,amount_paid):
    balance=total_amount - amount_paid
    return balance
customer_balance=calculate_balance(60000,40000)
print("Customer Balance is:",customer_balance)