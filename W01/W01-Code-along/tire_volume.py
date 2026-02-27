from math import pi
tire_width = float(input("Enter the width of the tire in mm: "))
aspect_ratio = float(input("Enter the aspect ratio of the tire: "))
diameter = float(input("Enter the diameter of the wheel in inches: "))


'''
Formula for the volume of a tire: volume = pi * w**2 * a * (w * a + 2540 * d) * 10**-10
Where:
  v is the volume in liters,
  π is the constant PI, which is the ratio of the circumference of a circle divided by its diameter (use math.pi),
  w is the width of the tire in millimeters,
  a is the aspect ratio of the tire, and
  d is the diameter of the wheel in inches.
'''
w = tire_width
a = aspect_ratio
d = diameter
volume = pi * w**2 * a * (w * a + 2540 * d) * 10**-10
print(f"The approximate volume is {volume:.2f} liters")