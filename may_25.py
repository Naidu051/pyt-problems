#1.smallest digit
"""num = int(input("Enter a number: "))
s=9
while num!=0:
    d= num%10
    if d<s:
        s=d
    num=num//10
print(s)"""

#2.automorphic
"""num = int(input("Enter a number:"))#6
sqrt = num**2#6**2 =36
while num!=0:#36!=0
    d= sqrt%10
    if d==num:
        print("automorphic")
    else:
        print("not automorphic")
    num = num//10"""
#3.even and odd digits
"""num = int(input("Enter a number :"))
cnt_even=0
cnt_odd = 0
while num!=0:
    d = num%10
    if d%2==0:
        cnt_even = cnt_even+1
    else:
        cnt_odd=cnt_odd+1
    num=num//10
print("even digits are" ,cnt_even)
print("odd digits are" ,cnt_odd)"""
#4.product of digits
"""num = int(input("Enter a number :"))
p=1
while num!=0:
    d= num%10
    p=p*d
    num=num//10
print(p)"""
#5.count common digits
#122334
"""num= int(input("Enter a number :"))
n= int(input("Enter a number: "))
cnt=0
while num!=0:
    d=num%10
    if d==n:
        cnt=cnt+1
    num=num//10
print(cnt)"""
#6.gcd
'12->2,3,4,6,12'
'18->2,3,6,9,18'
num1 = int(input("Enter a number :"))#6
num2 = int(input("Enter a number :"))#8
i=1
while (i<=num1 and i<=num2):#(1<=6 and 1<=8)
    if (num1%i==0 and num2%i==0):#(6%1==0 and 8%1==0)
        gcd = i#2
    i=i+1
print(gcd)
#7.lcd
"""num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))
i=1
while (i<=num1 and i<=num2):
    if (num1%i==0 and num2%i==0):
        lcd = i
    i=i+1
print(lcd)"""


    
        
    
