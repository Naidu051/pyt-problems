#check whether 10 number febonacci
"""a=0
b=1
print(a,b,end=' ')
i=1
while i<=8:
    c=a+b
    print(c,end=' ')
    i+=1
    a=b
    b=c"""
#check whether n number of fibonacci

"""num = int(input("Enter a number:"))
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
"""
# check whether nth even febonacci
"""n= int(input("Enter a number :"))
cnt = 0
a=0
b=1
while True:
    c=a+b
    if c%2==0:
        cnt+=1
        if cnt==n:
            print(c)
            break
    a=b
    b=c"""
#check whether febonacci or not
"""n= int(input("Enter a number:"))#6
a=0
b=1
while True:
    c= a+b#1
    if c==n:#1==6 F
        print("fibonacci")
        break
    if c>n:
        print("not febonacci")
        break
    a=b
    b=c"""























