#宣告list
print(".....................1.........................")
list_data=['abcd',786,2.23,'john',70.2,786,786]
print(list_data)
tinylist=[123,'joe']
print(tinylist)
print(list_data[0])
print(list_data[1:3])  
print(list_data[2:])
print(list_data*2)
print(list_data+tinylist)
print(".....................2..........................")

#update指定列
print(list_data)
list_data[2]="aaa"
print(list_data)

#delete指定列
print(".....................3..........................")
print(list_data)
del list_data[1]
print(list_data)

#append在最後新增一列
print(".....................4..........................")
print(list_data)
list_data.append("ddd")
print(list_data)

#insert在指定位置新增一列
print(".....................5..........................")
print(list_data)
list_data.insert(2,"eee")
print(list_data)

#走訪
print(".....................6..........................")
print(list_data[2])
for e in list_data:
    print(e)

#計算長度
print(".....................7..........................")
print(len(list_data))

print(".....................8..........................")
print(f"count for 786:{list_data.count(786)}")