#right angled pattern
"""rows = int(input("Enter number of rows: "))
row_no=1
while row_no<=rows:#1<=5
    print('*'*row_no)
    row_no=row_no+1"""


"""rows = int(input("Enter number of rows: "))
row_no=1
while row_no<=rows:
    print(' '*(rows-row_no),'*'*row_no)
    row_no+=1"""


"""rows = int(input("Enter number of rows: "))
row_no=1
while row_no<=rows:
    print(' '*(row_no-1),'*'*(rows-row_no+1))
    row_no+=1"""


"""rows = int(input("Enter number of rows: "))
row_no=1
while row_no<=rows:
    print('*'*(rows-row_no+1))
    row_no+=1"""


"""rows = int(input("Enter number of rows: "))
row_no=1
while row_no<=rows:
    print(' '*(rows-row_no),'*'*(2*row_no-1))
    row_no+=1"""


rows = int(input("Enter number of rows: "))
row_no=1
while row_no<=rows:
    print(' '*(row_no-1),'*'*(2*rows-2*row_no+1))
    row_no+=1
