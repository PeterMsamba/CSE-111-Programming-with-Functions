

total_molar_mass = 0
mass = float(input("Enter the molar mass of a compound: "))
moral_sum = input("Add a moral mass: ").lower()
while moral_sum == "yes":
  compound = float(input("Enter the molar mass of a compound: "))
  total_molar_mass += compound
  number_of_moral = mass / total_molar_mass
  moral_sum = input("Add a moral mass: ").lower()

print(f"numer of morols is {number_of_moral}")
print(f"total molar mass is {total_molar_mass}")