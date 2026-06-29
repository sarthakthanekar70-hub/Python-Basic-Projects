import random
import math

numbers = set()

while len(numbers) < 10:
    try:
        numbers.add(int(input("Enter Number: ")))
    except ValueError:
        print("Invalid Input")

t = tuple(numbers)

print("Tuple:", t)

print("Random Numbers:", random.sample(t, 3))

print("Square Root:", math.sqrt(sum(t)))
