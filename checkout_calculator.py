
store_name ="Crow Mart" # initialize variable with store name

print ( f"welcome to {store_name}!")

tax_rate = 0.08 # initialize variable with tax rate
price =1000
tax_amount = price * tax_rate
total_price = price + tax_amount

print (f"Tax amount: ${tax_amount:.2f}")
print (f"Total price: ${total_price:.2f}")
print (tax_rate)

free_bag_limit = 5 # initialize variable with free bag limit
print (free_bag_limit)

is_store_open = True # initialize variable with store opening status

if is_store_open:
    print("The store is open.")

else:
    print("The store is closed.")

first_name = input("Enter your first name: ") # initialize variable with first nameprint(f"Hello, {first_name}!")
print(f"Hello, {first_name}!")

item_price = float(input("Enter the price of the item: ")) # initialize variable with item price
print(f"The price of the item is: ${item_price:.2f}")

quantity = int(input("Enter the quantity of the item: ")) # initialize variable with item quantity
print(f"The quantity of the item is: {quantity}")

member_status = input("Are you a loyalty member? (yes/no): ") # initialize variable with membership status
if member_status.lower() == "yes":
    print("thank you for being a loyalty member! You are eligible for a discount.")

else:
    print("you are not a loyalty member. consider joining our loyalty program for exclusive discounts.")

gets_free_bag = quantity >= free_bag_limit # initialize variable with free bag eligibility
if gets_free_bag:
    print("Congratulations! You are eligible for a free bag.")
else:
    print("You are not eligible for a free bag. Purchase more items to receive a free bag.")

is_member = member_status.lower() == "yes" # initialize variable with membership status as boolean
if is_member:
    discount_rate = 0.1 # initialize variable with discount rate for members
    discount_amount = item_price * quantity * discount_rate
    total_price_after_discount = (item_price * quantity) - discount_amount
    print(f"Discount amount: ${discount_amount:.2f}")
    print(f"Total price after discount: ${total_price_after_discount:.2f}")
else:
    total_price_after_discount = item_price * quantity
    print(f"Total price: ${total_price_after_discount:.2f}")

gets_discount = is_member and quantity >= free_bag_limit # initialize variable with discount eligibility
if gets_discount:
    print("You are eligible for a discount and a free bag!")
elif is_member:
    print("You are eligible for a discount but not a free bag.")
elif quantity >= free_bag_limit:
    print("You are eligible for a free bag but not a discount.")
else:
    print("You are not eligible for a discount or a free bag.")
    
   


final_total = total_price_after_discount - (5.0 * gets_discount)

print("\n===== CUSTOMER RECEIPT =====")
print("Store:", store_name)
print("Customer:", first_name)
print("Final Total: $", round(final_total, 2))
print("Free Bag:", gets_free_bag)
print("Discount Applied:", gets_discount)




cash_tendered = float(input("Enter cash payment: "))

is_payment_enough = cash_tendered >= round(final_total, 2)

change_due = cash_tendered - round(final_total, 2)

print("\n===== PAYMENT SUMMARY =====")
print("Payment Enough:", is_payment_enough)
print("Change Due: $", round(change_due, 2))



starting_stock = 50

remaining_stock = starting_stock - quantity

needs_restock = remaining_stock < 10 or remaining_stock == 0

ready_for_next_customer = is_store_open and remaining_stock > 0

print("\n===== MANAGER SUMMARY =====")
print("Remaining Stock:", remaining_stock)
print("Needs Restock:", needs_restock)
print("Ready for Next Customer:", ready_for_next_customer)



class Restaurant:

    def __init__(self):
        self.menu_items = []
        self.book_table = {}
        self.customer_orders = []

   
    def add_item_to_menu(self, item):
        self.menu_items.append(item)

    # Book tables
    def book_tables(self, table_number, customer_name):
        self.book_table[table_number] = customer_name

    # Take customer orders
    def customer_order(self, customer_name, order):
        self.customer_orders.append({
            "customer": customer_name,
            "order": order
        })


class Inventory:

    def __init__(self):
        self.items = {}

    # Add a new item
    def add_item(self, item_id, item_name, stock_count, price):
        self.items[item_id] = {
            "item_name": item_name,
            "stock_count": stock_count,
            "price": price
        }

    # Update an existing item
    def update_item(self, item_id, item_name=None, stock_count=None, price=None):

        if item_id in self.items:

            if item_name is not None:
                self.items[item_id]["item_name"] = item_name

            if stock_count is not None:
                self.items[item_id]["stock_count"] = stock_count

            if price is not None:
                self.items[item_id]["price"] = price

        else:
            print("Item not found.")

    # Check item details
    def check_item_details(self, item_id):

        if item_id in self.items:
            return self.items[item_id]

        else:
            return "Item not found."



my_inventory = Inventory()

# Add items
my_inventory.add_item(101, "Laptop", 10, 50000)
my_inventory.add_item(102, "Mouse", 20, 1500)
my_inventory.add_item(103, "Keyboard", 15, 2500)

# Update an item
my_inventory.update_item(101, stock_count=8)

# Check item details
print(my_inventory.check_item_details(101))

print(my_inventory.items)











