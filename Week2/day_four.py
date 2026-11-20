# Raising Exception

# x = -10
# if x < 0:
#     raise Exception(f"{x} is less than zero")
# else:
#     print(f"{x} is less than zero")
# print("this is after the if condition")


# try and catch

# try:
#     number = int(input("Enter a number : "))

# except:
#     print("This is not a number")

# else:
#     print("Good, this is integer")

# finally:
#     print("print from finally whatever happens")


# Example

# try:
#     # print(10 / 0)
#     # print(x)
#     print(int("Hello"))

# except ZeroDivisionError:
#     print("Cannot divide by 0")

# except NameError:
#     print("identfier not found")

# except:
#     print("Error Occured")


# Exceptions Handling Advanced Example

# the_file = None
# the_tries = 5

# while the_tries > 0:

#     try:  # try to open the file
#         print("Enter The File Name With Absolute Path To Open")
#         print(f"{the_tries} Tries Left")
#         print("Example: D:\\Python\\Files\\yourfile.extension")
#         file_name_and_path = input("File Name => : ").strip()

#         the_file = open(file_name_and_path, "r")

#         print(the_file.read())

#         break

#     except FileNotFoundError:
#         print("File not found, Try again...")
#         the_tries -= 1
#     except:
#         print("Error Occured")
#     finally:

#         if the_file is not None:
#             the_file.close()
#             print("File Closed")
# else:
#     print("All Tries Is Done")


# Debugging


# my_list = [1, 2, 3]

# my_dictionary = {"Name": "Osama", "Age": 36, "Country": "Egypt"}

# for num in my_list:
#     print(num)

# for key, value in my_dictionary.items():

#     print(f"{key} => {value}")


# def funciton_one_one():
#     print("Hello from function one")


# funciton_one_one()


# Import and Modules

# import random

# print(f"print random float number {random.random()}")

# see all functions

# import random

# print(dir(random))

# import multiple modules


# from random import randint, random

# print(f"print random int number {randint(1,10)}")
# print(f"print random float number {random()}")


# know the paths python looks in for modules
# import sys

# sys.path.append(r"D:\Games")

# print(sys.path)

# Creating personal imports

# create another file and naming it mohanad

# import mohanad

# mohanad.sayHello("Mohanad")
# mohanad.sayHowAreYou("Mohanad")

# from mohanad import sayHowAreYou, sayHello

# sayHello("mohanad")
# sayHowAreYou("mohanad")

# ESM MOSTA3AR
# import mohanad as honda

# honda.sayHowAreYou("MOhanad")

# from mohanad import sayHowAreYou as how

# how("mohanad")

# from mohanad import sayHello as mo1, sayHowAreYou as mo2

# mo1("Hello")

# import termcolor
# import pyfiglet

# print(dir(pyfiglet))

# print(pyfiglet.figlet_format("MOHANAD"))
# print(termcolor.colored("Mohanad", color="red"))


## CODE
# import termcolor
# import pyfiglet
# from random import randint
# from utils import safe_int_input, ask_yes_no

# print(termcolor.colored((pyfiglet.figlet_format("NUMBER GUESSER")), color="red"))

# while True:
#     secret_num = randint(1, 100)
#     guessed_num = 0
#     rounds_count = 1

#     while guessed_num != secret_num:
#         guessed_num = safe_int_input("Guess the number (1-100): ", 1, 100)

#         if guessed_num > secret_num:
#             print("Lower")
#             rounds_count += 1
#         elif guessed_num < secret_num:
#             print("Higher")
#             rounds_count += 1

#     print(f"Correct! You got it in {rounds_count} attempts.")
#     playAgainCheckerResult = ask_yes_no("Play again? (y/n):")
#     if not playAgainCheckerResult:
#         print(
#             termcolor.colored(
#                 (pyfiglet.figlet_format("Thanks For Playing!")), color="blue"
#             )
#         )
#         break


# def safe_int_input(prompt):
#     while True:
#         try:
#             number = int(input(prompt))

#         except ValueError:
#             print("Invalid Input")

#         else:
#             print("Integer Confirmed")
#             return number
#             break


# safe_int_input("Enter An Integer : ")


# def safe_divide(number1, number2):
#     try:
#         result = number1 / number2
#     except ZeroDivisionError:
#         print("Cannot divide by zero")
#         return None

#     else:
#         return result


# print(safe_divide(10, 1))


# def read_file_or_default(filename, default):
#     try:
#         with open(filename, "r") as f:
#             return f.read()
#     except FileNotFoundError:
#         return default


# print(read_file_or_default("Week2/notes.txt", "Empty"))


# def age_validator(age):
#     try:
#         if isinstance(age, int):
#             if 0 <= age <= 120:
#                 return True
#             else:
#                 return False
#         else:
#             return False

#     except:
#         return False


# print(age_validator(12))


# # Email Form Checker

# def email_shape_check(email):
#     email = str(email)
#     if email.find("@") != -1:
#         if email.count("@") == 1:
#             if email.index("@") != 0:
#                 if email[email.index("@") : :].find(".") != -1:
#                     return True
#                 else:

#                     return False
#             return False
#         return False
#     else:
#         return False


# print(email_shape_check("a.b@mail.com"))


# # Retry Loop With 3 Tries


# def retry_loop():
#     for attempt in range(3):
#         try:
#             saved_num = int(input("... : "))
#             return saved_num

#         except ValueError:
#             print("Invalid Input Type")

#     return None


# print(retry_loop())
