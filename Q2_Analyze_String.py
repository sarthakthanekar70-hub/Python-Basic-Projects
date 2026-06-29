def analyze_string(s):
    if not s:
        print("Empty String")
        return

    print("Length:", len(s))
    print("Reverse:", s[::-1])

    vowels = "aeiouAEIOU"
    count = 0

    for ch in s:
        if ch in vowels:
            count += 1

    print("Vowels:", count)

    for i in range(len(s)):
        print(f"Positive Index: {i}, Negative Index: {i-len(s)}, Character: {s[i]}")

text = input("Enter a string: ")
analyze_string(text)
