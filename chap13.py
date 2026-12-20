"""Dictionary in Python:- A dictionary in Python is a collection of data stored in key-value pairs."""

'''1. Creating a dictionary---{"key" : "value"}'''

# person = {
#     "name" : "Krishna",
#     "age" : 21,
#     "Phone.No" : 9318403741,
#     "Email" : "krishna.thakur@mobilise.co.in"
# }

# print(person)

'''2. Accessing dictionary values:- Use the key to access its value.'''

# person = {
#     "name" : "Krishna",
#     "age" : 21,
#     "Phone.No" : 9318403741,
#     "Email" : "krishna.thakur@mobilise.co.in"
# }

# print(person["name"])
# print(person["age"])
# print(person["Phone.No"])
# print(person["Email"])

'''3.3. Adding a new item'''

# person = {
#     "name" : "Krishna",
#     "age" : 21,
#     "Phone.No" : 9318403741,
#     "Email" : "krishna.thakur@mobilise.co.in"
# }

# person["city"] = "Delhi"
# print(person)

'''4. Updating a value'''

# person = {
#     "name" : "Krishna",
#     "age" : 21,
#     "Phone.No" : 9318403741,
#     "Email" : "krishna.thakur@mobilise.co.in"
# }

# person["age"] = 22
# print(person)

'''5. Removing an item'''

# person = {
#     "name" : "Krishna",
#     "age" : 21,
#     "Phone.No" : 9318403741,
#     "Email" : "krishna.thakur@mobilise.co.in"
# }

# person.pop("age")
# print(person)

'''7. Loop through a dictionary'''

# person = {
#     "name" : "Krishna",
#     "age" : 21,
#     "Phone.No" : 9318403741,
#     "Email" : "krishna.thakur@mobilise.co.in"
# }

# for key, value in person.items():
#     print(f"{key}: {value}")

'''8. Checking if a key exists'''

# person = {
#     "name" : "Krishna",
#     "age" : 21,
#     "Phone.No" : 9318403741,
#     "Email" : "krishna.thakur@mobilise.co.in"
# }

# if "name" in person:
#     print("key Exits")
# else:
#     print("Key does't exit.")

'''9. Nested dictionary:- A dictionary inside another dictionary.'''

# person = {
#     "name" : "Krishna",
#     "age" : 21,
#     "Phone.No" : 9318403741,
#     "Email" : "krishna.thakur@mobilise.co.in",
# },{
#     "course" : "B.Tech CSE",
#     "Roll.No" : "22CSE26",

# }
# print(person)

'''there are two approches one is vennila & the second is methods approch [some methods:- fromkeys]'''
# bank_Ac = {"AC_1":{"ac_name" : "Krishna", "ac_no" : "001"},"AC_2":{"ac_name" : "Vinod","ac_no" : "002"}}

# print(bank_Ac)
# print((bank_Ac["AC_2"]["ac_no"]))

# aditionalInfo = bank_Ac.fromkeys(["ph.no","user_id"], 99318403741)
# print(aditionalInfo)

'''Another Example'''
# person = {
#     "name" : "Krishna",
#     "age" : 21,
#     "Phone.No" : 9318403741,
#     "Email" : "krishna.thakur@mobilise.co.in"
# }

# print(person.get('name'))
# print(person["name"])

# print((person.items()))

# print(person.keys())

# print(person.values())

# print(person.pop("age"))
# print(person)

# print(person.popitem())
# print(person)

# print(person.setdefault("adrees", "faridabad"))
# print(person)


'''Q1.Merge two dictionaries into one.'''

# person = {
#     "name" : "Krishna",
#     "age" : 21,
#     "Phone.No" : 9318403741,
#     "Email" : "krishna.thakur@mobilise.co.in"
# }
# student = {
#     "course" : "B.Tech",
#     "Branch" : "CSE",
#     "Roll.No" : "22cse22"
# }

# person.update(student)
# print(person)

'''Another appproch'''

# for i in student:
#     person[i] = student[i]

# print(person)



'''Q2.Sum all values in a dictionary.'''

# a = {"a":10,"b":20,"c":30}
# sum = 0

# for i in a:
#     sum = sum + a[i]
# print(sum)

'''Q3.Count the frequency of each element in a list using a dictionary.'''

# a = ["a","b","a","c","b","a"]
# feq = {}

# for i in a:
#     if i in feq:
#         feq[i] += 1
#     else:
#         feq[i] = 1

# print(feq)

'''Q4.Combine two dicts, adding values for common keys.'''

# d1={"a":5,"b":3}
# d2={"b":4,"c":2}

# for i in d2:
#     if i in d1:
#         d1[i] = d2[i] + d1[i]
#     else:
#         d1[i] = d2[i]

# print(d1)






