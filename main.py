
user_input = input("Enter a single character: ")

if len(user_input) == 1:
    
    ascii_value = ord(user_input)
    print(f"The ASCII value of '{user_input}' is: {ascii_value}")
    if user_input.isupper():
        print("Category: Uppercase Letter")
    elif user_input.islower():
        print("Category: Lowercase Letter")
    elif user_input.isdigit():
        print("Category: Digit")
    else:
        print("Category: Special Character/Symbol")

else:
    print("Error: Please enter exactly ONE character.")