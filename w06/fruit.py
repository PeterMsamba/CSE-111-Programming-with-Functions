def main():
  # Create and print a list named fruit.
  fruit_list = ["pear", "banana", "apple", "mango"]
  print(f"original: {fruit_list}")
  fruit_list.reverse()
  fruit_list.append("oranges")
  fruit_list.insert(2, "cherry")
  print(fruit_list)
if __name__ == "__main__":
  main()