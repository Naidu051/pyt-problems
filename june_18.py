# remove duplicates
"""def dupchar(st):
    empty=''
    for ch in st:
        if ch not in empty:
            empty=empty+ch
    return empty
s=input("Enter a string: ")
res = dupchar(s)
print(res)"""
# common characters from two strings
"""def commonch(st1,st2):
    lst=[]
    for i in st1:
        for j in st2:
            if i==j:
                if i not in lst:
                    lst.append(i)
    return lst

str1 = input("Enter a string: ")
str2 = input("Enter a string: ")
res = commonch(str1,str2)
print(res)"""

#neon
"""def neon(num):
    squ=num**2
    temp = squ
    s=0
    while temp>0:
        d= temp%10
        s=s+d
        temp=temp//10
    if s == num:
        return "neon"
    else:
        return "not neon"
n= int(input("Enter a number:"))
res = neon(n)
print(res)
"""
#pattern
def pattern(num):
    n=1
    for i in range(1,num+1):
        for j in range(1,i+1):
            return (chr(64+n), end = ' ')
            n+=1
        print()
rows = int(input("Enter a number: "))
pattern(rows)

    
            
            




