def pattern7(n:int):
    for i in range(1, n+1):
        print(" "*(n-i), end="")
        print("*"*(i*2 -1))