def calculate_sales(sales):
    total = 0
    for sale in sales:
        total = total + sale
    return total
morning_sales = [1000, 2000, 3000]
evening_sales = [4000, 5000, 1000]

morning_total = calculate_sales(morning_sales)
evening_total = calculate_sales(evening_sales)

print("Morning sales:", morning_total)
print("Evening sales:", evening_total)

def calculate_expenses(barbings):
    total=0
    for barbing in barbings:
        total=total+barbing
    return total
barbing_expenses_morning=[5000,8400,2000,5000]
barbing_expenses_evening=[5000,8400,2000,7000]

morning_total = calculate_expenses(barbing_expenses_morning)
evening_total = calculate_expenses(barbing_expenses_evening)


print("Morning sales barbing:", morning_total)
print("Evening sales: barbing", evening_total) 


expenses=[
    {"name":"Transportation","amount":7000},
    {"name":"Electricity","amount":3000},
    {"name":"Packaging","amount":2000},
    {"name":"Barbing","amount":4000},
]
def calculate_expenses(records):
    total=0
    for expense in records:
        total=total+expense["amount"]
    return total
total_expenses=calculate_expenses(expenses)
print("Total Business Expenses:#",total_expenses)