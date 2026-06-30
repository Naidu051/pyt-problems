"""x=[1,2,2,3,3,4]
res = list(set(x))
print(res)"""

"""a=[1,2,3,4]
b=[3,4,5,6]
print(list(set(a)&set(b)))"""

"""arr = [1,2,4,6,9,10]
mis = list(set(range(min(arr),max(arr)+1))-set(arr))
print(mis)"""

#Create an empty set in Python and Add or remove an element to a set. 

"""x= set()
x.add(10)
x.add(20)
x.add('vcube')
x.add('python')
x.add(True)
print(x)"""
#Check if an element exists in a set: 
"""if 'vcube' in x:
    print("exists")
else:
    print("not exists")"""
#Check if one set is a subset of another:
"""required_courses = {'python',}
complete = {'python','java','sql'}
if required_courses.issubset(complete):
    print("you are eligible to certificate")
else:
    print("Not Eligible:")"""
#Check if two sets are disjoint:
"""x= {1,3,4}
y={8,5,9,6}
print(x.isdisjoint(y))"""
#Remove all elements from a set:
x=frozenset([1,2,3,4,5,5,6,8])
#x.clear()
# Find the maximum element in a set:  
# Find the minimum element in a set:
#y = max(x)
print(x)






