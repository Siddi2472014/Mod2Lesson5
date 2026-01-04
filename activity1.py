rows=int(input("Enter number of rows: "))
for row_no in range(1, rows+1):
    for coloumn_no in range (1, row_no+1):
        print("*", end=" ")
    print()