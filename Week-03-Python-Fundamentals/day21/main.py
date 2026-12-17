from  customers import customer_menu
from inventory import inventory_menu
from reports import report_menu
def main():

    while True:

        print("\nSMALL BUSINESS ASSISTANT")
        print("1. Customer Management")
        print("2. Inventory Management")
        print("3. Business Reports")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            customer_menu()

        elif choice == "2":
            inventory_menu()

        elif choice == "3":
            report_menu()

        elif choice == "4":
            print("Exiting system...")
            break

        else:
            print("Invalid choice.")

if __name__=="__main__":
    main()