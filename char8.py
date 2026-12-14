# a = 1 
# while a != 20:
#     print(a)
#     a += 1

'''Q1- Separate each digit of a number and print on a new line.'''

# a = int(input("Enter the number first:- "))

# while a != 0:
#     print(a % 10 )
#     a = a // 10

'''Q2- Accept a number and print its reverse.'''

# a = int(input("Enter the number first:- "))
# rev = 0

# while a != 0:
#     rev = rev * 10 + a % 10         
#     a = a // 10

# print(rev)

'''Check if a number is palindromic (equal to its reverse).'''

# a = int(input("Enter the number first:- "))
# b = a
# rev = 0

# while a != 0:
#     rev = rev * 10 + a % 10         
#     a = a // 10

# if rev == b:
#     print (f"Number is palindrom:- {b}")
# else:
#     print (f"Number is not palindrom:- {b}")

'''Making a Number Guessing Game'''

import random

computer = random.randint(1, 100)
count = 0

while True: 
    count += 1

    human = int(input(f"{count}. Guess the Number Between[1-100]:- "))

    if human == computer:
        print("Congrates!You Guess right Number.")
        break
    elif human > computer:
        print("Sry Wronge Guess! Guess some Lower.")
    elif human < computer:
        print("Sry Wronge Guess! Guess some Higher.")


