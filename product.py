#4. Write a Python program to find the product of digits of a number using a while loop.

"""num = int(input("Enter anumber :"))#123
p = 1
while num!=0:
    d=num%10
    p=p*d
    num = num//10
print(p)"""



"""n= int(input("Enter a number: "))
i=1
while i <=100:
    if i%2==0 and i%3!=0:
        print(i)
    i+=1"""

#5. Write a Python program to count even digits in a number using a while loop.


num = int(input("Enter a number : "))#123456
cnt =  0

while num>0:#12345>0--T
     d = num%10#12345%10--5
     if d % 2 == 0:#6%2==0:--
        cnt = cnt+1#cnt = 0+1=1
     num = num//10  #12345//10--1234 
print(cnt)        




