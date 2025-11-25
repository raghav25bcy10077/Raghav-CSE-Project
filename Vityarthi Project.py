import sys

# --- Constants ---
# Use a dictionary to define configuration settings (e.g., Tax Rate)
CONFIG = {
    "TAX_RATE": 0.07,  # 7% tax rate
}

# --- Global Data Structure ---
# Initialize a list to hold all purchased items. 
# Each item record will be stored as a tuple inside this list.
cart_items = []

def get_item_input():
    """
    Prompts the user for item details (Name, Price, Quantity).
    Uses a Dictionary for temporary storage and validation.
    """
    print("\n--- Enter Item Details (Type 'done' for Name to finish) ---")

    # 1. Input (String)
    item_name = input("Enter Item Name: ").strip()

    # If the user types 'done', exit the input loop
    if item_name.lower() == 'done':
        return None

    # Temporary Dictionary for item data
    item_data = {"name": item_name}

    # 2. Input Price
    while True:
        try:
            price_str = input("Enter Price per unit: ")
            item_price = float(price_str)
            
            # 3. If/Else condition for validation
            if item_price <= 0:
                print("Error: Price must be a positive number.")
                continue
            item_data["price"] = item_price
            break
        except ValueError:
            print("Error: Invalid price. Please enter a number.")

    # 4. Input Quantity
    while True:
        try:
            quantity_str = input("Enter Quantity: ")
            item_quantity = int(quantity_str)

            # 5. If/Else condition for validation
            if item_quantity <= 0:
                print("Error: Quantity must be a positive integer.")
                continue
            item_data["quantity"] = item_quantity
            break
        except ValueError:
            print("Error: Invalid quantity. Please enter an integer.")

    # Calculate subtotal for the item
    item_subtotal = item_data["price"] * item_data["quantity"]

    # Add the calculated subtotal to the temporary dictionary
    item_data["subtotal"] = item_subtotal
    
    # Return the validated data dictionary
    return item_data

def process_and_add_item(item_data):
    """
    Converts the dictionary data into an immutable tuple and adds it to the list (cart).
    """
    # 6. Convert Dictionary data to a Tuple (immutable item record)
    # Tuple format: (Name, Price, Quantity, Subtotal)
    item_record = (
        item_data["name"],
        item_data["price"],
        item_data["quantity"],
        item_data["subtotal"]
    )

    # 7. Add the Tuple to the List (the cart)
    cart_items.append(item_record)
    print(f"\nItem '{item_record[0]}' added to the cart (Subtotal: ₹{item_record[3]:.2f}).")


def calculate_bill():
    """
    Calculates the final total bill including tax.
    """
    print("\n" + "="*50)
    print("                 BILL RECEIPT")
    print("="*50)

    # Calculate the pre-tax total by iterating through the list of tuples
    pre_tax_total = 0.0
    
    if not cart_items:
        print("Cart is empty. Total Bill: ₹0.00")
        return

    # Print Header
    print(f"{'ITEM NAME':<20}{'PRICE':>10}{'QTY':>10}{'SUBTOTAL':>10}")
    print("-" * 50)

    for item in cart_items:
        # Item is a tuple: (Name, Price, Quantity, Subtotal)
        name, price, quantity, subtotal = item
        pre_tax_total += subtotal
        
        # Print item line
        print(f"{name:<20}{price:>10.2f}{quantity:>10}{subtotal:>10.2f}")

    print("-" * 50)
    print(f"{'PRE-TAX TOTAL':<40}{pre_tax_total:>10.2f}")

    # 8. If/Else condition for conditional logic (Applying Tax)
    if pre_tax_total > 0:
        tax_amount = pre_tax_total * CONFIG["TAX_RATE"]
        grand_total = pre_tax_total + tax_amount
        print(f"{'TAX APPLIED (7%)':<40}{tax_amount:>10.2f}")
        print("=" * 50)
        print(f"{'GRAND TOTAL AMOUNT DUE':<40}₹{grand_total:>9.2f}")
        print("=" * 50)
    else:
        print("No items purchased. Grand Total: ₹0.00")


# --- Main Execution ---
def main():
    """
    Main function to run the billing system flow.
    """
    print("--- Welcome to the Billing System ---")

    while True:
        # Get input and store it as a temporary dictionary
        item_data = get_item_input()
        
        if item_data is None:
            # User input 'done', break the loop
            break
        
        # Process the validated dictionary data and add to the cart
        process_and_add_item(item_data)

    # Calculate and display the final bill
    calculate_bill()
    print("Thank you for using the system!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)