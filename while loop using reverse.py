"""using while loop to reverse a number"""

num = 1234
reversed_number = 0
while num!=0:
    digit=num%10
    reversed_number = reversed_number*10+digit
    num=num//10
print("reversed number :", reversed_number)
    
