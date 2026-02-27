from math import pi
def cyl_volume(r, h):
    v = pi * r**2 * h
    return v
x = float(input("enter the radius: "))
y = float(input("enter the height: "))
volume = cyl_volume(x, y)
print(f"{volume:.2f}")