rows=int(input("Enter number of rows: "))
num=1
for row_no in range(1, rows+1):
    for coloumn_no in range (1, row_no+1):
        print(num, end=" ")
        num += 1
    print()