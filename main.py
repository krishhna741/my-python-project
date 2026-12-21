from pathlib import Path
from fastapi import FastAPI
import os


app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/about")
def about():
    return{
        "name" : "Krishna",
        "course" : "Fastapi",
        "language" : "Python"
    }

@app.get("/student")
def student():
    return{
        "name": "Krishna",
        "age": 21,
        "city": "Faridabad"
    }






# def createfile():
#     try:
#         name = (input("Please tell your file name:- "))
#         path = Path(name)
#         if not path.exists():
#             with open(path, "w") as fs:
#                 data = input("What you want to write:- ")
#                 fs.write(data)
#             print("file create successfully.")

#         else:
#             print("file name already exists")

#     except Exception as err:
#         print(f"An error occuss as {err}")

    
# def Readfile():
#     try:
#         name = input("Please tell your file name:- ")
#         path = Path(name)
#         if path.exists():
#             with open(path, 'r') as fs:
#                 content = fs.read()
#                 print(f"Your file content is:- \n {content}")
#         else:
#             print("No such file exists.")

#     except Exception as err:
#         print(f"An error occuss as {err}")



# def updatefile():
#     name = input("Please tell the file name:- ")
#     path = Path(name)
#     if path.exists():
#         print("---- Operations-----")
#         print("1. Renaming the File")
#         print("2. Appending the content")
#         print("3. Overwrite the File")




# def deletefile():
#     pass

# print("Press 1 to creating new file.")
# print("Press 2 to Reading new file.")
# print("Press 3 to Updating new file.")
# print("Press 4 to deleting new file.")

# a = input("\n Tell your response:- ")

# if a == "1":
#     createfile()
# if a == "2":
#     Readfile()
# if a == "3":
#     updatefile()
# if a == "4":
#     deletefile()