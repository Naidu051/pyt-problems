# perfect number
"""num = int(input("Enter a number :"))#28
s=0
d=1
while d<=num//2:#14<=14
    if num%d==0:#28%14
        s=s+d#28
    d=d+1#14
if s==num:
    print("perfect")
else:
    print("not perfect")"""

#palindrome or not
"""num = int(input("Enter a number: "))
temp = num
rev = 0
while num!=0:
    d= num%10
    rev =rev*10+d
    num =num//10
if rev == temp:
    print("palindrome")
else:
    print("Not palindrome")

"""
#10 numbers febonacci
"""a=0
b=1
print(a,b,end=' ')#0,1
i=1
while i<=18:
    c = a+b# 1+1=2
    print(c,end=" ")#2
    a=b#1
    b=c#1
    i=i+1"""
#nth number febonacci series
"""num = int(input("Enter a number: "))
a=0
b=1
print(a,b,end=' ')#0,1
i=1
while i<=num-2:
    c = a+b# 1+1=2
    print(c,end=" ")#2
    a=b#1
    b=c#1
    i=i+1
"""
#nth even febonacci
"""n= int(input("Enter a number: "))#6
cnt=0
a=0
b=1
while True:
    c = a + b##1
    if c%2==0#:T
        cnt=cnt+1#1
        if cnt == n:#
            print(c)
            break
    a=b
    b=c
"""
#febopnacci or not

"""n = int(input("Enter a number: "))#6
a=0
b=1
while True:
    c=a+b#1 2 3 5 8
    if c==n:#1==6
        print("Febonacci")
        break
    if c>n:
        print("Not febonacci")
        break
    a=b
    b=c
"""
#prime or not
"""n= int(input("Enter a number: "))
cnt = 0
d=1
while d<=n:
    if n%d==0:#7%1==0 T
        cnt=cnt+1#1
    d=d+1
if cnt==2:
    print("prime")
else:
    print("not prime")   """

#first 100 prime numbers
c=0
n=1
while True:
    cnt=0
    d=1
    while d<=n:
        if n%d==0:
            nt=cnt+1
        d=d+1
    if cnt==2:
        print(n)
        c=c+1
        if c==100:
            break
    n=n+1
