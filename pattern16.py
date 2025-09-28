def pattern16(n:int):
    c=65
    for i in range(1, n+1):
        print((chr(c))*i)
        c+=1
    print()