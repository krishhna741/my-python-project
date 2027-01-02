"""Decorators---------------------------"""

# def extragreeting(func):
#     def wrapper():
#         print("This is decorator function which is run when use decorator function.")
#         func()

#     return wrapper

    
# @extragreeting   #This is decorator Fuction which is run when we use like this.
# def greeting():
#     print("GM Everyone!")

# greeting()


"""*args and **kwargs---------------"""

# def add(*args):            # args : which contain the varibles as tuple ..
   
#     s = 0
#     for i in args:
#         s = s + i

#     return s

# print(add(10,23,45,60))



# def info(**kwargs):          #kwargs: which is contain the key&value as dictonaries..

#     return kwargs

# print(info(name = "Krishna", age = 22, Profession = "Software Engineer"))
# print(info(address = "Faridabad", Phone = 9318403741, Email = "krishnarcs595@gmail.com"))

'''use case-------------'''

# def extragreeting(func):
#     def wrapper(*args, **kwargs):
#         print("This is decorator function which is run when use decorator function.")
#         func(*args, **kwargs)

#     return wrapper


# @extragreeting
# def adding(a,b,c):
#     print(a+b+c)

# adding(10,20,30)


"""---------------Ternary Operation------------"""

# a = 12

# if a % 2 == 0:
#     print("Even Number")
# else:
#     print("Odd number")

'''convert into ternary'''

# a = 12
# print("Even!") if a % 2 ==0 else print("Odd!")


"""-----------------Comprehensions — One-liners-----------------"""

'''List Comprehension, dic Comprehension, set Comprehension'''

# a = [10, 12, 13, 14, 62, 78, 93, 97, 47, 44, 42, 54, 68, 29, 93]

# b = [i for i in a if i % 2 == 0]

# print(b)

"""----------------Lambda Functions-----------------"""

# def check(a):
#     if a % 2 == 0:
#         print("Even!")
#     else:
#         print("Odd!")

# check(12)

'''using lambda'''

# check = lambda x: print("Even!") if x%2 == 0 else print("Odd!")
# check(22)
# check(13)

# check = lambda x: ("Even!") if x%2 == 0 else ("Odd!")
# print(check(22))

# add = lambda a,b : a + b
# print(add(12,53))


"""--------------map(), filter(), zip()-------------"""

'''--------map------------'''
# a = ["Krishh", "Vijay", "Deepak", "Arjun"]

# for i in a:
#     print(len(i))

# lenght = list(map(len, a))  ##another method.
# print(lenght)


temp = [20,35,42,37]

def convert(a):
    far = (a * 9/5) + 35
    return far

# for i in temp:     #first method
#     x = convert(i)
#     print(x)


# x = list(map(convert, temp))   #using map 
# print(x)

'''-------filter----------'''

# marks = [20,43,59,60,9,78,54,25,38]

# passed = list(filter(lambda x : x >= 40, marks))
# print(passed)


'''---------zip----------------'''

# name = ["Krishh", "Vijay", "Deepak", "Arjun"]
# marks = [60,54,78,67]

# result = list(zip(name,marks))
# print(result)




