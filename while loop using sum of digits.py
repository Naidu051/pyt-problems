"using while loop using sum of  digits"
num = 1234
s = 0
while num!=0:
    d = num%10
    s = s + d
    num = num//10
print(s)   
