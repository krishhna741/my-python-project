"""Error and Exception Handling"""

'''
There are two types of errors- Errors(Unfixable), Exceptions(handleable)!
-In Unflixable error
SyntaxError — wrong syntax
IndentationError — bad spacing
TabError — mixing tabs/spaces

-In Handleable
ZeroDivisionError
TypeError
ValueError
FileNotFoundError

'''

'''ZeroDivisionError'''

# a = 10
# b = 0
# print(a/b)

'''TypeError'''

# a = "10"
# b = 5

# print(a+b)

'''ValueError'''

# num = int("123")  #right
# num = int("hello")  #wrong give" ValueError"


'''Handle ------'''
# a = int(input("Please Tell your 1st Number:- "))
# b = int(input("Please Tell your 2st Number:- "))

# try:
#     print(a/b)
# except Exception as err:
#     print(f"Sry an error occurs as {err}")
# else:
#     print("No error occur")
# finally:
#     print("They always Run no matters what!")

# name = input("Please tell your Name:- ")
# print(name)


'''Rasing error'''

a = int(input("Tell your age:- "))

if a < 18:
    raise SystemError("You are not Eligible!")

print("You are eligible.")