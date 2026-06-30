"""Write a Python program to find the sum of digits of a number using a while loop."""
num = int(input("Enter a number : "))
s=0
while num!=0:
    d = num%10
    s = s + d
    num = num//10
print(s)    
    
    
