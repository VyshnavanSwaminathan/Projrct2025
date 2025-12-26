from inventory import Inventory
from product import Product
from file_manager import FileManager

inv = Inventory()
fm = FileManager()

inv.add_product(Product(1, "Laptop", 1200, 5))
inv.add_product(Product(2, "Mouse", 25, 50))

fm.save(inv)

# New inventory instance
# new_inv = Inventory()
# 

inv.show_all_products()
inv.delete_product_by_name("Mouse")
fm.load(inv)
inv.show_all_products()
# new_inv = Inventory()
# fm.load(inv)

# new_inv.show_all_products()