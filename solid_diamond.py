#Soild diamond
"""rows = int(input("Enter no of rows:"))
middle = (rows//2+1)
row_no=1
while row_no<=rows:
    if row_no<= middle:
        print(' '*(middle-row_no),'*'*(2*row_no-1))
    else:
        print(' '*(row_no-middle),'*'*(2*rows-2*row_no+1))
    row_no+=1
"""

#reverse equilateral triangle

rows=int(input("Enter no of rows: "))
row_no=1
while row_no<=rows:
    print(' '*(row_no-1),'* '*(rows-row_no+1))
    row_no+=1

    
