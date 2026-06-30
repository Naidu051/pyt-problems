"""Write a Python program to find the largest digit in a number using a while loop."""



"""num = 58329
largest = 0
while num>0:
    digit = num%10
    if digit>largest:
        largest = digit
    num = num//10
print(largest)"""

num = int(input("Enter a number : "))#1526
smallest = 9
while num>0:
    digit = num%10
    if digit<smallest:
        smallest = digit
    num = num//10
print(smallest)
    
