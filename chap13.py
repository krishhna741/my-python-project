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

bank_Ac = {"AC_1":{"ac_name" : "Krishna", "ac_no" : "001"},"AC_2":{"ac_name" : "Vinod","ac_no" : "002"}}

print(bank_Ac)
print((bank_Ac["AC_2"]["ac_no"]))

bank_Ac.fromkeys()





