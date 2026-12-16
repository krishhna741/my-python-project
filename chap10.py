"""#Data Structer:- List, Tuple, Set, Dictonary."""
#----List-----

# a = "Hellw"
# b = list(a)
# print(type(b))

# b[4]= "0"
# print(b)

'''-----------------------------------------------------'''

# l = [10,20,30,40,50]
# print(l)

# l[2] = 35
# print(l)

'''#traversing on list by values and index----'''

# a = [10,20,30,40,50]

# for i in a:
#     print(i)

# for i in range(0, len(a)):
#     a[3] = 43
#     print(f"{i} : {a[i]}")

'''print(dir(list))  ----- provide: Methods.'''

# a = [10,20,30,40,50]
# a.append(65)
# print(a)

# a = [10,20,30,40,50]
# a.insert(3,49)
# print(a)

# a = [10,20,30,40,50]
# a.clear()
# print(a)

# a = [10,20,30,40,50]
# b = a.copy()
# print(b)

# a = [10,20,10,30,40,50,10,10,50,10]
# print(a.count(50))


# a = [10,20,10,30,40,50,10,10,50,10]
# print(f"{a.count(50)},{a.count(10)} ")

# a = [10,20,30,40,50]
# a.extend([10,30,50])
# print(f"{a}")

# a = [10,20,10,30,40,50,10,10,50,10]
# print(a.index(50))

# a = [10,20,30,40,50]
# a.pop(3)
# print(a)

# a = [10,20,30,30,40,30,50]
# print(a)
# a.remove(30)
# print(a)
# a.remove(30)
# print(a)
# a.remove(30)
# print(a)

# a = [10,20,30,40,50]
# a.reverse()
# print(a)

# a = [10,20,30,40,50,10]
# a.extend([32,13,47,15,29])
# a.sort()
# print(a)
# a.sort(reverse=True)
# print(a)

'''Q1.Print all positive and negative elements separately.'''

# a = [3, -1, 4, -5, 9]
# posl =[]
# negl =[]
# a.sort()
# for i in range(0, len(a)):
#     if a[i] < 0:
#         posl.append(a[i])
#     else:
#         negl.append(a[i])
# print(posl)
# print(negl)

'''Q2.Find the mean (average) of all list elements.'''

# a = [10, 20, 30, 40]
# b = 0
# for i in a:
#     b += i

# print(f"THe avg Mean of list is:- {b/len(a)}")

'''Q1. Find the greatest element and print its index.'''

# a = [4, 8, 2, 9, 1]
# a.sort(reverse=True)
# print(f"The greatest Element without loop in list is- {a[0]}")



# a = [4, 2, 9, 8, 1]
# largest = a[0]
# index = 0

# for i in range(0, len(a)):
#     if a[i] >= largest:
#         largest = a[i]
#         index = i
    
# print(f"The Greatest Element in list is {largest} at INDEX {index}")

'''Q4. Find the second greatest element.'''

# a = [4, 8, 2, 9, 1]
# a.sort(reverse=True)
# print(a[1])

'''without index------'''
# a = [4, 2, 9, 8, 1]

# largest = a[0]
# second_large = a[0]

# for i in a:
#     if i > largest:
#         second_large = largest
#         largest = i

#     elif i > second_large and i != largest:
#         second_large = i

# print(second_large)

'''With Index---------'''

# a = [4, 8, 2, 9, 1]

# largest = a[0]
# second_large = a[0]

# largest_index = 0
# second_index = 0

# for i in range(len(a)):
#     if a[i] > largest:
#         second_large = largest
#         second_index = largest_index

#         largest = a[i]
#         largest_index = i

#     elif a[i] > second_large and a[i] != largest:
#         second_large = a[i]
#         second_index = i

# print("Second largest element:", second_large)
# print("Index of second largest:", second_index)   

'''Q5.Check if the list is already sorted.'''

a = [1, 8, 5, 7]

for i in range(0, len(a)-1):
    if a[i] >= a[i+1]:
        print("your list is not sorted")
        break
else:
    print("your list is sorted")









