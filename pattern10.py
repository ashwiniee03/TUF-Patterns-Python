def pattern10(n:int):
    for i in range(1, n+1):
        print("*"*i)
    for i in range(n,0,-1):
        print("*"*i)