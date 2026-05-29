class EnterpriseBackendCore:
    def __init__(self):
        self.users = {}
        self.products = {}
        self.orders = {}

    def add_user(self, user_id, username, password):
        self.users[user_id] = {'username': username, 'password': password}

    def add_product(self, product_id, product_name, price):
        self.products[product_id] = {'product_name': product_name, 'price': price}

    def place_order(self, order_id, user_id, product_id, quantity):
        if user_id in self.users and product_id in self.products:
            self.orders[order_id] = {'user_id': user_id, 'product_id': product_id, 'quantity': quantity}

    def get_user_orders(self, user_id):
        user_orders = []
        for order_id, order in self.orders.items():
            if order['user_id'] == user_id:
                user_orders.append(order)
        return user_orders

    def get_product_orders(self, product_id):
        product_orders = []
        for order_id, order in self.orders.items():
            if order['product_id'] == product_id:
                product_orders.append(order)
        return product_orders

    def update_order_status(self, order_id, status):
        if order_id in self.orders:
            self.orders[order_id]['status'] = status

    def delete_order(self, order_id):
        if order_id in self.orders:
            del self.orders[order_id]

class UserController:
    def __init__(self, backend_core):
        self.backend_core = backend_core

    def register_user(self, username, password):
        user_id = len(self.backend_core.users) + 1
        self.backend_core.add_user(user_id, username, password)
        return user_id

    def login_user(self, username, password):
        for user_id, user in self.backend_core.users.items():
            if user['username'] == username and user['password'] == password:
                return user_id
        return None

class ProductController:
    def __init__(self, backend_core):
        self.backend_core = backend_core

    def add_product(self, product_name, price):
        product_id = len(self.backend_core.products) + 1
        self.backend_core.add_product(product_id, product_name, price)
        return product_id

    def get_product(self, product_id):
        return self.backend_core.products.get(product_id)

class OrderController:
    def __init__(self, backend_core):
        self.backend_core = backend_core

    def place_order(self, user_id, product_id, quantity):
        order_id = len(self.backend_core.orders) + 1
        self.backend_core.place_order(order_id, user_id, product_id, quantity)
        return order_id

    def get_order(self, order_id):
        return self.backend_core.orders.get(order_id)

backend_core = EnterpriseBackendCore()
user_controller = UserController(backend_core)
product_controller = ProductController(backend_core)
order_controller = OrderController(backend_core)

user_id = user_controller.register_user('john_doe', 'password123')
product_id = product_controller.add_product('iPhone 13', 999.99)
order_id = order_controller.place_order(user_id, product_id, 2)

print(user_id)
print(product_id)
print(order_id)