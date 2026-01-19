#WEEK 1 PROJECT
#This is a basic calculator  able to:
#Add, Substract, Multiply and Divide two numbers(Integer)

#Menu
print("*** Operation ***")
print("A : Addition")
print("D : Division")
print("M : Multiplication")
print("S : Substraction")
opSelected = input("Select your operation: ").upper()
#Input Validation
match opSelected:
    case "A":
        print("Enter your two numbers")
        numb_1 = int(input(": "))
        numb_2 = int(input(": "))
        print(f"{numb_1} + {numb_2} = {numb_1+numb_2}")
    case "D":
        print("Enter your two numbers")
        numb_1 = int(input(": "))
        numb_2 = int(input(": "))
        if numb_2 == 0 :
            print("A division by 0 is not possible! Try a different number")
        else:
            print(f"{numb_1}/{numb_2} = {numb_1/numb_2: .2g}")
    case "M":
        print("Enter your two numbers")
        numb_1 = int(input(": "))
        numb_2 = int(input(": "))
        print(f"{numb_1} * {numb_2} = {numb_1 * numb_2}")
    case "S":
        print("Enter your two numbers")
        numb_1 = int(input(": "))
        numb_2 = int(input(": "))
        print(f"{numb_1} - {numb_2} = {numb_1 - numb_2}")
    case _:
        print("Oops! Selection no valid, Please try again!")
