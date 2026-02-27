from datetime import datetime
DISCOUNT_RATE = 0.1
TAX_RATE = 0.06
today = datetime.now()
dow = today.weekday()
quatity = 1
while quatity != 0:
  quatity = int(input("Enter the quantity of the item (0 to end): "))
  if quatity != 0:
    price = float(input("Enter the price of the item: "))
    subtotal = quatity * price
print(f"Total order {subtotal:.2f}")
discount = 0
if dow == 5 or dow == 6: 
  if subtotal > 50:
    discount = round(subtotal * DISCOUNT_RATE, 2)
    print(f"Discount: ${discount:.2f}")
  else:
    short = 50 - subtotal
    print(f"You can order more of ${short} to qualify for a discount")


subtotal = subtotal - discount
tax = round(subtotal * TAX_RATE, 2)
total = subtotal + tax
print(f"Subtotal: ${subtotal}")
print(f"Tax: ${tax:.2f}")
print(f"Total Due: ${total:.2f}")