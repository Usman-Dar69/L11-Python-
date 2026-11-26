# //print("Pattern of stars or whatever *:")
n = int(input("Enter the number of rows: "))
l = 1
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print("l", end="")
    print()