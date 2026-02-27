'''
def main():
  fabrics =[]
  fabrics.append("cotton")
  fabrics.append("silk") 
  fabrics.append("wool")
  
  fabrics.insert(1, "linen")
  print(fabrics)
  if "cotton" in fabrics:
    print("Cotton is present in the list")  
  else:
    print("Cotton is not present in the list")
    
  n = len(fabrics)
  print(n)
  i = fabrics.index("cotton")
  fabrics.pop()
  
if __name__ == "__main__":
  main()
'''
'''
def main():
  colors=["blue", "red", "green"]
  for color in colors:
    print(color)
if __name__ == "__main__":
  main()
'''
'''
def main():
  colors=["blue", "red", "green"]
  for i in range(len(colors)):
    print(colors[i])
if __name__ == "__main__":
  main()
'''
'''
def main():
  YEAR_PLANTED_INDEX = 0
  HEIGHT_INDEX = 1
  GIRTH_INDEX = 2
  FRUIT_AMOUNT_INDEX = 3
  apple_tree_data = [
    [2012, 2.7, 3.6, 70.5],
    [2012, 2.4, 3.7, 81.3],
    [2015, 2.3, 3.6, 62.7],
    [2016, 2.1, 2.7, 42.1]
  ]
  one_tree = apple_tree_data[2]
  height = one_tree[HEIGHT_INDEX]
  print(f"Heigh: {height}")
  
if __name__ == "__main__":
  main()
  '''
'''
def main():
  YEAR_PLANTED_INDEX = 0
  HEIGHT_INDEX = 1
  GIRTH_INDEX = 2
  FRUIT_AMOUNT_INDEX = 3
  apple_tree_data = [
    [2012, 2.7, 3.6, 70.5],
    [2012, 2.4, 3.7, 81.3],
    [2015, 2.3, 3.6, 62.7],
    [2016, 2.1, 2.7, 42.1]
  ]
  total_fruit_amount = 0
  for inner_list in apple_tree_data:
    fruit_amount = inner_list[FRUIT_AMOUNT_INDEX]
    print(fruit_amount)
    total_fruit_amount += fruit_amount
  print(f"Total fruit amount: {total_fruit_amount}")
if __name__ == "__main__":
  main()
'''
'''
def main():
  x =3
  lx = [1,2,3]
  print(x, lx)
  print(list_value(n, m))
  list_value(x, lx)
def list_value(n, m):
  n+=1
  m.append(4)
  print(n, m)
  return n, m
if __name__ == "__main__":
  main()
'''
def main():
  x = 5
  lx = [7, -2]
  print(f"{x}, {lx}")
  modify_arge(x, lx)
  print(x, lx)
def modify_arge(n, m):
  n += 1
  m.append(3)
  print(f"{n}, {m}")

if __name__ == "__main__":
  main()