from datetime import datetime
from math import pi

tire_width = float(input("Enter the width of the tire in mm: "))
aspect_ratio = float(input("Enter the aspect ratio of the tire: "))
diameter = float(input("Enter the diameter of the wheel in inches: "))

# Calculate the tire volume
w = tire_width
a = aspect_ratio
d = diameter
volume = pi * w**2 * a * (w * a + 2540 * d) * 10**-10
print(f"The approximate volume is {volume:.2f} liters")

#Getting the current date
current_date = datetime.now()

#Opening the volumes.txt file 
with open("volumes.txt", "a") as volume_file:
    # Formatting the date to include the day of the week and the the current time:
    formatted_date = current_date.strftime("%Y-%m-%d %A  %A %I:%M %p")

    # Print the current date, tire dimensions, and volume to the file volume.txt
    volume_file.write(f"Today's Date: {formatted_date}\n")
    volume_file.write(f"Width: {w}\n")
    volume_file.write(f"Aspect Ratio: {a}\n")
    volume_file.write(f"Diameter: {d}\n")
    volume_file.write(f"Volume: {volume:.2f}\n\n")
