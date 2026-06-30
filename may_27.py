#check whether sum of even numbers from 1 to 50


"""n=50
i=0
s=0
while i<=n:
    if i%2==0:
        s=s+i
    i+=1
print(s)
"""

#check whether to find the largest odd digit in a number
"""num = int(input("Enter a number: "))#482759
odd=0
while num!=0:#482759
    d=num%10
    if d%2!=0:#
        if d>odd:
            odd=d#9
    num=num//10
print(odd)"""
    
#check whether to find 10 to 100 febonacci
"""a=0
b=1
print(a,b,end=' ')
i=10
while i<=100:
    c=a+b
    print(c,end=' ')
    i+=1
    a=b
    b=c"""
#check whether to print the nthprime number

n = int(input("Enter a number: "))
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
        print(num,end=' ')
        c=c+1
        if c==n:
            break
    num=num+1
        
    
















        
#check whether to find 100 fibonacci
num = int(input("Enter a number:"))
num = int(input("Enter a number:"))
a=0
b=1
print(a,b,end=' ')
i=1
while i<=num-2:
    c=a+b
    print(c,end=' ')
    i+=1
    a=b
    b=c

