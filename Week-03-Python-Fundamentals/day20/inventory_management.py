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
    }
]

def view_products(products):
    for product in products:
        print("Product:", product["name"])
        print("Price:", product["price"])
        print("Stock:", product["quantity"])
        print("----------------")
view_products(products)
def add_product(products,name,price,quantity):

    product = {
        "id":len(products)+1,
        "name":name,
        "price":price,
        "quantity":quantity
    }

    products.append(product)

    print("Product added successfully!")
add_product(products,"jar",25000,7)
print (products)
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
sell_product(products, 2, 15)
def product_search(products,product_id):
    for product in products:
        if product["id"] == product_id:
            print(product)
        else:
            print("product not found")
        return
product_search(products,1)
def delete_product(products, product_id):

    for product in products:

        if product["id"] == product_id:

            products.remove(product)

            print("Products removed!")
            return

    print("Customer not found.")
delete_product(products,2)
print(products)
def calculate_total_value(products):
    total_value=0
    for product in products:
        total_value=product["price"] * product["quantity"]
        total_value  += total_value
    return total_value
print(calculate_total_value(products))