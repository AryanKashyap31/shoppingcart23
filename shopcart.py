class ShoppingCart:
    products = {
    'rice': 50,
    'wheat': 40,
    'milk': 30,
    'bread': 25,
    'eggs': 100,
    'oil': 20,
    'sugar': 35
    }

    prices = {
    'rice': 60,
    'wheat': 45,
    'milk': 25,
    'bread': 30,
    'eggs': 6,
    'oil': 150,
    'sugar': 40
    }


    def __init__(self):
        self.cart=[]

    def add_items(self, name, quantity):
        if name not in ShoppingCart.products:
            raise Exception(f"Cannot add product: {name}")

        if quantity > ShoppingCart.products[name]:
            raise Exception("Product out of stock")

        item = {
            'name':name,
            'quantity':quantity,
            'price':ShoppingCart.prices[name]
        }

        self.cart.append(item)
        ShoppingCart.products[name]-=quantity

    def remove_item(self, name):
        for item in self.cart:
            if item['name']==name:
                # restore stock
                ShoppingCart.products[name]+=item['quantity']
                self.cart.remove(item)
                print(f"{name} removed from cart")
                return

        print(f"{name} not in cart")

    def show_cart(self):
        total=0
        for item in self.cart:
            cost=item['quantity']*item['price']
            total+=cost
            print(f"{item['name']}x{item['quantity']} = {cost}")
        print("Total Bill:", total)


cart=ShoppingCart()

cart.add_items('rice', 5)
cart.add_items('milk', 2)
cart.add_items('eggs', 12)
#cart.add_items('chocolate', 2)
#cart.add_items('rice', 60)


cart.show_cart()

print("\nRemoving milk.")
cart.remove_item('milk')
cart.show_cart()
