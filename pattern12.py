def pattern12(n:int):
    for i in range(1,n+1):
        print( *range (1, i+1), sep="", end="")
        print(" "*(n*2 - i*2), end="")
        print(*range(i, 0, -1), sep="")
    print()