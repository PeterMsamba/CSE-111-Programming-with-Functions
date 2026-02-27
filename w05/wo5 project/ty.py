import csv
from datetime import datetime
import random # Import the random module to select a random item

#Tax rate
SALES_TAX_RATE = 0.06

def read_dictionary(filename, key_column_index):
    """Read the contents of a CSV file into a compound dictionary.
    """
    # Create an empty dictionary that will store the data.
    dictionary = {}

    # Open the CSV file for reading and read its contents into a dictionary.
    with open(filename, "rt") as csv_file:
        # Use the csv module to create a reader object.
        reader = csv.reader(csv_file)

        # Skip the header row.
        next(reader)

        # Read the data in each row into the dictionary.
        for row_list in reader:
            # Check if the current row is not empty.
            if len(row_list) > 0:
                # The product number is the key (at key_column_index).
                # The entire row list is the value.
                key = row_list[key_column_index]
                dictionary[key] = row_list

    return dictionary


def main():
    """Reads the products.csv and request.csv files, processes the order,
    and displays sales receipt.
    """
    # The bulk of the work is performed within the try block for error handling
    try:
        # 1. Read the products inventory from the file products.csv
        products_dict = read_dictionary("products.csv", 0)

        # Initialize counters and accumulators
        total_items = 0
        subtotal = 0.0
        # --- NEW: List to store names of all ordered products for the coupon ---
        ordered_product_names = []
        
        #Display the Order Receipt
              
        print("Kayirah Shopping") #Name of the groc
        print() # Add a line break for better formatting
        print("--- ORDER RECEIPT ---")
        print()

        # 2. Open the request.csv file for reading.
        with open("request.csv", "rt") as request_file:
            reader = csv.reader(request_file)

            # Skip the first line of the request.csv file (column headings).
            next(reader)

            # 3. Process each item in the request
            for row_list in reader:
                # Expecting [product_number, quantity]
                if len(row_list) == 2:
                    product_number = row_list[0]
                    
                    # Ensure requested_quantity is an integer
                    try:
                        requested_quantity = int(row_list[1])
                    except ValueError:
                        print(f"Error: Invalid quantity '{row_list[1]}' for product {product_number}. Skipping item.")
                        continue

                    # Look up the product in the catalog (KeyError potential)
                    product_info = products_dict[product_number]

                    # product_info is [product_number, product_name, retail_price]
                    product_name = product_info[1]
                    product_price = float(product_info[2])
                    
                    # Calculate the line total for the item
                    line_total = requested_quantity * product_price
                    
                    # Accumulate totals
                    total_items += requested_quantity
                    subtotal += line_total
                    
                    # --- NEW: Add the name of the ordered product to the list ---
                    # We add it once, regardless of quantity, as the coupon is per product.
                    if product_name not in ordered_product_names:
                        ordered_product_names.append(product_name)

                    # Print the list of ordered items
                    print(f"{product_name:<25} {requested_quantity} @ ${product_price:5.2f} ${line_total:>7.2f}")
        
        print()
        print("----------------------------")
        
        #Receipt Totals
        
        # Sum and print the number of ordered items.
        print(f"Total Items Ordered: {total_items}")

        # Sum and print the subtotal due.
        print(f"Subtotal: ${subtotal:.2f}")

        # Compute and print the sales tax amount (6%).
        sales_tax = subtotal * SALES_TAX_RATE
        print(f"Sales Tax (6.0%): ${sales_tax:.2f}")

        # Compute and print the total amount due.
        total_due = subtotal + sales_tax
        print(f"Total Due: ${total_due:.2f}")
        print()
        
        # Print a thank you message.
        print("Thank you for your order!")
        
        # Get the current date and time and print it.
        current_date_time = datetime.now()
        print(f"Date/Time: {current_date_time:%Y-%m-%d %I:%M:%S %p}")
        
        # --- NEW: Print the Coupon ---
        print()
        print("=============================")
        
        # Only print a coupon if the customer bought at least one item
        if ordered_product_names:
            # Randomly choose one product from the list of ordered items
            coupon_item = random.choice(ordered_product_names)
            
            print(f"*** CONGRATULATIONS! ***")
            print(f"*** Save 10% on your next purchase of: ***")
            print(f"*** {coupon_item.upper():^24} ***")
            print(f"*** Valid for 7 days. Limit one per customer. ***")
        else:
            print("*** No items purchased. No coupon generated. ***")
            
        print("=============================")


    #Comprehensive Error Handling
    except FileNotFoundError as e:
        print()
        print(f"ERROR: File not found. Please ensure both 'products.csv' and 'request.csv' are in the same folder.")
        print(f"Missing file: {e.filename}")
        print()

    except PermissionError as e:
        print()
        print(f"ERROR: Permission denied. Cannot access one of the CSV files.")
        print(f"Details: {e}")
        print()
        
    except KeyError as e:
        print()
        # This occurs if a product number in request.csv is not found in products_dict.
        print(f"ERROR: Invalid Product Code in Order.")
        print(f"The product code '{e}' from the request file was not found in the products catalog.")
        print()

    except Exception as e:
        print()
        print(f"An unexpected error occurred: {e}")
        print()
if __name__ == "__main__":
    main()