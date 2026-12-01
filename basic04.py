str1="Hello World"
print(str1)
print(str1[0])
print(str1[1])
print(str1[2:7])     #2~6
print(str1[2:])
print(str1*2)
print(f"Length of string= {len(str1)}")

#走訪
for letter in str1:
    print(f"current letter:{letter}")