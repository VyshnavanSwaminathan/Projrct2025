from inventory import Inventory
from product import Product
from file_manager import FileManager


class InventoryApp:
    def __init__(self):
        self.inventory = Inventory()
        self.file_manager = FileManager()
        self.file_manager.load(self.inventory)

    def show_menu(self):
        print("\n====== Inventory Management System ======")
        print("1. Add Product")
        print("2. Delete Product by ID")
        print("3. Delete Product by Name")
        print("4. Search Product")
        print("5. View All Products")
        print("6. Update Stock")
        print("7. Exit")

    def add_product(self):
        try:
            pid = int(input("Enter Product ID: "))
            name = input("Enter Product Name: ")
            price = float(input("Enter Price: "))
            qty = int(input("Enter Quantity: "))

            product = Product(pid, name, price, qty)
            if self.inventory.add_product(product):
                self.file_manager.save(self.inventory)

        except ValueError:
            print("❌ Invalid input.")

    def delete_by_id(self):
        try:
            pid = int(input("Enter Product ID: "))
            if self.inventory.delete_product(pid):
                self.file_manager.save(self.inventory)
        except ValueError:
            print("❌ Invalid ID.")

    def delete_by_name(self):
        name = input("Enter Product Name: ")
        if self.inventory.delete_product_by_name(name):
            self.file_manager.save(self.inventory)

    def search_product(self):
        choice = input("Search by (1) ID or (2) Name: ")

        if choice == "1":
            try:
                pid = int(input("Enter Product ID: "))
                product = self.inventory.search_by_id(pid)
                if product:
                    product.display()
                else:
                    print("❌ Product not found.")
            except ValueError:
                print("❌ Invalid ID.")

        elif choice == "2":
            name = input("Enter Product Name: ")
            results = self.inventory.search_by_name(name)
            if results:
                for product in results:
                    product.display()
            else:
                print("❌ No products found.")

        else:
            print("❌ Invalid choice.")

    def update_stock(self):
        try:
            pid = int(input("Enter Product ID: "))
            amount = int(input("Enter stock change (+/-): "))
            if self.inventory.update_stock(pid, amount):
                self.file_manager.save(self.inventory)
        except ValueError:
            print("❌ Invalid input.")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Enter choice: ")

            if choice == "1":
                self.add_product()
            elif choice == "2":
                self.delete_by_id()
            elif choice == "3":
                self.delete_by_name()
            elif choice == "4":
                self.search_product()
            elif choice == "5":
                self.inventory.show_all_products()
            elif choice == "6":
                self.update_stock()
            elif choice == "7":
                print("👋 Exiting application.")
                break
            else:
                print("❌ Invalid option.")


if __name__ == "__main__":
    app = InventoryApp()
    app.run()

