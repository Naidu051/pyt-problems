"""num=int(input("Enter a number: "))
d= num%10
if d==0:
    print('end')"""


#2.keeps asking numbers until their sum becomes more than 100
"""s=0
while True:
    num= int(input("Enter a number:"))#10 20 70
    s=s+num#100
    if s>=100:#10>=100
        print(s)#
        break
"""
#3. febonacci is prime or not
"""n= int(input("Enter a number:"))#6
a=0
b=1
while True:
    c= a+b#1
    if c==n:#1==6 F
       d=2
       while d<=c//2+1:
           if c%d==0:
               print("noit prime")
               break
       else:
           print("finb prime")
           break
    if c>n:
        print("not a fib")
        break

            
            
    a=b
    b=c"""



#4. pattern
rows =int(input("Enter number of rows:"))

for i in range(1,rows+1):
    print('*'*i)
    

#5.binary digits
"""num = int(input("Enter no of digits: "))
while num!=0:
    r=num%2
    print(r,end=' ')
    num=num//2"""

