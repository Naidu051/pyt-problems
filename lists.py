#1.reverse list
"""list = [10, 20, 30, 40, 50]
list.reverse()
print(list)"""

"""list = [10, 20, 30, 40, 50]
reversed_list = list[::-1]
print(reversed_list)"""


"""list = [10, 20, 30, 40, 50]
output=[]
for i in range(len(list)-1,-1,-1):
    output.append(list[i])
print(output)
"""
#remove duplicates
list = [10 ,20 ,30 ,40 ,40 ,50 ,60 ,60 ,60 ,80]
output=[]
for i in list:
    if i not in output:
        output.append(i)
print(output)




#9.sum of all elements
"""list = [1, 2, 3, 4, 5]
res = sum(list)
print(res)
s=0
for i in list:
    s=s+i
print(s)"""

