#1.using a while loop to find the sum of digits
"""num = int(input("Enter a number  :"))
s=0
while num!=0:
    d = num%10
    s= s + d
    num = num // 10
print(s)"""

#2.using while loop to find the largest number

"""num = int(input("Emter a largest number :"))#5863
l=0
while num!=0:#5863!=0 t
    d = num%10
    if d>l:
        l=d
    num = num//10
print(l)"""

# 3.using the while loop using smallest number
"""num = int(input("Emter a largest number :"))
s = 9
while num!=0:# 5892!=0 T
    digit = num%10#2
    if digit<s:#2<9 t
        s= digit#s=2
    num = num//10#589
print(s)"""

#4. using while loop to find the prime number or not
"""num = int(input("Enter a number :"))#15
i = 3
is_prime = True
while i<num:#3<15 T
    if num%i==0:#15%3 t
        is_prime = False
    i = i+1
if(is_prime == True):
    print("prime")
else:
    print("not prime")"""

#decimal to convert binary number
num = int(input("Enter a number :"))#1
while num!=0:#1!=0 T
    r=num%2#1%2 ->1
    print(r)#10011
    num = num//2#0

#strong number
num = int(input("Enter a number :"))
temp = num
s=0
while num!=0:
    d = num%10
    f=1
    i=1
    while i<=d:
        f = f*i
        i=i+1
    s = s + f
    num = num//10
if s == temp:
    print("Strong number")
else:
    print("Not a strong number")
    

    
        

