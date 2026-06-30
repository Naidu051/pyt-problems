# 1.check whether a prime number or not

"""num = int(input("Enter a number :"))#7
d=1
cnt = 0
while d<=num:#1<=7
    if num%d == 0:#7%1===0 T
        cnt+=1#cnt = 1
    d=d+1#2
if cnt==2:
    print("prime")
else:
    print("not prime")"""

#2.write a python program to print prime numbers between two given numbers
"""num = 1
while num<=20:
    cnt=0
    d=1
    while d<=num:
        if num%d == 0:
            cnt = cnt+1
        d=d+1
    if cnt==2:
        print(num)
    num = num + 1"""
#3.check whether a number is strong or not
"""num = int(input("Enter a number :"))#145
s=0
temp=num
while num!=0:#145!=0 T
    d = num%10#d = 5
    fact = 1
    i = 1
    while i<=d:#1<=5
        fact = fact*i#1*1=1
        i=i+1#2
    s=s+fact
    num=num//10
if s==temp:
    print("strong")
else:
    print("not strong")
"""

# check whether reverse number
"""num = int(input("Enter a number :"))
rev = 0
while num!=0:
    d= num%10
    rev = rev*10+d
    num = num//10
print(rev)"""

#check whether palindrome or not
"""num = int(input("Enter a number: "))
temp = num
rev = 0
while num!=0:
    d= num%10
    rev =rev*10+d
    num = num // 10
if rev == temp:
    print("palindrome")
else:
    print("not palindrome")"""
#check whether to find a factorial number
num = int(input("Enter a number :"))
fact = 1
i=1
while i<=num:
    fact = fact*i
    i=i+1
print(fact)


















"""#4.check whether to  print strong numbers between two given numbers
num = 1
s=0
while num<=500:
    i=1
    f=1
    while num!=0:
        d=num%10
        f=f*i
        i=i+1
    s=s+f
    num=num//10"""
        
    
    
    
    

    
