'''Type Error'''
def main():
  try:
    text = input("Please enter a number")
    interger = round(text) 
  except TypeError as type_err:
    print(type_err)
if __name__ =="__main__":
  main()
