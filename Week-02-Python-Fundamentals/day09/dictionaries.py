customer1={
    "name": "Emeka",
    "product": "Blender",
    "total_amount": 66000,
    "amount_paid":30000
}
#updated the dictionary amount_paid price i can do that, why ? cause the key is associated with an exixting key
customer1["amount_paid"] = 40000

balance = customer1["total_amount"] - customer1 ["amount_paid"]
print (customer1 ["amount_paid"]) #We access dictionaries using their key 
print("Customer 1:",customer1["name"])
print(customer1["product"]) 
print("Outstanding balance:", balance)

#List example we access list using positions
products = ["Blender", "Kettle", "Cooler"]

print(products[2])

product={
    "Product name":"Blender",
    "Price": 2500,
    "Stock":5,
    "Categories": "Electronics"
    }
print(product["Product name"])
print(product["Stock"])
product["Stock"]= 8 #My shop receives three additional blenders
print(product["Stock"])

customer2={
    "name":"John",
    "product":"Kettle",
    "total amount":40000,
    "amount paid": 15000
}
balance=customer2["total amount"] - customer2["amount paid"]
print("Customer 2:",customer2["name"])
print(customer2["product"]) 
print("Outstanding balance:", balance)