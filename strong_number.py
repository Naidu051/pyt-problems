num = int(input("Enter a number :"))
temp = num
s=0
while num!=0:
    d = num%10
    f=1
    i=1
    while i<=d:
        f = f*i
        i = i+1
    s = s+f
    num = num//10
if s == temp:
    print("Strong")
else:
    print("not strong")
        
        
