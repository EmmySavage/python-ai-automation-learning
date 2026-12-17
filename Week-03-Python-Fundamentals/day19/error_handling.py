
total_amount = 10000

try:
    payment = int(input("Enter payment: "))

    if payment <= 0:
        print("Payment must be greater than zero.")

    elif payment > total_amount:
        print("Payment exceeds outstanding amount.")

    else:
        print("Payment accepted.")
    
except ValueError:
    print("Enter numbers only.")
def get_amount():

    try:
        amount = int(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be positive.")
            return None
        return amount

    except ValueError:
        print("Invalid amount.")
        return None
    
payment = get_amount()
if payment is not None:
    print("Accepted:", payment)

customers=[]
customer_id=input("Enter your id:")
name=input("Enter your name:")
item=input("Enter your Item:")
try:
    total_amount=int(input("Enter your total amount:"))
    amount_paid=int(input("Enter your Amount paid:"))
    balance=total_amount-amount_paid

    if amount_paid <=0:
        print("Payment must be greater than zero.",balance)
    elif amount_paid > total_amount:
        print("Payment exceeds outstanding amount.",balance)
    else:
        print("Payment accepted.")

except ValueError:
    print("Enter numbers only.")