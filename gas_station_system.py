"""
SUT Gas Station System
======================
A console app that runs a full gas-station complex: fuel, tire service,
oil change, car wash, a supermarket and a coffee shop. Each service has
its own menu, a cart, an invoice and cash or card payment (simulated).

Author: Ezzat Mohammed
"""
import time
import datetime


# ==============================================================================
# SHARED HELPERS
# ==============================================================================
def process_payment(total):
    """Ask for a payment method and take the payment.

    Returns (amount_paid, payment_method_info).
    Card payments are a simulation: no real payment is processed.
    """
    print("\n💳 Payment Options:")
    print("1. Cash")
    print("2. Visa / MasterCard")

    while True:  # repeat until a valid payment method is chosen
        pay_method = input("Select Payment Method (1 or 2): ").strip()

        if pay_method == "1":
            print("\n--- 💵 Cash Payment ---")
            while True:
                try:
                    cash_paid = float(input(f"Enter amount paid (Total: {total:.2f} EGP): "))
                except ValueError:
                    print("❌ Invalid input. Please enter a number.")
                    continue
                if cash_paid >= total:
                    change = cash_paid - total
                    print(f"✅ Payment Successful! Your Change: {change:.2f} EGP")
                    return cash_paid, "Cash"
                print(f"⚠️ Amount not enough! You still owe {total - cash_paid:.2f} EGP")

        elif pay_method == "2":
            print("\n--- 💳 Visa / MasterCard Payment ---")
            print("ℹ️  Demo only: no real payment is processed.")
            input("Cardholder Name: ")
            while True:
                card_number = input("Card Number (16 digits): ").replace(" ", "").strip()
                if len(card_number) == 16 and card_number.isdigit():
                    break
                print("❌ Invalid card number! Must be 16 digits.")

            print("\n🔄 Processing payment...")
            time.sleep(1.5)
            print("✅ Payment Successful via Visa/MasterCard!")
            print(f"💳 Charged to card ending in **** **** **** {card_number[-4:]}")
            return total, f"Card ****{card_number[-4:]}"

        else:
            print("❌ Invalid payment method selected. Try again.")


def print_invoice(items, total):
    """Print the boxed invoice. items is a list of (name, price)."""
    print("\n\n")
    print("╔" + "═" * 38 + "╗")
    print("║         🧾 OFFICIAL INVOICE          ║")
    print("╠" + "═" * 38 + "╣")
    for name, price in items:
        print(f"║ • {name:<20} {price:>10.2f} LE ║")
    print("╠" + "═" * 38 + "╣")
    print(f"║ 💰 TOTAL AMOUNT:      {total:>10.2f} LE  ║")
    print("╚" + "═" * 38 + "╝")


def browse_catalog(catalog, group_key):
    """Let the customer pick items from a catalog of groups.

    catalog[group]["items"] maps an item number to (name, price);
    group_key is the field holding each group's title.
    Returns (cart, total), where cart is a list of (name, price).
    """
    cart = []
    total = 0.0

    while True:
        print("\n--- Departments ---")
        for key, group in catalog.items():
            print(f"{key}. {group[group_key]}")
        print("0. Finish & Pay")

        group_choice = input("\nSelect department number: ").strip()
        if group_choice == "0":
            return cart, total
        if group_choice not in catalog:
            print("❌ Invalid department number.")
            continue

        group_name = catalog[group_choice][group_key]
        items_menu = catalog[group_choice]["items"]

        while True:
            print(f"\n--- {group_name} Items ---")
            for item_key, (name, price) in items_menu.items():
                print(f"{item_key}. {name:<20} : {price:.2f} EGP")
            print("0. Back to Departments")

            item_choice = input("\nSelect item number to add: ").strip()
            if item_choice == "0":
                break  # back to the departments menu
            if item_choice in items_menu:
                item_name, item_price = items_menu[item_choice]
                cart.append((item_name, item_price))
                total += item_price
                print(f"✅ Added {item_name} to cart.")
            else:
                print("❌ Invalid item number.")


# ==============================================================================
# SECTION 1: GASOLINE STATION
# ==============================================================================
def gasoline_section():
    print("\n" + "=" * 40)
    print("      ⛽ WELCOME TO THE SUT GASOLINE STATION      ")
    print("=" * 40)

    prices = {
        "1": ("Gasoline 80", 17.75),
        "2": ("Gasoline 92", 19.25),
        "3": ("Gasoline 95", 21.00),
        "4": ("Solar", 17.50),
    }

    # --- 1. Fuel type ---
    while True:
        print("\nSelect fuel type:")
        for key, (name, price) in prices.items():
            print(f"{key} - {name} ({price:.2f} EGP/L)")

        fuel_choice = input("Your choice: ").strip()
        if fuel_choice in prices:
            fuel_name, price_per_liter = prices[fuel_choice]
            break
        print("❌ Invalid fuel choice. Please try again.")

    # --- 2. Liters ---
    while True:
        try:
            liters = float(input("How many liters do you want? "))
        except ValueError:
            print("❌ Invalid input! Please enter a number.")
            continue
        if liters > 0:
            break
        print("❌ Liters must be more than 0.")

    total_price = liters * price_per_liter
    print(f"Total price : {total_price:.2f} EGP")

    # --- 3. Invoice and payment ---
    print_invoice([(f"{fuel_name} ({liters:g}L)", total_price)], total_price)
    amount_paid, payment_method_info = process_payment(total_price)
    print("✅ Transaction Complete.")

    # --- 4. Receipt ---
    print("\n" + "=" * 37)
    print("      SUT Gas Station Service      ")
    print("          Payment Receipt          ")
    print("=" * 37)
    print(f"Date        : {datetime.date.today()}")
    print(f"Fuel Type   : {fuel_name}")
    print(f"Liters      : {liters:g}")
    print(f"Price/Liter : {price_per_liter:.2f} EGP")
    print("-" * 37)
    print(f"Total Price : {total_price:.2f} EGP")
    print(f"Paid Via    : {payment_method_info}")
    print(f"Amount Paid : {amount_paid:.2f} EGP")
    if payment_method_info == "Cash" and amount_paid > total_price:
        print(f"Change      : {amount_paid - total_price:.2f} EGP")
    print("=" * 37)
    print("   Thank you for your business! 🚗⛽   ")
    print("=" * 37)
    input("\nPress Enter to return to Main Menu...")


# ==============================================================================
# SECTION 2: TIRE SERVICE
# ==============================================================================
def tire_section():
    tire_kinds = {
        "Michelin": 8350, "Hankook": 4500, "Pirelli": 7550, "Starmaxx": 3500,
        "Goodyear": 4650, "Atlas": 3750, "Continental": 5200, "Kumho": 4950,
        "Goodride": 3950, "Achilles": 3650, "Nexen": 3200, "Yokohama": 4800,
        "Crosswind": 3750, "Bridgestone": 5300, "Tigar": 4500, "Montreal": 4200,
        "Ling long": 4600, "Onyx": 2550, "Ceat": 2950, "Iris": 1650,
        "Nama": 1980, "Toyo tires": 2050, "Cooper": 1950, "Winda": 2100,
    }

    cart = []
    total = 0.0

    print("\n" + "=" * 40)
    print("===== 🚗 SUT Tire Service =====")
    print("=" * 40)
    customer_name = input("Enter customer name: ").strip()

    while True:
        print("\nChoose a service:😉")
        print("1. Tire repair (50 EGP)")
        print("2. Air supply (10 EGP)")
        print("3. Change tire")
        print("0. Finish order 😔")

        choice = input("Your choice: ").strip()

        if choice == "0":
            break

        elif choice == "1":
            cart.append("Tire repair - 50.00 EGP")
            total += 50
            print("✅ Tire repair added")

        elif choice == "2":
            try:
                pressure = int(input("Enter air pressure:👌 "))
            except ValueError:
                print("❌ Invalid number")
                continue
            if pressure < 15:
                print("⚠️ Low pressure")
            elif pressure > 50:
                print("⚠️ High pressure")
            cart.append("Air supply - 10.00 EGP")
            total += 10
            print("✅ Air supply added")

        elif choice == "3":
            print("\nAvailable tires:🥱")
            for tire, price in tire_kinds.items():
                print(f"{tire}: {price} EGP")

            wanted = input("\nChoose tire brand:😊 ").strip().lower()
            # match the brand whatever the letter case ("michelin" = "Michelin")
            tire = next((name for name in tire_kinds if name.lower() == wanted), None)
            if tire is None:
                print("❌ Tire not found")
                continue

            try:
                qty = int(input("Quantity: "))
            except ValueError:
                print("❌ Invalid quantity")
                continue
            if qty < 1:
                print("❌ Quantity must be at least 1")
                continue

            price = tire_kinds[tire] * qty
            if qty >= 4:  # 10% discount on 4 tires or more
                price -= price * 0.10
                print("🎉 10% discount applied!")

            cart.append(f"{tire} x{qty} = {price:.2f} EGP")
            total += price
            print("✅ Tire added")

        else:
            print("❌ Invalid choice")

    if total == 0:
        print("No services selected.")
        time.sleep(1)
        return

    print("\n" + "=" * 40)
    print(f"💰 Total Amount Due: {total:.2f} EGP")
    print("=" * 40)
    _, payment_method_info = process_payment(total)
    print("✅ Transaction Complete.")

    receipt = "\n🧾 SUT TIRE SERVICE RECEIPT\n"
    receipt += "=" * 35 + "\n"
    receipt += f"Customer: {customer_name}\n\n"
    for item in cart:
        receipt += item + "\n"
    receipt += "-" * 35 + "\n"
    receipt += f"TOTAL: {total:.2f} EGP\n"
    receipt += f"Paid Via: {payment_method_info}\n"
    receipt += "STATUS: PAID ✅\n"
    receipt += "Thank you for your visit!\n"
    receipt += "=" * 35
    print(receipt)
    input("\nPress Enter to return to Main Menu...")


# ==============================================================================
# SECTION 3: OIL CHANGE
# ==============================================================================
def oil_section():
    print("\n" + "=" * 40)
    print("Welcome to SUT Oil Change Service 😍 ")
    print("=" * 40)

    oil_inventory = {
        "1": {
            "type": "Mineral Oil",
            "brands": {
                "1": {"name": "Mobil Special", "price": 450.0},
                "2": {"name": "Shell Helix Red", "price": 480.0},
                "3": {"name": "Total Quartz 3000", "price": 460.0},
            },
        },
        "2": {
            "type": "Semi-Synthetic",
            "brands": {
                "1": {"name": "Mobil Super 2000", "price": 850.0},
                "2": {"name": "Shell Helix HX6", "price": 900.0},
                "3": {"name": "Castrol GTX", "price": 880.0},
            },
        },
        "3": {
            "type": "Fully Synthetic",
            "brands": {
                "1": {"name": "Mobil 1 ESP", "price": 2800.0},
                "2": {"name": "Shell Helix Ultra", "price": 2950.0},
                "3": {"name": "Valvoline SynPower", "price": 2700.0},
            },
        },
    }
    cart = []
    total = 0.0

    while True:
        print("\nOils Types:😉")
        for key, category in oil_inventory.items():
            print(f"{key}. {category['type']}")

        oil_type_key = input("Enter oil type number (1, 2, or 3) or '0' to finish :😊 ").strip()
        if oil_type_key == "0":
            break
        if oil_type_key not in oil_inventory:
            print("❌ Oil type not found! Please choose 1, 2, or 3.")
            continue

        category = oil_inventory[oil_type_key]
        print(f"\n{category['type']} Brands:")
        for key, brand in category["brands"].items():
            print(f"  {key}. {brand['name']} - {brand['price']:.2f} EGP")

        brand_key = input("Enter brand number (1, 2, or 3):👌 ").strip()
        if brand_key not in category["brands"]:
            print("❌ Brand not found! Please choose a valid brand number.")
            continue

        selected_brand = category["brands"][brand_key]
        cart.append(selected_brand)
        total += selected_brand["price"]
        print(f"\n✅ Added to cart: {selected_brand['name']}")
        print(f"💵 Price: {selected_brand['price']:.2f} EGP")
        print(f"📊 Current total: {total:.2f} EGP")

        more = input("Do you want to add more oil types? (yes/no):😎 ").strip().lower()
        if more not in ("yes", "y"):
            break

    if not cart:
        print("No items selected. Returning...")
        time.sleep(1)
        return

    print_invoice([(item["name"], item["price"]) for item in cart], total)
    _, payment_method_info = process_payment(total)
    print("✅ Transaction Complete.")

    receipt = "\n🧾 SUT Oil Change Service\n"
    receipt += "=" * 35 + "\n"
    for item in cart:
        receipt += f"{item['name']} - {item['price']:.2f} EGP\n"
    receipt += "-" * 35 + "\n"
    receipt += f"TOTAL: {total:.2f} EGP\n"
    receipt += f"Paid Via: {payment_method_info}\n"
    receipt += "STATUS: PAID ✅\n"
    receipt += "Thank you for your visit! Drive Safely! 🚗\n"
    receipt += "=" * 35
    print(receipt)
    input("\nPress Enter to return to Main Menu...")


# ==============================================================================
# SECTION 4: CAR WASH
# ==============================================================================
def car_wash_section():
    print("\n" + "=" * 40)
    print("      🚗 WELCOME TO SUT CAR WASH SERVICE      ")
    print("=" * 40)

    wash_types = {
        "1": ("Basic Wash", 50.0),
        "2": ("Deluxe Wash", 80.0),
        "3": ("Premium Wash", 120.0),
    }

    while True:
        print("\nSelect Car Wash Type:")
        for key, (name, price) in wash_types.items():
            print(f"{key} - {name} : {price:.2f} EGP")

        choice = input("Your choice: ").strip()
        if choice in wash_types:
            wash_name, wash_price = wash_types[choice]
            print(f"\nYou selected: {wash_name} - {wash_price:.2f} EGP")
            break
        print("❌ Invalid choice. Please select again.")

    amount_paid, payment_method_info = process_payment(wash_price)
    print("✅ Transaction Complete.")

    print("\n" + "=" * 37)
    print("      SUT Car Wash Service      ")
    print("          Payment Receipt       ")
    print("=" * 37)
    print(f"Date        : {datetime.date.today()}")
    print(f"Wash Type   : {wash_name}")
    print(f"Total Price : {wash_price:.2f} EGP")
    print(f"Payment     : {payment_method_info}")
    print(f"Amount Paid : {amount_paid:.2f} EGP")
    if payment_method_info == "Cash":
        print(f"Change      : {amount_paid - wash_price:.2f} EGP")
    print("=" * 37)
    print("   Thank you for your business! 🚗🧼   ")
    print("=" * 37)
    input("\nPress Enter to return to Main Menu...")


# ==============================================================================
# SECTION 5: SUPERMARKET
# ==============================================================================
def supermarket_section():
    inventory = {
        "1": {
            "department": "Drinks 🥤",
            "items": {
                "1": ("Small water", 6.00),
                "2": ("Large water", 10.00),
                "3": ("Pepsi can 250ml", 15.00),
                "4": ("Pepsi can 330ml", 17.00),
                "5": ("Pepsi bottle 1L", 33.00),
                "6": ("Pepsi bottle 2.5L", 37.00),
                "7": ("Juice", 12.00),
                "8": ("Redbull", 40.00),
                "9": ("Twist", 17.00),
                "10": ("Monster", 45.00),
            },
        },
        "2": {
            "department": "Snacks 🍿",
            "items": {
                "1": ("Cheetos normal", 10.00),
                "2": ("Cheetos spicy", 10.00),
                "3": ("Lays", 15.00),
                "4": ("Doritos", 10.00),
                "5": ("Pringles", 25.00),
                "6": ("Chipsy tomato", 10.00),
                "7": ("Popcorn", 8.00),
                "8": ("Bicrols", 10.00),
                "9": ("Crunchy", 10.00),
                "10": ("Tiger", 10.00),
            },
        },
        "3": {
            "department": "Sweets 🍬",
            "items": {
                "1": ("Chocolate", 25.00),
                "2": ("Cookies", 20.00),
                "3": ("Wafers", 10.00),
                "4": ("Fresh cake", 30.00),
                "5": ("Oreo", 20.00),
                "6": ("Candy", 5.00),
                "7": ("Gum", 3.00),
                "8": ("Lollipop", 5.00),
            },
        },
        "4": {
            "department": "Bakery 🥐",
            "items": {
                "1": ("Bread", 5.00),
                "2": ("Patie chocolate", 20.00),
                "3": ("Patie cheese", 15.00),
                "4": ("Croissant", 15.00),
                "5": ("Donut", 20.00),
                "6": ("Cinnamon roll", 22.00),
            },
        },
        "5": {
            "department": "Personal Care 🧴",
            "items": {
                "1": ("Shampoo", 120.00),
                "2": ("Conditioner", 100.00),
                "3": ("Body wash", 80.00),
                "4": ("Soap", 40.00),
                "5": ("Toothbrush", 30.00),
                "6": ("Toothpaste", 40.00),
                "7": ("Tissues", 50.00),
            },
        },
    }

    print("\n" + "=" * 40)
    print("      🛒 WELCOME TO THE SUPERMARKET      ")
    print("=" * 40)

    cart, total = browse_catalog(inventory, "department")
    if total == 0:
        print("No items bought.")
        time.sleep(1)
        return

    print("\n" + "=" * 40)
    print(f"💰  Total Amount Due: {total:.2f} EGP")
    print("=" * 40)
    _, payment_method_info = process_payment(total)
    print("✅ Transaction Complete.")

    print("\n\n" + "*" * 30)
    print("       SUT MARKET RECEIPT       ")
    print("*" * 30)
    for name, price in cart:
        print(f" {name} - {price:.2f} EGP")
    print("-" * 30)
    print(f"TOTAL: {total:.2f} EGP")
    print(f"Paid Via: {payment_method_info}")
    print("Status: PAID ✅")
    print("Thank you for shopping with us! 👋")
    print("*" * 30)
    input("\nPress Enter to return to Main Menu...")


# ==============================================================================
# SECTION 6: COFFEE SHOP
# ==============================================================================
def coffee_section():
    menu = {
        "1": {
            "category": "Hot Drinks ☕",
            "items": {
                "1": ("Espresso", 30),
                "2": ("Cappuccino", 40),
                "3": ("Latte", 45),
                "4": ("Americano", 35),
                "5": ("Turkish Coffee", 30),
                "6": ("French Coffee", 40),
                "7": ("Nescafe", 25),
                "8": ("Tea", 15),
                "9": ("Green Tea", 20),
                "10": ("Green Coffee", 30),
                "11": ("Hot Chocolate", 40),
            },
        },
        "2": {
            "category": "Cold Drinks 🥤",
            "items": {
                "1": ("Iced Coffee", 45),
                "2": ("Iced Latte", 50),
                "3": ("Ice Mocha", 55),
                "4": ("Fresh Lemon", 25),
                "5": ("Fresh Orange", 30),
                "6": ("Mango Juice", 30),
                "7": ("Strawberry Juice", 30),
                "8": ("Avocado Juice", 60),
                "9": ("Banana With Milk", 50),
                "10": ("Watermelon Smoothie", 45),
                "11": ("Blueberry Smoothie", 45),
                "12": ("Cocktail Juice", 50),
                "13": ("Water", 10),
            },
        },
        "3": {
            "category": "Add-ons ➕",
            "items": {
                "1": ("Extra Sugar", 0),
                "2": ("Milk", 5),
                "3": ("Extra Shot", 10),
                "4": ("Whipped Cream", 10),
                "5": ("Flavored Syrup", 10),
            },
        },
    }

    print("\n" + "=" * 40)
    print("      ☕ WELCOME TO SUT COFFEE SHOP ☕      ")
    print("=" * 40)

    cart, total = browse_catalog(menu, "category")
    if not cart:
        print("No items bought.")
        time.sleep(1)
        return

    print("\n" + "=" * 40)
    print(f"💰  Total Amount Due: {total:.2f} EGP")
    print("=" * 40)
    if total > 0:
        _, payment_method_info = process_payment(total)
    else:  # only free add-ons in the cart: nothing to pay
        payment_method_info = "Free"
    print("✅ Transaction Complete.")

    print("\n\n" + "*" * 30)
    print("       SUT COFFEE RECEIPT       ")
    print("*" * 30)
    for name, price in cart:
        print(f" {name} - {price:.2f} EGP")
    print("-" * 30)
    print(f"TOTAL: {total:.2f} EGP")
    print(f"Paid Via: {payment_method_info}")
    print("Status: PAID ✅")
    print("Thank you for visiting us! 👋")
    print("*" * 30)
    input("\nPress Enter to return to Main Menu...")


# ==============================================================================
# MAIN MENU
# ==============================================================================
def main():
    sections = {
        "1": gasoline_section,
        "2": tire_section,
        "3": oil_section,
        "4": car_wash_section,
        "5": supermarket_section,
        "6": coffee_section,
    }

    while True:
        print("\n\n")
        print("╔══════════════════════════════════════════════╗")
        print("║      🚀 SUT GASOLINE STATION SYSTEM 🚀       ║")
        print("╠══════════════════════════════════════════════╣")
        print("║ Please Select a Department:                  ║")
        print("║                                              ║")
        print("║  [1] ⛽ Gasoline Station (Fuel)              ║")
        print("║  [2] 🛞  Tire Service                         ║")
        print("║  [3] 🛢️  Oil Change Service                   ║")
        print("║  [4] 🚗 Car Wash Service                     ║")
        print("║  [5] 🛒 Supermarket                          ║")
        print("║  [6] ☕ Coffee Shop                          ║")
        print("║  [0] ❌ Exit System                          ║")
        print("╚══════════════════════════════════════════════╝")

        choice = input("Enter your choice (0-6): ").strip()

        if choice == "0":
            print("Thank you for using SUT Gasoline Station System. Goodbye! 👋")
            break
        if choice in sections:
            sections[choice]()
        else:
            print("❌ Invalid Choice! Please select from 1 to 6, or 0 to exit.")
            time.sleep(1.5)


if __name__ == "__main__":
    main()
