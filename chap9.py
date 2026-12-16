"""----- FUNCTIONS IN PYTHON ----------"""

# def add(a, b):
#     print(a + b)

# add(40, 20)
# add(44, 22)
# add(48, 32)




# def Palindom_checker(a):
#     b = a
#     rev = 0

#     while a != 0:
#         rev = rev * 10 + a%10
#         a = a // 10 

#     if b == rev:
#         print(f"Palindrom NUmber {b}")
#     else:
#         print(f"Not Palindrom Number {b}")

# Palindom_checker(232)
# Palindom_checker(456)
# Palindom_checker(656)
# Palindom_checker(1221)
# Palindom_checker(101)


##-Parameter: PAramenters are the value which is acceptied will calling the function. 
##-Argument: Argument are the value you provide to parameter while calling the function.

'''##-Positional Arguments..'''
def multiple(a,b,c,d):
    print(a*b*c*d)

multiple(2,2,2,2)

'''##-defult Arguments..'''
def add(a,b,c = 12):
    print(a+b+c)

add(23,10)

'''##-Keyword Arguments..'''
def sub(a,b):
    print(a-b)

sub(a=20, b=40)
