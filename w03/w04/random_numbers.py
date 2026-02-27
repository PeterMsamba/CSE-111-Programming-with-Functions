import random
'''
def main():
  number_list = []
  quantity = 1
  append_random_numbers(numbers_list, quantity)
  
  
def append_random_numbers(num, quant):
  


if __name__ == "__main__":
  main()
'''
'''
number_list = []

number = 1
while number in range(5):
  x = number_list.append(number)
  print(x)
'''
'''
x = []
x.append(2)
x.append(3)
print(x)
'''
y =[1,2,3]
x = "yes"
while x == "yes":
  z = random.randint(1,10)
  y.append(z)
  print(y)
  x = input("Do you want to continue? yes or no: ")
  
  
  
  
'''
Requirements
Your program includes two functions named main and append_random_numbers. The append_random_numbers function has two parameters named numbers_list and quantity, and quantity has a default value of 1.
The main function calls append_random_numbers twice, first with one argument and second with two arguments.
The append_random_numbers function includes a loop that appends quantity random numbers at the end of numbers_list.
Enhancements
Here is a list of enhancements that you could make to the program. Your instructor will walk you through at least one of them. Feel free to complete others.

Add a function named append_random_words that meets the following criteria:
Has two parameters: a list named words_list and an integer named quantity. The parameter quantity has a default value of 1
Randomly selects quantity words from a list of words and appends the selected words at the end of words_list.
Add statements in the main function that create a list of words, call the append_random_words function, and then print the list of words.
Add something or change something in your program that you think would make your program better, easier for the user, more elegant, or more fun. Be creative.
Instructions
Create a folder for this week's code-along program.
Open the folder you just created in VSCode.
Create a new file named random_numbers.py.
Find the video that your instructor has posted for this assignment and code along with them to complete each of the requirements. Work through the requirements in order with the instructor rather than jumping ahead to more complicated steps to ensure you do not miss any concepts.
'''