# creating a calculator..
def add(a,b):
    return(a+b)

def sub(a,b):
    return(a-b)

def mult(a,b):
    return(a*b)

def divide(a,b):
    if b==0:
        return "Error: cannot divide by zero."
    return(a/b)

while True:
    print("\n---Calculator---")
    print("1.(+)")
    print("2.(-)")
    print("3.(*)")
    print("4.(/)")
    print("5.(Exit)")

    choice = input("choose an option 1-5:")

    if choice == "5":
        break
    if choice not in ("1","2","3","4"):
        print ("Invalide choice")
        continue
    else:

        a = int(input("Enter the first Number: "))
        b = int(input("Enter the second Number: "))
    
        match choice :
            case "1":
                print("Result:",  add(a,b))
            case "2":
                print("Result:",  sub(a,b))
            case "3":
                print("Result:",  mult(a,b))
            case "4":
                print("Result:",  divide(a,b))


    
   
