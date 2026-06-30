"""using while loop to print count"""
"""number = 12345
count = 0
while number!=0:#1234!=0 t
    number = number//10 # num = 1234//10
    count+=1 #2
print(count)"""



num = 1234
reverse = 0
while num!=0:
    digit = num%10
    reverse = reverse*10+digit
    num = num//10
print(reverse)    

