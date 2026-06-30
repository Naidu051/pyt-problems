



"""def calculate_total(cart):
    di = {}
    for i in cart:
        if i[0] not in di:
            di[i[0]]=i[1]
        else:
            di[i[0]]=di[i[0]]+i[1]
    return di    
cart = [("Laptop",50000),
        ("Mouse",500),
        ("Laptop",70000),
        ("Keyboard",1000),
        ("Mouse",1500)]
res = calculate_total(cart)
print(res)"""


#3.

"""lst = [4,1,6,0,4,2,6,1,4,6,3,0,1]
def calc(lst):
    total = 0
    count_bound = 0
    dot = 0
    for i in lst:
        total = total+i
        if i == 4 or i == 6:
            count_bound+=1
        if i==0:
            dot+=1
    return f"total score:{total}\nBoundaries:{count_bound}\nDotballs:{dot}"
res = calc(lst)
print(res)"""
"""print("total score: ",total)
print("Boundaries:",count_bound)
print("Dot balls:",dot)"""

"""dic = {"Kohli":78,
       "Rohit":45,
       "Gill":92,
       "Rahul":30
       }
max = 0
max_p = ''
min_p=''
min = 999
players = ''
for i in dic:
    if dic[i]>max:
        max_p = i
        max = dic[i]
    if dic[i]<min:
        min_p = i
        min = dic[i]
    if dic[i]>=50:
        players = players+i
        
print(min_p)
print(max_p)
print(players)"""

scores = {"CSk":185,
          "MI":172
          }
w=0
l=w
for i in scores:
    if scores[i]>w:
        w=w+scores[i]
        wt = i
    else:
        l=l+scores[i]
        w=w-l
print(f"{wt} is won by {w}runs")








