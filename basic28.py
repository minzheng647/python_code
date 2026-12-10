file=open("data.txt")
data=file.read()
print(data)
file.close()


############################
# with as 可以自動管理檔案資源 
#with open("data.txt") as file2:
#    data2=file2.read()
#    print(data)
############################
try:
    with open("data2.txt") as file3:
        data2=file3.read()
        print(data2)
except:
    print("fail to open")