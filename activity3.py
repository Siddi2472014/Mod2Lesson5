rows=int(input("Enter an odd number of rows: "))
while True:
    if rows % 2 == 0:
        print("Please enter an odd number." )
        rows=int(input("Enter an odd number of rows: "))
    else:
        n=1
        halfdiamond=rows//2+1
        space=halfdiamond-1
        for row_no in range(1, rows+1):
            for coloumn_no in range (1, space+1):
                print(" ", end="")
            for coloumn_no in range (1, n+1):
                print(f"{coloumn_no}",end="")
            if row_no < halfdiamond:
                n += 2
                space -= 1
            else:
                n -= 2
                space += 1
            print()
        break