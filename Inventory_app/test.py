# from inventory import Inventory
# from product import Product

# inv = Inventory()

# p1 = Product(1, "Laptop", 1200, 5)
# p2 = Product(2, "Mouse", 20, 50)

# inv.add_product(p1)
# inv.add_product(p2)

# inv.show_all_products()

# inv.delete_product(1)
# inv.show_all_products()
from inventory import Inventory
from product import Product

inv = Inventory()

inv.add_product(Product(1, "Mouse", 20, 50))
inv.add_product(Product(2, "Mouse", 25, 30))
inv.add_product(Product(3, "Keyboard", 100, 10))

inv.show_all_products()

inv.delete_product_by_name("Mouse")

inv.show_all_products()
