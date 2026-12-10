def cal(begin,end):
    total=0
    product=1
    for i in range(begin,end+1):
        total+=i
        product*=i
    return total,product

##################################
x=int(input("起始值:"))
y=int(input("終止值:"))

t,p=cal(x,y)
print(f"累加和為:{t}，乘積值為:{p}")