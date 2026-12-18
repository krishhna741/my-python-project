'''Set:- In Python, a set is an unordered collection of unique elements. It does not allow duplicate values.'''

'''1. Creating a set'''

# #c = [14,15.16]        # cannot use 'list' as a set element (unhashable type: 'list')

# b = (12,40,55,55,55,65)
# a = {10,20,b,12,50,10}
# print(type(a))
# print(a)

'''2. Creating an empty set:- "set()",'''

# a = set()
# print(type(a))
# print(a)

'''3. Adding elements'''

# a = {10,23,34,45,67}
# a.add(43)

# print(a)

'''4. Removing elements:- using "discart" for always work,'''

# a = {10,23,34,45,67}
# a.remove(23)
# a.discard(12)
# print(a)

'''5. Set operations'''

# a = {10,23,34,45,67}
# b = {12,20,34,45,70}

# print(a | b)  # Union
# print(a & b)  # Intersection
# print(a - b)  # Difference
# print(b - a)  # Difference
# print(a ^ b)  # Symmetric difference


'''6. Removing duplicates'''

# a = [1,2,3,4,5,6,7,8,3,4,5,3,2,1]
# print(type(a))
# b = set(a)
# print(type(b))
# print(b)

'''7. Checking an element'''

# a = {10,23,34,45,67}
# print(34 in a)
# print(33 in a)

'''8. Loop through a set'''

# a = {2,4,6,"Apple",7,"Banana"}
# b = {"Apple","Mango","Banana"}

# for i in a:
#     print(i)



