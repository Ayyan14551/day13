rows=int(input("enter the number of rows"))
i=1
while i<= rows:
    print(""*(rows-1),end="")
    j=1
    while j<=(2*i-1):
        print(j,end="")
        j+=1
    print()
    i += 1
i=rows-1
while i<= rows:
    print(""*(rows-1),end="")
    j=1
    while j<=(2*i-1):
        print(j,end="")
        j+=1
    print()
    i -= 1
    