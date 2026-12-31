#Question----------
'''Accept two numbers and print the greatest between them.'''
# a = int(input("Enter the first number:-"))
# b = int(input("Enter the second number:-"))
# if a>b:
#     print("The greatest number is:-",a)
# elif a<b:
#     print("The greatest number is:-",b)
# else :
#     print("the number are Equal:-")



'''Accept the gender from user and print a greeting messsage'''

# gender = input("Please tell the gender in male(M) or Female(F):-")

# if gender == "M" or gender == "m":
#     print("Hello! Sir GM")
# elif gender == "F" or gender == "f":
#     print("Hello! Ma'am GM")
# else: 
#     print("Namaste!")


'''Accept an integer and check if it is even or odd.'''

# num = int(input("Enter the number :-"))

# if num % 2 == 0:
#     print(f"{num} is even Number.")
# else :
#     print(f"{num} is odd Number.")

'''Accept name and age — check if the user is a valid voter (18+).'''

# name = input("Enter the name :-")
# age  = int(input("Enter the age :-"))

# if age >= 18:
#     print(f"{name} your age is {age} you are eligible for vote!")
# elif age < 18:
#     print(f"{name} your age is {age} you are not eligible for vote!")

'''Accept a year and check if it is a leap year.'''

# year = int(input("Enter the year :-"))

# if year % 100 == 0 and year % 400 == 0:
#     print(f"{year} is a leap year.")
# elif year % 100 != 0 and year % 4 == 0:
#     print(f"{year} is a leap year.")
# else:
#     print(f"{year} is not a leap year.")

'''Q6 — Temperature Ladder
Accept temperature in °C and print a description.'''

# temp = int(input("Enter temperature :-"))

# if temp >=-5 and temp < 10:
#     print("Freezing cold")
# elif temp >=10 and temp <= 25: 
#     print("Normal")
# elif temp > 25 and temp <= 45:
#     print("Hot")
# else: 
#     print("Too Hot")

'''Loop Practice Question'''

'''Q1.Print "Hello World" n times.'''

# n = int(input("Enter the number :-"))

# for i in range(n):
#     print("Hello World")

'''Print natural numbers from 1 to n.'''

# n = int(input("Enter the Number please :-"))

# for i in range(1, n+1):
#     print(i)
    
'''Print natural numbers from n to 1(In reverse).'''

# n = int(input("Enter the Number please :-"))

# for i in range(n, 0, -1):
#     print(i)

'''Print all even numbers from 1 to n.'''

# n = int(input("Enter the Number please :-"))

# for i in range(1, n+1):
#     if i%2 == 0 :
#         print(i)

'''Print all odd numbers from 1 to n'''

# n = int(input("Enter the Number please :-"))

# for i in range(1, n+1):
#     if i % 2 != 0:
#         print(i)


'''Calculate the sum of first n natural numbers'''

# n = int(input("Enter the Number Please :-"))
# total = 0

# for i in range(1, n+1):
#     total = total + i

# print(total)

'''Calculate the factorial of a number'''

# n = int(input("Enter the Number Please :-"))
# fac = 1

# for i in range(1, n+1):
#     fac = fac*i

# print(fac)

'''Print the multiplication table of a number.'''

# n = int(input('Enter the number :-'))
# v = 0
# for i in range(1, 11):
#     v=n*i
#     print(f"{n} * {i} = {v}")
 
'''Print sum of all even and odd numbers in a range separately.'''

# n = int(input("Enter the Number :-"))

# even_sum = 0
# odd_sum = 0

# for i in range(1, n+1):
#     if i % 2 == 0:
#         even_sum += i
#     else:
#         odd_sum += i

# print("Sum of Even Number:", even_sum)
# print("Sum of odd Number:", odd_sum)

'''Check if a number is prime.'''

# n = int(input("Enter the Number:- "))
# count = 0

# for i in range(1, n+1):
#     if n % i == 0:
#         count += 1

# if count == 2:
#     print(f"{n} Number is prime")
# else:
#     print(f"{n} Number is not prime")

# ------------Method 2----------

# n = int(input("Enter the Number:- "))

# if n <= 1:
#     print("Not a prime number.")

# else:
#     for i in range(2,n):
#         if n % i == 0:
#             print("Nt a prime Number.")
#             break

#     else:
#         print("No. is prime")


'''Print 1 to n prime numbers'''

# n = int(input("Enter the number:- "))

# for num in range(2, n+1):
#     is_prime = True

#     for i in range(2, num):
#         if num % i == 0:
#             is_prime = False
#             break

#     if is_prime:
#         print(num)

#---------Method 2---------------

# n = int(input("Enter the number:- "))

# for num in range(2, n+1):

#     count = 0

#     for i in range(1, num+1):
#         if num % i == 0:
#             count += 1

#     if count == 2:
#         print(num)

'''Reverse a string without using built-in functions.'''

# text = input("Enter the string:-")

# reversed_text = ""

# for i in range(len(text)-1, -1, -1):
#     reversed_text += text[i]

# print(reversed_text)

'''Q1 Fibonacci Series'''
'''Print the first n terms of the Fibonacci series.'''

# '''##input: 7, output: 0112358'''

# n = int(input("Enter the nth term:- "))

# a = 0
# b = 1 

# for i in range(1, n+1, 1):
#     print(a)
#     next = a+b
#     a = b
#     b = next

'''----another----'''
# n = int(input("Enter the number of terms: "))

# a = 0
# b = 1

# for i in range(n):
#     print(a, end=" ")

#     next_number = a + b

#     a = b
#     b = next_number
