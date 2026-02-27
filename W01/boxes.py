import math
number_of_item = int(input("Enter the number of items: "))
number_of_boxes = int(input("How many items do you need per box: "))

box = number_of_item/number_of_boxes
box1 = math.ceil(box)
print(box1)

