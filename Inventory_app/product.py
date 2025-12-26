class Product:
    def __init__(self, product_id, name, price, quantity):
        self.__product_id = product_id   # Encapsulation
        self.__name = name
        self.__price = price
        self.__quantity = quantity

    # Getters
    def get_id(self):
        return self.__product_id

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    # Business Logic
    def update_stock(self, amount):
        self.__quantity += amount

    def to_dict(self):
        return {
            "id": self.__product_id,
            "name": self.__name,
            "price": self.__price,
            "quantity": self.__quantity
        }

    def display(self):
        print(f"ID: {self.__product_id} | "
              f"Name: {self.__name} | "
              f"Price: {self.__price} | "
              f"Qty: {self.__quantity}")

