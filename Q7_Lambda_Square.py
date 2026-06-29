square = lambda x: x*x

try:
    squares = [square(i) for i in range(1,21)]

    print("Squares:", squares)

    print("Even Squares:")
    for i in squares:
        if i % 2 == 0:
            print(i)
except Exception as e:
    print(e)
