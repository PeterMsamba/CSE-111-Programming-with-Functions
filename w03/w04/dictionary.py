'''
def main():
  student_dict = {
    "42-039-4736": "Clint Huish",
    "61-315-0160": "Amelia Davis",
    "10-450-1203": "Ana Soares",
    "75-421-2310": "Abdul Ali",
    "07-103-5621": "Amelia Davis"
  }
  student_dict["81-298-9238"] = "Sana Patel"
  student_dict.pop("61-315-0160")
  print(student_dict)
  id = input("Enter your student ID: ")
  if id in student_dict:
    name = student_dict[id]
    print(name)
if __name__ == "__main__":
  main()
  
'''
'''
def main():
    # Create a dictionary with student IDs as the keys
    # and student data stored in a list as the values.
    students_dict = {
        # student_ID: [given_name, surname, email_address, credits]
        "42-039-4736": ["Clint", "Huish", "hui20001@byui.edu", 16],
        "61-315-0160": ["Amelia", "Davis", "dav21012@byui.edu", 3],
        "10-450-1203": ["Ana", "Soares", "soa22005@byui.edu", 15],
        "75-421-2310": ["Abdul", "Ali", "ali20003@byui.edu", 5],
        "07-103-5621": ["Amelia", "Davis", "dav19008@byui.edu", 0]
    }
    id = input("Enter your studen ID: ")
    if id in students_dict:
      value = students_dict[id]
     # print(value)
      first_name = value[0]
      surname = value[1]
      email = value[2]
      #credit = value[3]
      print(email)
if __name__ == "__main__":
  main()
'''
'''
# Example 5
def main():
    # Create a dictionary with student IDs as the keys
    # and student data stored in a list as the values.
    students_dict = {
        "42-039-4736": ["Clint", "Huish", "hui20001@byui.edu", 16],
        "61-315-0160": ["Amelia", "Davis", "dav21012@byui.edu", 3],
        "10-450-1203": ["Ana", "Soares", "soa22005@byui.edu", 15],
        "75-421-2310": ["Abdul", "Ali", "ali20003@byui.edu", 5],
        "07-103-5621": ["Amelia", "Davis", "dav19008@byui.edu", 0],
        "81-298-9238": ["Sama", "Patel", "pat21004@byui.edu", 8]
    }
    # These are the indexes of the elements in the value lists.
    GIVEN_NAME_INDEX = 0
    SURNAME_INDEX = 1
    EMAIL_INDEX = 2
    CREDITS_INDEX = 3
    total = 0
    # For each item in the list add the number
    # of credits that the student has earned.
    for item in students_dict.items():
        key = item[0]
        value = item[1]
        # Retrieve the number of credits from the value list.
        credits = value[CREDITS_INDEX]
        # Add the number of credits to the total.
        total += credits
    print(f"Total credits earned by all students: {total}")
# Call main to start this program.
if __name__ == "__main__":
    main()
'''
'''
def main():
  # Create a dictionary with student IDs as the keys
  # and student data stored in a list as the values.
  students_dict = {
      "42-039-4736": ["Clint", "Huish", "hui20001@byui.edu", 16],
      "61-315-0160": ["Amelia", "Davis", "dav21012@byui.edu", 3],
      "10-450-1203": ["Ana", "Soares", "soa22005@byui.edu", 15],
      "75-421-2310": ["Abdul", "Ali", "ali20003@byui.edu", 5],
      "07-103-5621": ["Amelia", "Davis", "dav19008@byui.edu", 0],
      "81-298-9238": ["Sama", "Patel", "pat21004@byui.edu", 8]
  }
  total = 0
  for item in students_dict.items():
    key = item[0]
    value = item[1]
    credits = value[3]
    total += credits
    print(f"Totol course: {total}")
if __name__ == "__main":
  main()
'''
'''
def main():
    # Create a list that contains five student numbers.
    numbers_list = ["42-039-4736", "61-315-0160",
            "10-450-1203", "75-421-2310", "07-103-5621"]
    # Create a list that contains five student names.
    names_list = ["Clint Huish", "Amelia Davis",
            "Ana Soares", "Abdul Ali", "Amelia Davis"]
    # Convert the numbers and names lists into a dictionary.
    student_dict = dict(zip(numbers_list, names_list))
    # Print the entire student dictionary.
    print("Dictionary:", student_dict)
    print()
    # Convert the student dictionary into
    # two lists named keys and values.
    keys = list(student_dict.keys())
    values = list(student_dict.values())
    # Print both lists.
    print("Keys:", keys)
    print()
    print("Values:", values)
if __name__ == "__main__":
    main()
'''
