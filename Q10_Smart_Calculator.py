import math
import random
from datetime import datetime

history = {}

def arithmetic():
    a = float(input("Enter First Number: "))
    b = float(input("Enter Second Number: "))

    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")

    ch = input("Choice: ")

    if ch == "1":
        return a+b
    elif ch == "2":
        return a-b
    elif ch == "3":
        return a*b
    elif ch == "4":
        if b != 0:
            return a/b
        else:
            return "Division by Zero"

def scientific():
    n = float(input("Enter Number: "))
    return math.sqrt(n)

while True:
    print("\n1.Arithmetic")
    print("2.Scientific")
    print("3.Random Number")
    print("4.Store Result")
    print("5.View History")
    print("6.Exit")

    choice = input("Choice: ")

    if choice == "1":
        result = arithmetic()
        print(result)

    elif choice == "2":
        result = scientific()
        print(result)

    elif choice == "3":
        result = random.randint(1,100)
        print(result)

    elif choice == "4":
        history[str(datetime.now())] = result
        print("Stored")

    elif choice == "5":
        for k,v in history.items():
            print(k, ":", v)

    elif choice == "6":
        break

    else:
        print("Invalid Choice")
