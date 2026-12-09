def buy(*price):
    print(price)

####################
print(".............1..............")
buy(1,2,3,4)

data=("bill",1,"tt")

print(".............2..............")
buy(*data)

print(".............3..............")
buy(data)

list_data=['bill',1,'tt']
print(".............4..............")
buy(*list_data)

print(".............5..............")
buy(list_data)