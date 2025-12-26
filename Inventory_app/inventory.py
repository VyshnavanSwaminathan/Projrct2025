from product import Product


class Inventory:
    def __init__(self):
        self.__products = []  # Composition

    def add_product(self, product):
        # Prevent duplicate IDs
        if self.search_by_id(product.get_id()):
            print("❌ Product with this ID already exists.")
            return False

        self.__products.append(product)
        print("✅ Product added successfully.")
        return True

    def delete_product(self, product_id):
        product = self.search_by_id(product_id)
        if product:
            self.__products.remove(product)
            print("✅ Product deleted.")
            return True

        print("❌ Product not found.")
        return False
    
    def delete_product_by_name(self, name):
        matches = self.search_by_name(name)

        if not matches:
            print("❌ No product found with that name.")
            return False

        if len(matches) == 1:
            self.__products.remove(matches[0])
            print("✅ Product deleted successfully.")
            return True

        # Multiple products with same name
        print("\nMultiple products found:")
        for idx, product in enumerate(matches, start=1):
            print(f"{idx}. ", end="")
            product.display()

        try:
            choice = int(input("Select product number to delete: "))
            if 1 <= choice <= len(matches):
                self.__products.remove(matches[choice - 1])
                print("✅ Product deleted successfully.")
                return True
            else:
                print("❌ Invalid choice.")
        except ValueError:
            print("❌ Please enter a valid number.")

        return False


    def search_by_id(self, product_id):
        for product in self.__products:
            if product.get_id() == product_id:
                return product
        return None

    def search_by_name(self, name):
        results = []
        for product in self.__products:
            if name.lower() in product.get_name().lower():
                results.append(product)
        return results

    def show_all_products(self):
        if not self.__products:
            print("📦 Inventory is empty.")
            return

        print("\n--- Inventory Products ---")
        for product in self.__products:
            product.display()

    def to_list(self):
        return [product.to_dict() for product in self.__products]
    
    def update_stock(self, pid, amount): 
       product = self.search_by_id(pid)
       if product:
           product.update_stock(amount)
           print("✅ Stock updated.")
           return True
       return False 