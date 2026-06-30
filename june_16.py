#count factors by using functions
"""
def countfactors(num):
    cnt=0
    for i in range(1,num+1):
        if num%i==0:
            cnt=cnt+1
    return cnt

n = int(input("Enter a number: "))
res = countfactors(n)
print(res)"""

#count vowels and consonants
"""
def vccount(st):
    v_cnt=0
    c_cnt=0
    for ch in st:
        if ch in "aeiouAEIOU":
            v_cnt+=1
        else:
            a_code = ord(ch)
            if (a_code>=65 and a_code<=90)or(a_code>=97 and a_code<=122):
                c_cnt+=1
    return v_cnt,c_cnt
s= input("Enter a string")
res = vccount(s)
print(res)"""

#remove all spaces
"""s = input("Enter a string: ")
res = s.replace(" ","")
print(res)

res = s.split()
print(res)"""

#find the lenfth of the of a stringwithout using len()
"""s = input("Enter a string: ")
res = len(s)
print(res)
cnt = 0
for ch in s:
    cnt =cnt+1
print(cnt)"""

#
s= input("Enter a string: ")
print("first character :",s[0])
print("last character: ",s[-1])












    
