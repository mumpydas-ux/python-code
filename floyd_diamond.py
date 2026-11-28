rows = int(input("Enter number of rows: "))

num = 1

for i in range(rows + 1):
    print(" " * (rows - i), end="")
    for j in range(i):
        print(f"{num} ", end="")
        num += 1
    print()  

for i in range(rows - 1, 0, -1):
    print(" " * (rows - i), end="")
    for j in range(i):
        print(f"{num} ", end="")             
        num += 1
    print()