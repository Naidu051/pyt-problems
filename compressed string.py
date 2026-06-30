"""s = "aaabbccccdd"
def compresstring(st):
    cnt = 0
    output=''
    s=0
    e=0
    while e<len(st):#6<11 T
        if st[s]==st[e]:#st[6]==st[]
            cnt = cnt+1#2
            e=e+1#
        else:
            output = output + st[s] + str(cnt)
            cnt = 0
            s=e
    else:
        output = output+st[s]+str(cnt)
    
    return output
res = compresstring(s)
print(res)"""
#aaabbcaa
s = "aaabbcaa"
def string(st):
    



    
