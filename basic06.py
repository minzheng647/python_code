#建立
print(".....................1.........................")
dict1={"name":"John",'code':5734,'dept':'sales'}
print(dict1)

#再新增
dict1['one']="this is one"
print(dict1)

print(".....................2.........................")
dict2={}
dict2['one']='one'
dict2[2]='two'
print(dict2)

#取值
print(".....................3.........................")
print(dict1['code'])
print(dict1['one'])
#print(dict2['sample'])  #error
print(dict2.get('sample'))  #若不存在 預設為None
print(dict2.get('sample',"not found"))  #若不存在 指定為
print(dict1.get('code',"no"))

#修改
print(".....................4.........................")
print(dict1)
dict1['name']='bill'
print(dict1)

print(".....................5.........................")
print(dict1)
del dict1['name']
print(dict1)

#取key 藉由key產生value
print(".....................6.........................")
for key in dict1:
    #print(key)
    #print(dict1[key])
    print(f"{key}->{dict1[key]}")

#使用items()
print(".....................7.........................")
for item in dict1.items():
    print(f"{item[0]}->{item[1]}")

print(".....................8.........................")
for key,value in dict1.items():
    print(f"{key}->{value}")
