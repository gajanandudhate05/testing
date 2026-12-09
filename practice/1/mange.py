
import threading

# Create Order class
class Order:
    def __init__(self, order_id, product, quantity, stock):
        self.order_id = order_id
        self.product = product
        self.quantity = quantity
        self.stock = stock

    # Place order
    def place_order(self):
        print("\n--- Order Processing ---")
        print("Order ID:", self.order_id)
        print("Product:", self.product)
        print("Quantity:", self.quantity)

        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        if self.quantity > self.stock:
            raise ValueError("Insufficient stock")

        print("Order placed successfully")

    # Update stock
    def update_stock(self):
        self.stock = self.stock - self.quantity
        print("\nStock Updated Successfully")
        print("Remaining Stock:", self.stock)

    # Display order
    def display_order(self):
        print("\n--- Order Details ---")
        print("Order ID:", self.order_id)
        print("Product Name:", self.product)
        print("Quantity:", self.quantity)
        print("Available Stock:", self.stock)


# Order Processing Thread
def process_order(order):
    order.place_order()


# Stock Update Thread
def stock_update(order):
    order.update_stock()


try:
    # Accept user details
    oid = input("Enter Order ID: ")

    if not oid.isdigit():
        raise ValueError("Invalid Order ID")

    product = input("Enter Product Name: ")

    if product.strip() == "":
        raise ValueError("Product name cannot be empty")

    quantity = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    if quantity > stock:
        raise ValueError("Ordered quantity greater than available stock")

    # Create object
    o1 = Order(oid, product, quantity, stock)

    # Create threads
    t1 = threading.Thread(target=process_order, args=(o1,))
    t2 = threading.Thread(target=stock_update, args=(o1,))

    # Start order processing
    t1.start()
    t1.join()

    # Update stock after successful order
    t2.start()
    t2.join()

    # Display updated order
    o1.display_order()

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Something went wrong:", e)
