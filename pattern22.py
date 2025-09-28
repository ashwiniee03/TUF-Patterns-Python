def distance(i1, j1, i2,  j2):
    if (i1==i2):
        return ((j2-j1) if (j2>j1) else (j1-j2))
    
    else:
        return ((i2-i1) if (i2>i1) else (i1-i2))

def pattern22(n:int):
    s= n*2-1
    for i in range(1, s+1):
        for j in range(1, s+1):
            c= n- min(distance(i,j,1,j), distance(i,j, s,j), distance(i,j, i,1), distance(i,j, i,s))
            print(c, end=" ")
        print()