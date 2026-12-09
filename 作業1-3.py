choice=int(input("要轉換(1)公尺->英尺 (2)公斤->英鎊:"))
num=float(input("請輸入欲轉換的數字:"))
if(choice==1):
    print(f"{num}公尺={num*3.28}英尺")
elif(choice==2):
    print(f"{num}公斤={num*2.2}英鎊")
else:
    print("無此選項")