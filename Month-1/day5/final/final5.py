import json

FILENAME = "products.json"
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        print(f"Product: {self.name}\nPrice: {self.price}\n")

while True:
    print("1. Add Product\n2. View Products\n3. Exit")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid Choice! please enter 1, 2, 3")
        continue
    
    if choice == 1:
        name = input("Enter product name: ")
        while True:
            try:
                price = float(input("Enter product price: "))
                if price < 0:
                    print("Price cannot be negative")
                else:
                    break
            except ValueError:
                print("Please enter valid price in numaric number")

        product = Product(name, price)

        product_dict = {
            "name":product.name,
            "price":product.price
        }

        product_list = []

        try:
            with open(FILENAME, "r") as file:
                product_list = json.load(file)
        except FileNotFoundError:
            product_list = []
        except json.JSONDecodeError:
            product_list = []

        product_list.append(product_dict)

        with open(FILENAME, "w") as file:
            json.dump(product_list, file, indent=1)

        print("Product saved successfully.")

    elif choice == 2:
        try:
            with open(FILENAME, "r") as file:
                product_list = json.load(file)

            if not product_list:
                print("No products saved yet.")
            else:
                print("\nProduct Details:")
                print("----------------")

                for prod in product_list:
                    item = Product(prod["name"], prod["price"])
                    item.display() 
        except (FileNotFoundError, json.JSONDecodeError):
            print("No Saved products file found")
    elif choice == 3:
        print("Program Finshed")
        break
    else:
        print("Invalid Choice! plese enter 1, 2, or 3.")






