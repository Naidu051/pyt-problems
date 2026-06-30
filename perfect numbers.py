n= int(input("Enter a number: "))

cnt=0
num=2
while cnt<=num:
    i=1
    total=0
   while i<=num//2:
        if num%i==0:
            total+=i
        i+=1
    if total==num:
        print(num)
        cnt+=1
    num=num+1
        

   
        
         
