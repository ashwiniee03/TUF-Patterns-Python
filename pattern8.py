def pattern8(n:int):
    for i in range(n, 0, -1):
        print(" "*(n-i), end="")
        print("*"*(i*2 -1))