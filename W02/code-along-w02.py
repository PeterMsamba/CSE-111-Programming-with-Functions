from math import pi
def main():
  name = "#1 picnic"
  radius = 6.83
  height = 10.16
  volume = can_vol(radius, height)
  area = can_area(radius, height)
  eff = volume / area
  print(f"{name} volume : {volume:.2f} Area: {area:.2f} Efficiency: {eff:.2f}")
  
  name = "#1 Tall"
  radius = 7.78
  height = 11.91
  volume = can_vol(radius, height)
  area = can_area(radius, height)
  eff = volume / area
  print(f"{name} volume : {volume:.2f} Area: {area:.2f} Efficiency: {eff:.2f}")

def can_eff(name, radius, height):
  volume = can_vol(radius, height)
  area = can_area(radius, height)
  eff = volume / area
  print(f"{name} volume : {volume:.2f} Area: {area:.2f} Efficiency: {eff:.2f}")

def can_vol(radius, height):
  volume = pi * radius**2 * height
  return volume
def can_area(radius, height):
  area = 2 * pi* radius * (radius + height)
  return area
main()