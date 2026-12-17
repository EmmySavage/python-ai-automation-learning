products=[]
products = [
    {
        "id": 1,
        "name": "Blender",
        "price": 22000,
        "quantity": 5
    },
    {
        "id": 2,
        "name": "Kettle",
        "price": 15000,
        "quantity": 10
    },
    {
        "id": 3,
        "name": "Cooler",
        "price": 25000,
        "quantity": 8
    },
    {
            "id": 4,
            "name": "Grater",
            "price": 22000,
            "quantity": 5
    }
]


def add_new_products(products):
    product_id=int(input("Enter product id:")),
    name=input("Enter product name:"),
    price=int(input("Enter price:")),
    quantity=int(input("Enter quantity:"))

    product= {
        "id":product_id,
        "name":name,
        "price":price,
        "quantity":quantity
    }
    products.append(product)
    print(products)
def view_products(products):
    for product in products:
        total= product["price"] * product["quantity"]

        print("Name:",product["name"])
        print("Price:", product["price"])
        print("Quantity:", product["quantity"])
        print("Balance",total)
        print("...............")
def search_products(products):
    product_id = int(input("Enter product ID:"))

    for product in products:
        if product["id"] == product_id:
            total = product["price"] * product["quantity"]

            print("Product found!")
            print("Name:", product["name"])
            print("Price:", product["price"])
            print("Quantity:", product["quantity"])
            print("Total inventory value:", total)
            print("...............")
            return

    print("Product not found.")

def delete_product(products):
    product_id= int(input("Enter product  id:"))
    product = {
            "id": product_id}
    for product in products:

        if product["id"] == product_id:

            products.remove(product)

            print("product removed!")
            return
    print("product not found.")
def update_payment(products):
    product_id=int(input("Enter product id:"))
    payment=int(input("Enter product payment:"))
    product= {
    "id":product_id,
    "payment":payment
    }
    for product in products:
        if product["id"]==product_id:
            product["price"] += payment
            print("Payment Accepted")
            return
    print("Products not found")

def sell_product(products):
    product_id = int(input("Enter product ID: "))

    for product in products:
        if product["id"] == product_id:
            quantity = int(input("Enter quantity to sell: "))
            if quantity <= 0:
                print("Invalid quantity.")
            elif quantity > product["quantity"]:
                print("Insufficient stock. Sale rejected!")
            else:
                product["quantity"] -= quantity
                print("Sale successful!")
                print("Product:", product["name"])
                print("Quantity sold:", quantity)
                print("Remaining stock:", product["quantity"])
            return

    print("Product not found.")
def inventory_menu():
 while True:

    print("\n INVENTORY MANAGEMENT ")
    print("1. Add Products")
    print("2. View Products")
    print("3. Update Products record")
    print("4. Delete Products record")
    print("5. Search for a Products")
    print("6. Exit")

    choice = input("Select an option: ")

    if choice == "1":
        add_new_products(products)

    elif choice == "2":
        view_products(products)

    elif choice == "3":
        update_payment(products)
    elif choice == "4":
        delete_product(products)
    elif choice == "5":
        search_products(products)
    elif choice == "6":
        print("Exit")
        break

    else:
        print("Invalid option")
