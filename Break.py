word = input("Enter your word: ")
for char in word:
    if char == "A" or char == "a":
        print("A is found!")
        break
    else:
        print("A is not found!")