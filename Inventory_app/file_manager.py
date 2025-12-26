import json
from product import Product


class FileManager:
    def __init__(self, filename="inventory_data.json"):
        self.filename = filename

    def save(self, inventory):
        try:
            with open(self.filename, "w") as file:
                json.dump(inventory.to_list(), file, indent=4)
            print("💾 Inventory saved successfully.")
        except Exception as e:
            print("❌ Error saving data:", e)

    def load(self, inventory):
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)

            for item in data:
                product = Product(
                    item["id"],
                    item["name"],
                    item["price"],
                    item["quantity"]
                )
                inventory.add_product(product)

            print("📂 Inventory loaded successfully.")

        except FileNotFoundError:
            print("📁 No existing data file found. Starting fresh.")
        except Exception as e:
            print("❌ Error loading data:", e)
