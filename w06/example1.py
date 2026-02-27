#procidural programming example
def main():
  numbers = [87, 95, 72, 92, 95, 88, 84]
  total = 0
  for x in numbers:
    total += x
    average = total / len(numbers)
    print(average)
if __name__ =="__main__":
  main()