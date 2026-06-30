" using while loop to print odd numbers"
n = int(input("Enter the odd numbers: "))#10
i = 1
while i <= n:
    if i%2 == 1:
        print(i)
    i+=1
