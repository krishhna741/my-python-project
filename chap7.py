'''For Loop -Range in python'''

# Range 10-100
# range 23-57
# range 0-45

# range(10,101,1)


'''For Lopp in Numbers'''
# for i in range(10,101,1):
#     print(i)

# for i in range(23, 58, 1):
#     print(i)

# for i in range(46):
#     print(i)

'''5 ka table '''
# for i in range(5, 51, 5): 
#     print(i)

'''kisi bhi number ka table '''

# num = int(input("Please Enter the number :-"))

# for i in range(num, (num*10)+1, num ):
#     print(i)


'''For Loops with String'''

# a = "Students"
# for i in range(len(a)):
#     print(f"{i} : {a[i]}")


# for i in range(1, 16, 1):
#     if i == 8 or i==10 or i ==14:
#         continue
#     print(i)



'''------Print "Hello World" n times----------'''

# n = int(input("Takes input from user:- "))

# for i in range(n):
#     print("Hello World")

'''------Reverse for loop — print n down to 1.------'''

# n = int(input("Takes input from user:- "))

# for i in range(n, 0, -1):
#     print(i)

'''-Print the multiplication table of a number.------'''

# n = int(input("Takes input from user:- "))

# for i in range(1, 11):
#     print(f"{n}*{i} = {n*i}")

'''---Sum of first n natural numbers.----'''

# n = int(input("Takes input from user:- "))
# total = 0
# for i in range(1, n+1):
#     total += i
# print(total)

'''---Factorial of first n natural numbers.----'''

# n = int(input("Takes input from user:- "))
# fac = 1
# for i in range(1, n+1):
#     fac *= i
# print(fac)

'''---Print sum of all even and odd numbers in a range separately.----'''

# n = int(input("Enter the Number:- "))

# evenSum = 0
# oddSum = 0

# for i in range(1, n+1):
#     if i % 2 == 0:
#         evenSum += i
#     else:
#         oddSum += i

# print(f"The Evensum is {evenSum} and the Oddsum is {oddSum}")

'''Print all factors of a number.'''

# n = int(input("Enter the Number:- "))

# for i in range(1, n+1):
#     if n % i == 0:
#         print(i)

'''Check if a number is perfect (sum of factors = the number itself).'''

# n = int(input("Enter the Number:- "))

# sum = 0
# for i in range(1, n):
#     if n % i == 0:
#         sum += i
# if(sum == n):
#     print(f"Number is perfect No. the sum is:- {sum}")
# else:
#     print("Number is not perfect")

'''Check if a number is prime.'''

# n = int(input("Enter the Number:- "))

# count = 0

# for i in range(1, n+1):
#     if n % i == 0:
#         count += 1
# if count == 2:
#     print(f"The number is Prime:- {n}")
# else:
#     print(f"The number is not Prime:- {n}")

'''another method'''

# n = int(input("Enter the Number:- "))
# isPrime=True
# for i in range(2, n):
#     if n%i==0:
#         isPrime=False

# if isPrime:
#     print("Prime numbe")
# else:
#     print("Not prime")

'''Reverse a string without using built-in functions.'''
'''Insort'''
# a = "Python"
# print(a[::-1])
'''Other method'''

# a = "Python"

# b = ""
# for i in range(len(a)-1,-1,-1):
#     print(a[i])
#     b += a[i]
# print(b)
         
'''Check if a string is a palindrome.'''

# a = "nitin"
# b = ""
# for i in range(len(a)-1,-1,-1):
#     b += a[i]
# if b == a:
#     print("palindrome")
# else:
#     print("not palindrome")

'''Count letters, digits, and special symbols in a string.'''

# a = "P@#yn26at^&i5ve"

# count = 0

# for i in range(len(a)-1, -1, -1):
#     count += 1
# print(count)
'''second another method'''
'''
    sky values of digits and alpabates
    Digits:- 0 to 9---{48 to 57}
    Character:- a to z---{97 to 122}, A to Z----{65 to 90}

    print(ord("Z"))
'''

# a = "P@#yn26at^&igywe26df6t3c6#%%#25ve"

# digit = 0
# char = 0
# spchar = 0
# for i in a:
#     if i.isdigit():
#         digit += 1
#     elif i.isalpha():
#         char += 1
#     else:
#         spchar += 1
# print(f"digit:- {digit}, char:- {char}, spchar:- {spchar}")


'''--------another---------'''

# a = "P@#yn26at^&igywe26df6t3c6#%%#25ve"

# digit = 0
# char = 0
# spchar = 0
# for i in a:
#     if ((ord(i) >= 65 and ord(i) <= 90) or (ord(i) >= 97 and ord(i) <= 122)):
#         char += 1
#     elif (ord(i) >= 48 and ord(i) <= 57):
#         digit += 1
#     else:
#         spchar += spchar

         


