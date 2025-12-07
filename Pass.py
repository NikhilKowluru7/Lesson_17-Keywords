for x in range(50):
    if x % 20 == 0:
        print("Hooray!")
    elif x % 15 == 0:
        print("Yippe!")
    elif x % 5 == 0:
        print("Yay!")
    elif x % 3 == 0:
        pass
    else:
        print(x)