"""def uppercase(fun):
    def innerfun():
        output = fun()      
        return output.upper()
    return innerfun
@uppercase
def myfunction():
    return 'Hello World'

@uppercase
def myfunction1():
    return 'Ammu'
res = myfunction()
print(res)
print(myfunction1())
"""

"""def uppercase(fun):
    def innerfun(x):
        output = fun(x)
        return output.upper()
    return innerfun
@uppercase
def function(name):
    return"hello " +name
print(function("John"))"""

"""def function(name):
    print(name+" Naidu")
function("NArasimha")
function("Chandrababu")"""

def display(fname,lname):
    print(fname," ",lname)
display("NArasimha","Naidu")
