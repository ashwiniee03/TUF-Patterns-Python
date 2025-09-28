def pattern11(n:int):
    c=1
    for i in range(1, n+1):
        c= 0 if (i%2==0) else 1
        for j in range(1, i+1):
            print(c, end="")
            c= c^1
        print()