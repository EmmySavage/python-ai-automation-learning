customers=[
    {"name":"emeka","balance":5000},
    {"name":"jerry","balance":6000},
    {"name":"iyanu","balance":5500},
    {"name":"emeka","balance":6500}
]
customers.remove({"name":"emeka","balance":5000})
print (customers)
for customer in customers:
    if customer ["name"]  == "emeka":
        customers.remove(customer)
print(customers)
customers=[
    {"name":"emeka","balance":5000},
    {"name":"jerry","balance":6000},
    {"name":"emeka","balance":6500}
]
updated_customers =[]
for customer in customers:
    if customer["name"] != "jerry": #notice the != this checks to see and make sure the record is not equal to >>> 
        updated_customers.append(customer)
customers = updated_customers
print("Remaining customers are:",customers)
products = [
    {"name": "Blender", "stock": 5},
    {"name": "kettle", "stock": 8},
    {"name": "Cooler", "stock": 3}
]
updated_products= []
for product in products:
    if product ["name"] != "kettle":
        updated_products.append(product)
        
products = updated_products

print("Remaining products are:",products)

students = [
    {"name": "Emeka", "balance": 5000},
    {"name": "John", "balance": 0},
    {"name": "Ayo", "balance": 3000},
    {"name": "Tobi", "balance": 2000}
]
updated_students = []
for student in students:
    if student ["name"] != "John":
        updated_students.append(student)
students=updated_students
print("Remaining students are:",students)