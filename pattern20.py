def pattern20(n:int):

    for i in range(1, n+1):
        print("*"*i, end="")
        print(" "*(n*2 - i*2), end="")
        print("*"*i)

    for i in range(n-1,0, -1):
        print("*"*i, end="")
        print(" "*(n*2 - i*2), end="")
        print("*"*i)