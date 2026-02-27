import csv

def read_dictionary(filename, key_column_index):
    """Read the contents of a CSV file into a compound dictionary.
    """
    #An empty dictionary that will store the data.
    dictionary = {}

    try:
        with open(filename, "rt") as csv_file:
            reader = csv.reader(csv_file)

            # Skiping the first line
            next(reader)

            # Read the data in each row into the dictionary.
            for row_list in reader:
                # Check if the current row is not empty.
                if len(row_list) > 0:
                    # The value for the key is the entire list
                    key = row_list[key_column_index]
                    dictionary[key] = row_list

    except FileNotFoundError as e:
        print(f"Error: Missing file. Could not find '{filename}'.")
        raise
    except PermissionError as e:
        print(f"Error: Permission denied. Cannot access '{filename}'.")
        raise

    return dictionary


def main():
    """Reads the products.csv and request.csv files and prints initial order details."""
    try:
        # Call the read_dictionary function, store the returned dictionary in products_dict.
        products_dict = read_dictionary("products.csv", 0)

        # Displaying the dictionary
        print("--- Products Catalog Dictionary ---")
        print(products_dict)
        print("-" * 40)
        print("Processing Customer Order:")

        # Open the request.csv file for reading.
        with open("request.csv", "rt") as request_file:
            reader = csv.reader(request_file)

            # Skip the first line column.
            next(reader)

            #loop to read and process the file
            for row_list in reader:
                if len(row_list) == 2:
                    product_number = row_list[0]
                    requested_quantity = int(row_list[1])

                    # Use the requested product number to find the corresponding item in the products_dict.
                    # This step can raise a KeyError.
                    try:
                        product_info = products_dict[product_number]
                        
                        # product_info is [product_number, product_name, retail_price]
                        product_name = product_info[1]
                        product_price = float(product_info[2])
                        
                        # Print the product name, requested quantity, and product price (Milestone requirement).
                        print(f"Item: {product_name}, Quantity: {requested_quantity}, Price: ${product_price:.2f}")

                    except KeyError:
                        print(f"Error: Product code '{product_number}' not found in the catalog. Skipping item.")


    except (FileNotFoundError, PermissionError):
        pass
    except Exception as e:
        print(f"An unexpected error occurred during order processing: {e}")


if __name__ == "__main__":
    main()