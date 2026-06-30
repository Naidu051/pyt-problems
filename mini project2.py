name  = input("Enter a student:")
sub1 = int(input("enter a marks:"))
sub2 = int(input("enter a marks:"))
sub3 = int(input("enter a marks:"))
sub4 = int(input("enter a marks:"))
sub5 = int(input("enter a marks:"))

total = sub1 + sub2 + sub3+ sub4+sub5
average = total/5
percentage = (total/500)*100
print("Student name: ",name)
print("Total:",total)
print("Average: ",average)
print("Percentage: ",percentage)
if percentage >=35:
    print("pass")
else:
    print("Fail")
