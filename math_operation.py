#input 0 output 0
def test():
    print("................")

def f1(x):
    return (x**2+x+1)

def f2(x,y):
    return (x**2+y**2+1)

def f3(begin,end):
    total=0
    for i in range(begin,end+1):
        total+=i
    return total

def operation1(x,y):
    mul=x*y
    add=x+y
    minus=x-y
    div=x/y
    return [mul,add,minus,div]

def operation2(x,y):
    mul=x*y
    add=x+y
    minus=x-y
    div=x/y
    return mul,add,minus,div