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
    product_id= int(input("Enter product id:"))
    products = {
            "id": product_id}
    for product in products:
        total= product["total_amount"] * product["amount_paid"]
        if product["id"] == id:
            print("Name:",product["name"])
            print("Item:", product["item"])
            print("Balance",total)
            print("...............")
            return
            
        print("product not found.")
def delete_product(products):
    product_id= input("Enter product  id:")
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
            product["amount_paid"] += payment
            print("Payment Accepted")
            return
        print("Products not found")
def sell_product(products, product_id, quantity):

    for product in products:

        if product["id"] == product_id:

            if quantity <= 0:
                print("Invalid quantity.")

            elif quantity > product["quantity"]:
                print("Insufficient stock.Rejected!!!!!")

            else:
                product["quantity"] -= quantity

                print("Sale successful!")
                print("Remaining stock:", product["quantity"])

            return
    print("Product not found.")
def inventory_menu():
 while True:

    print("\n INVENTORY MANAGEMENT ")
    print("1. Add Products",add_new_products)
    print("2. View Products",view_products)
    print("3. Update Products record",update_payment)
    print("4. Delete Products record",delete_product)
    print("5. Search for a Products",search_products)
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
