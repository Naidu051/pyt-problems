#1.Write a program to find the sum of first N natural numbers using a while loop.

"""n= int(input("Enter a number :"))
s=0
i=1
while i<=n:
    s=s+i
    i+=1
print(s)"""
#2..Write a program to find the factorial of a given number using a while loop.

"""num = int(input("Enter a number :"))
fact = 1
i = 1
while i<=num:
    fact = fact*i
    i+=1
print(fact)"""

#3. write a program to reverese a given number to using a while loop
"""num = int(input("Enter a number :"))#12345
rev=0
while num!=0:
    d = num%10
    rev = rev*10+d
    num = num//10
print(rev)"""

#write a python program to find the products of digits of a number.
num = int(input("Enter a number :"))
p = 1
while num!=0:
    d = num %10
    p = p*d
    num = num//10
print(p)





