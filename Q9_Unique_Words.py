import math

try:
    sentence = input("Enter Sentence: ")

    words = set(sentence.lower().split())

    print("Unique Words:", sorted(words))

    print("Power:", math.pow(len(words), 2))

except Exception as e:
    print(e)
