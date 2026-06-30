#permutations and combinations
#abc
#ac bc ac permutations
#ab ac bc ba ca cb combinations

"""s= 'abc'
for i in range(0,len(s)):#c
    for j in range(0,len(s)):# b
        if i!=j:# c!=b
            print(s[i]+s[j],end =' ')#ab,ac,ba,bc,ca,cb
"""

s='ABC'
for i in range(0,len(s)):#C
    for j in range(i+1,len(s)):#C
        if i!=j:#
            print(s[i]+s[j])#AB,AC,BC
