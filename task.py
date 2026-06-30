#sum of even numbers 1 to 50
"""i=1
s=0
while i<=50:
    if i%2==0:
       s=s+i
    i=i+1
print(s)"""

#1 to100 prime numbers
num = 1
while num<=100:
    cnt = 0
    d=1
    while d<=num:
        if num%d==0:
            cnt=cnt+1
        d=d+1
    if cnt==2:
        print(num)
    num=num+1
"""n = int(input("Enter a number: "))
c=0
num = 1
while True:
    cnt = 0
    d=1
    while d<=num:
        if num%d==0:
            cnt=cnt+1
        d=d+1
    if cnt==2:
        print(num)
        c=c+1
        if c==n:
            break
    num=num+1"""
    
