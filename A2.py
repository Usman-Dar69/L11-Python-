rows = int(input("Enter the number of rows: "))
l = 1
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(l, end=" ")
        l = l + 1
    print()