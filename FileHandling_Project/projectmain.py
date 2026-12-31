from pathlib import Path
import os

def createfile():
    try:
        name = (input("Please tell your file name:- "))
        path = Path(name)
        if not path.exists():
            with open(path, "w") as fs:
                data = input("What you want to write:- ")
                fs.write(data)
            print("file create successfully.")

        else:
            print("file name already exists")

    except Exception as err:
        print(f"An error occuss as {err}")

    
def Readfile():
    try:
        name = input("Please tell your file name:- ")
        path = Path(name)
        if path.exists():
            with open(path, 'r') as fs:
                content = fs.read()
                print(f"Your file content is:- \n {content}")
        else:
            print("No such file exists.")

    except Exception as err:
        print(f"An error occuss as {err}")



def updatefile():
    try:
        name = input("Please tell the file name:- ")
        path = Path(name)

        if path.exists():
            print("---- Operations-----")
            print("1. Renaming the File")
            print("2. Appending the content")
            print("3. Overwrite the File")

            choice = int(input("Enter Your Option"))

            if choice == 1:
                new_name = input("Enter the new file name: ")
                new_path = Path(new_name)
                if not new_path.exists():
                    path.rename(new_path)
                    print("Renamed Successfully")
                else:
                    print("File Already Exist.")

            elif choice == 2:
                with open(path, 'a') as fs:
                    data = input("write what do you want to append.")
                    fs.write("\n"+data)
                print("Data Append Successfully.")

            elif choice == 3:
                with open(path, 'w') as fs:
                    data = input("Write what you want to overwrite.")
                    fs.write("\n" +data)
                print("Data overwrite Successfully.")

    except Exception as err:
        print(f"An error occur as {err}")



def deletefile():
    try:
        name = input("Please tell your file name:- ")
        path = Path(name)

        if path.is_file():
            path.unlink()
            print("File deleted successfully.")

        elif path.is_dir():
            print("This is a directory, not a file.")

        else:
            print("No such file exists.")

    except Exception as err:
        print(f"An error occurred: {err}")


    

print("Press 1 to creating new file.")
print("Press 2 to Reading new file.")
print("Press 3 to Updating new file.")
print("Press 4 to deleting new file.")

a = input("\n Tell your response:- ")

if a == "1":
    createfile()
elif a == "2":
    Readfile()
elif a == "3":
    updatefile()
elif a == "4":
    deletefile()
else:
    print("Invalid Choice")