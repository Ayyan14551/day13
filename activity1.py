print("half piramid of stars(*):")
number=int(input("enter the number of rows"))
for i in range(number):
    for j in range(i+1):
        print("*",end="")
    print()